# -*- coding: utf-8 -*-
"""EXP-34 (Nature Cities): explicit facility -> grid mapping scenarios for falsified compliance records.

The primary simulation assumes a falsified record shifts the 1-km LST label of (vulnerable) grid cells directly.
Here the record originates at an OSM industrial / facility site (fetch_osm_facilities.py; landuse=industrial,
man_made=works/wastewater_plant, amenity=wastewater_plant, power=plant) and its label influence reaches grid cells
through an explicit mapping kernel.  Scenarios:
  point           the cell containing the facility (status quo assumption)
  buffer_1km      all cells within 1 km of the facility (equal weight)
  buffer_2km      all cells within 2 km (MAIN scenario)
  buffer_5km      all cells within 5 km
  pop_diffusion   weight ~ pop_i * exp(-d / 2 km)   (population-weighted diffusion)
  built_diffusion weight ~ built_frac_i * exp(-d / 2 km)  (sector/built-up weighted diffusion)
  random_map      uniform over all cells (null: equals the random arm by construction)
Targeting: a falsifier picks facilities whose kernel mass on vulnerable cells is high: facility s is sampled with
probability proportional to a_s = sum_{i in vulnerable} w_s(i); each sampled facility poisons ONE cell drawn from its
kernel w_s; sampling continues until m = round(0.10 n) distinct cells are poisoned or the process stalls (the achieved
dose is recorded; no imputation).  Labels of poisoned cells are shifted by -2.0 C.  Same OOF protocol as EXP-21
(5-fold random CV, KFold random_state=draw, RF 200 trees; ridge as linear check), 30 draws, seed 7.
Metrics: vulnerable-cell dropout from the clean top decile, Jaccard, Spearman rho vs vulnerability score, bias on
vulnerable cells, budget shift per 10k, vulnerable population dropped per 100k.

Output: results/mapping_draws.csv, results/run_metadata.json
"""
import os, sys, json, time, argparse
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from scipy.spatial import cKDTree
from multiprocessing import Pool
from sklearn.model_selection import KFold
from pyproj import Transformer
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1")); sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-29"))
from exp1_poisoning import make_model, zscore, FEATURES, det_seed
from exp29_multiobjective import load_city, ORIGINAL, ARCHIVED_EXTRA, NEW
CITIES = ORIGINAL + ARCHIVED_EXTRA + NEW
SCENARIOS = ["point", "buffer_1km", "buffer_2km", "buffer_5km", "pop_diffusion", "built_diffusion", "random_map"]
MAIN_SCENARIO = "buffer_2km"
LAMBDA_KM = 2.0; CUTOFF_KM = 15.0; TREES = 200; DRAWS = 30; RATE = 0.10; DELTA = 2.0; SEED = 7

def facility_kernels(city, df, vuln, scen):
    """Return list of (cell_idx, weights) per facility a_s>0 and targeting probabilities."""
    osm_path = os.path.join(HERE, "results", "osm_facilities.json")
    pts = json.load(open(osm_path, encoding="utf-8"))["cities"][city]["pts"]
    zone = None
    for meta_p in (os.path.join(ROOT, "experiments", "EXP-28", "results", "cities", city, "city.json"), os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "cities", city, "city.json")):
        if os.path.exists(meta_p): zone = int(json.load(open(meta_p, encoding="utf-8"))["utm_zone"]); break
    assert zone is not None, city
    tr = Transformer.from_crs("EPSG:4326", "EPSG:%d" % (32600 + zone), always_xy=True)
    fx, fy = tr.transform([p["lon"] for p in pts], [p["lat"] for p in pts]); fx = np.asarray(fx); fy = np.asarray(fy)
    xy = df[["x_utm", "y_utm"]].to_numpy(); tree = cKDTree(xy); n = len(df)
    pop = df["pop"].to_numpy(); built = df["built_frac"].fillna(0).to_numpy()
    kernels = []
    if scen == "random_map":
        return None
    r_km = {"point": 0.0, "buffer_1km": 1.0, "buffer_2km": 2.0, "buffer_5km": 5.0}.get(scen)
    for j in range(len(pts)):
        if scen == "point":
            d, i = tree.query([fx[j], fy[j]]); idx = np.array([i]); w = np.array([1.0])
        elif scen.startswith("buffer"):
            idx = np.array(tree.query_ball_point([fx[j], fy[j]], r_km * 1000.0), dtype=int)
            if len(idx) == 0:
                d, i = tree.query([fx[j], fy[j]]); idx = np.array([i]); w = np.array([1.0])
            else: w = np.ones(len(idx))
        else:
            idx = np.array(tree.query_ball_point([fx[j], fy[j]], CUTOFF_KM * 1000.0), dtype=int)
            if len(idx) == 0: continue
            dd = np.sqrt((xy[idx, 0] - fx[j]) ** 2 + (xy[idx, 1] - fy[j]) ** 2) / 1000.0
            base = pop[idx] if scen == "pop_diffusion" else built[idx]
            w = base * np.exp(-dd / LAMBDA_KM)
            if w.sum() <= 0: continue
        a = float(w[vuln[idx]].sum() / w.sum())
        if a > 0: kernels.append((idx, w / w.sum(), a))
    if not kernels: return None
    a = np.array([k[2] for k in kernels], float); return kernels, a / a.sum()

