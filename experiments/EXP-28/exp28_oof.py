# -*- coding: utf-8 -*-
"""EXP-28 (Nature Cities): out-of-fold (5-fold random CV) primary protocol across the expanded city set.

Reuses the EXP-21 protocol verbatim on the cell tables of 13 cities: 3 original (nanjing, beijing, shanghai),
5 archived Chinese extension cities (hangzhou, hefei, wuhan, xian, zhengzhou; same pipeline, archived ScienceDB
build) and 5 new cities fetched in EXP-28 (phoenix, delhi, singapore, athens, berlin).
Design: 5-fold KFold(shuffle, random_state=draw); contamination applied to training-fold labels only (direction
toward 'pass': y - 2.0 C on vulnerable cells for the directional arm; random arm draws the same number of cells
from all cells; threshold arm caps vulnerable high-LST cells at the 75th percentile); predictions are out-of-fold.
200 trees (EXP-21 convention), rates {1,5,10,20}%, 30 draws, seed 7, contamination seeds identical to EXP-1/EXP-21
(det_seed key includes the city name).

Output: results/oof_draws.csv, results/oof_run_metadata.json
"""
import os, sys, json, time, zlib, argparse
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
from sklearn.model_selection import KFold
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import make_model, zscore, FEATURES, det_seed
ARCH_CITIES = os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "cities")
NEW_CITIES = os.path.join(HERE, "results", "cities")
NEW = ["phoenix", "delhi", "singapore", "athens", "berlin"]
ARCHIVED_EXTRA = ["hangzhou", "hefei", "wuhan", "xian", "zhengzhou"]
ORIGINAL = ["nanjing", "beijing", "shanghai"]
TREES = 200; DRAWS = 30; RATES = [0.01, 0.05, 0.10, 0.20]; ARMS = ["directional", "random", "threshold"]
DELTA = 2.0

def load_city(city):
    p = os.path.join(ARCH_CITIES, city, "cells.csv")
    if not os.path.exists(p): p = os.path.join(NEW_CITIES, city, "cells.csv")
    df = pd.read_csv(p)
    df["built_frac"] = df["built_frac"].fillna(0.0)
    df["log_pop"] = np.log1p(df["pop"].clip(lower=0)); df["x_km"] = df["x_utm"] / 1000.0; df["y_km"] = df["y_utm"] / 1000.0
    return df

def oof(df, y, X, fold, kind, seed):
    pred = np.zeros(len(y))
    for f in np.unique(fold):
        tr = fold != f; te = ~tr
        pred[te] = make_model(kind, TREES, seed).fit(X[tr], y[tr]).predict(X[te])
    return pred

def task(args):
    city, model, rate, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    T = float(np.percentile(y, 75)); rows = []; m = int(round(rate * n))
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=draw).split(X)): fold[te] = i
        pc = oof(df, y, X, fold, model, seed)
        order = np.argsort(-pc); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
        clean_budget = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
        rho_clean = float(spearmanr(pc, vs).statistic)
        for arm in ARMS:
            rng = np.random.default_rng(det_seed(seed, city, rate, draw, arm))
            y_c = y.copy()
            if arm == "directional":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= DELTA
            elif arm == "random":
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx] -= DELTA
            else:
                pool = np.flatnonzero(vuln & (y > T))
                if len(pool) == 0: pool = np.flatnonzero(vuln)
                idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] = np.minimum(y_c[idx], T)
            pred = oof(df, y_c, X, fold, model, seed)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            dropped = vuln & clean_top & ~top
            rows.append(dict(city=city, model=model, arm=arm, rate_pct=round(100 * rate, 1), draw=draw, n=n, n_vuln=int(vuln.sum()),
                             n_poisoned=int(len(idx)), dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                             jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                             spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                             bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                             budget_shift_per_10k=round(10000.0 * (clean_budget - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2),
                             rho_clean=round(rho_clean, 4), clean_vuln_in_top=int((clean_top & vuln).sum())))
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cities", nargs="+", default=NEW + ARCHIVED_EXTRA)
    ap.add_argument("--models", nargs="+", default=["rf", "gbm", "ridge"])
    ap.add_argument("--rates", nargs="+", type=float, default=RATES)
    ap.add_argument("--jobs", type=int, default=14)
    ap.add_argument("--out", default=os.path.join(HERE, "results", "oof_draws.csv"))
    ap.add_argument("--append", action="store_true", help="merge with existing out (drop rows of the same cities/models/rates first)")
    a = ap.parse_args(); t0 = time.time()
    tasks = [(c, m, r, 7) for c in a.cities for m in a.models for r in a.rates]
    rows = []
    with Pool(min(a.jobs, len(tasks))) as pool:
        for i, res in enumerate(pool.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows)
    if a.append and os.path.exists(a.out):
        old = pd.read_csv(a.out)
        key = lambda d: d.set_index(["city", "model", "rate_pct", "arm", "draw"]).index
        old = old[~old.set_index(["city", "model", "rate_pct", "arm", "draw"]).index.isin(out.set_index(["city", "model", "rate_pct", "arm", "draw"]).index)]
        out = pd.concat([old, out], ignore_index=True)
    out = out.sort_values(["city", "model", "rate_pct", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(a.out, index=False, lineterminator="\n")
    meta_path = os.path.join(HERE, "results", "oof_run_metadata.json")
    meta = json.load(open(meta_path, encoding="utf-8")) if (a.append and os.path.exists(meta_path)) else {}
    meta.update({"protocol": "EXP-21 out-of-fold (5-fold random CV); same det_seed key as EXP-1/EXP-21; KFold shuffle random_state=draw",
                 "trees": TREES, "folds": 5, "delta": DELTA, "seed": 7, "draws": DRAWS, "arms": ARMS, "rates": RATES,
                 "last_run": {"cities": a.cities, "models": a.models, "rows_added": int(len(rows)), "elapsed_s": round(time.time() - t0, 1),
                              "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}})
    json.dump(meta, open(meta_path, "w", encoding="utf-8"), indent=1)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
