# -*- coding: utf-8 -*-
"""EXP-14 (a): spatially clustered ('supplier service radius') contamination vs independent contamination.
Clustered arms: contaminated cells are drawn as compact clusters around randomly placed supplier centres
(radius 4 km, greedy non-overlapping coverage) instead of independently; directional targets vulnerable cells,
random targets all cells. delta in {0.5..3.0} C, rates {1,5,10,20}%, 3 cities x 3 models x 30 draws.
Independent arms are the EXP-7 draws (same seeds scheme, different arm tag). Deterministic seeds; Pool."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES

RADIUS_KM = 4.0; TREES = 150; DRAWS = 30; DELTAS = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]; RATES = [0.01, 0.05, 0.10, 0.20]

def det_seed(seed, city, rate, delta, draw, arm):
    return int(zlib.crc32(("%d|%s|%.4f|%.2f|%d|%s|cluster" % (seed, city, rate, delta, draw, arm)).encode()) & 0x7FFFFFFF)

def clustered_indices(rng, xy, pool, m, radius=RADIUS_KM):
    pool = np.asarray(pool); chosen = []; chosen_set = set()
    order = rng.permutation(pool); ci = 0
    while len(chosen) < m and ci < len(order):
        c = order[ci]; ci += 1
        if c in chosen_set: continue
        d = np.hypot(xy[pool, 0] - xy[c, 0], xy[pool, 1] - xy[c, 1])
        members = [c] + list(rng.permutation(pool[d <= radius]))
        for mem in members:
            if mem not in chosen_set:
                chosen_set.add(int(mem)); chosen.append(int(mem))
                if len(chosen) >= m: break
    return np.array(sorted(chosen)), (ci)

def task(args):
    city, model, delta, rate, draws, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    xy = df[["x_km", "y_km"]].to_numpy(); m = int(round(rate * n))
    pc = make_model(model, TREES, seed).fit(X, y).predict(X)
    order = np.argsort(-pc); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    clean_budget_vuln = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
    rows = []
    for draw in range(draws):
        for arm in ("directional", "random"):
            rng = np.random.default_rng(det_seed(seed, city, rate, delta, draw, arm))
            pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
            idx, n_centers = clustered_indices(rng, xy, pool, min(m, len(pool)))
            y_c = y.copy(); y_c[idx] -= delta
            pred = make_model(model, TREES, seed).fit(X, y_c).predict(X)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            dropped = vuln & clean_top & ~top
            rows.append(dict(city=city, model=model, arm=arm, contamination="clustered", delta=delta, rate_pct=round(100 * rate, 1), draw=draw,
                             n_poisoned=int(len(idx)), n_centers=int(n_centers),
                             dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                             jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                             spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                             bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                             budget_shift_per_10k=round(10000.0 * (clean_budget_vuln - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)))
    return rows

def main():
    t0 = time.time(); cities = ["nanjing", "beijing", "shanghai"]; models = ["rf", "gbm", "ridge"]
    tasks = [(c, m, d, r, DRAWS, 7) for c in cities for m in models for d in DELTAS for r in RATES]
    rows = []
    with Pool(8) as pool:
        for i, res in enumerate(pool.imap_unordered(task, tasks), 1):
            rows.extend(res); print("task %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "delta", "rate_pct", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(os.path.join(HERE, "results", "clustered_draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": cities, "models": models, "deltas": DELTAS, "rates": RATES, "arms": ["directional", "random"], "draws": DRAWS,
               "radius_km": RADIUS_KM, "trees": TREES, "seed": 7, "elapsed_s": round(time.time() - t0, 1),
               "seed_scheme": "zlib.crc32('seed|city|rate|delta|draw|arm|cluster')",
               "independent_arms_source": "experiments/EXP-7/results/draws.csv (same delta/rate/city/model, independent sampling)"},
              open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