def poison_mask(kernels, ptarget, m, rng, max_rounds=60):
    """Sample facilities ~ ptarget; each poisons one cell from its kernel; until m distinct cells or stall."""
    seen = set(); attempts = 0; stall = 0; cap = max_rounds * m
    K = len(kernels)
    while len(seen) < m and attempts < cap:
        f = rng.choice(K, p=ptarget); idx, w, _ = kernels[f]
        c = idx[rng.choice(len(idx), p=w)]; attempts += 1
        if c not in seen: seen.add(int(c)); stall = 0
        else: stall += 1
    return np.array(sorted(seen), dtype=int)

def task(args):
    city, scen, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5)); vs = zscore(pop) - zscore(df["ndvi"].to_numpy())
    top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy(); m = int(round(RATE * n))
    kk = facility_kernels(city, df, vuln, scen)
    rows = []
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=draw).split(X)): fold[te] = i
        rng = np.random.default_rng(det_seed(seed, city, RATE, draw, "map_" + scen))
        if scen == "random_map":
            idx = rng.choice(n, size=min(m, n), replace=False)
        else:
            if kk is None: idx = np.array([], dtype=int)
            else: idx = poison_mask(kk[0], kk[1], m, rng)
        y_c = y.copy(); y_c[idx] -= DELTA
        def oof(yy):
            pred = np.zeros(n)
            for f in np.unique(fold):
                tr = fold != f; te = ~tr; pred[te] = make_model(model, TREES, seed).fit(X[tr], yy[tr]).predict(X[te])
            return pred
        pc = oof(y); clean_top = np.zeros(n, bool); clean_top[np.argsort(-pc)[:top_n]] = True
        pred = oof(y_c); order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
        dropped = vuln & clean_top & ~top; cv = vuln & clean_top
        rows.append(dict(city=city, scenario=scen, model=model, draw=draw, n=n, n_vuln=int(vuln.sum()), target_dose=m, achieved_dose=int(len(idx)),
                         dose_vuln_share=round(float(vuln[idx].mean()) if len(idx) else 0.0, 4), n_facilities_kernel=(len(kk[0]) if kk else 0),
                         dropout_pct=round(100.0 * dropped.sum() / max(cv.sum(), 1), 3),
                         jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                         spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                         bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                         budget_shift_per_10k=round(10000.0 * (float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9)) - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                         vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)))
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cities", nargs="+", default=CITIES); ap.add_argument("--models", nargs="+", default=["rf", "ridge"])
    ap.add_argument("--scenarios", nargs="+", default=SCENARIOS); ap.add_argument("--jobs", type=int, default=14)
    ap.add_argument("--out", default=os.path.join(HERE, "results", "mapping_draws.csv")); a = ap.parse_args(); t0 = time.time()
    tasks = [(c, s, m, SEED) for c in a.cities for s in a.scenarios for m in a.models]
    rows = []
    with Pool(min(a.jobs, len(tasks))) as pool:
        for i, res in enumerate(pool.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["scenario", "city", "model", "draw"]).reset_index(drop=True)
    os.makedirs(os.path.dirname(a.out), exist_ok=True); out.to_csv(a.out, index=False, lineterminator="\n")
    json.dump({"cities": a.cities, "scenarios": a.scenarios, "main_scenario": MAIN_SCENARIO, "models": a.models, "draws": DRAWS, "trees": TREES, "rate": RATE, "delta": DELTA,
               "lambda_km": LAMBDA_KM, "cutoff_km": CUTOFF_KM, "seed": SEED, "facility_source": "OpenStreetMap via Overpass API (fetch_osm_facilities.py, results/osm_facilities.json); no synthetic points needed - all 13 cities returned real OSM industrial/facility sites",
               "elapsed_s": round(time.time() - t0, 1), "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
              open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
