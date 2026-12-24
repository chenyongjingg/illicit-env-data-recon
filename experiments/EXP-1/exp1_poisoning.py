# -*- coding: utf-8 -*-
"""EXP-1: multi-city, multi-model directional ('compliance-pass') contamination experiment.

Deterministic seeds (zlib.crc32 of a canonical key), parallelised over (city, model, rate) tasks.
Inputs : cell-level tables from the archived ScienceDB release (real Landsat 8 LST/NDVI, GHSL population).
Design : 3 cities (Nanjing, Beijing, Shanghai) x 3 model classes (rf, gbm, ridge)
         x rates {1,5,10,20}% x arms {directional, random, threshold} x 30 draws.
"""
import os, sys, json, time, argparse, platform, zlib
import numpy as np, pandas as pd, sklearn
from scipy.stats import spearmanr
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
ARCH = os.path.join(ROOT, "experiments", "_archive_sciencedb")
FEATURES = ["ndvi", "built_frac", "log_pop", "x_km", "y_km"]

def zscore(x):
    sd = np.std(x); return (x - np.mean(x)) / sd if sd > 0 else np.zeros_like(x)

def det_seed(seed, city, rate, draw, arm):
    key = "%d|%s|%.4f|%d|%s" % (seed, city, rate, draw, arm)
    return int(zlib.crc32(key.encode("utf-8")) & 0x7FFFFFFF)

def make_model(kind, trees, seed):
    from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
    from sklearn.linear_model import Ridge
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    if kind == "rf": return RandomForestRegressor(n_estimators=trees, random_state=seed, n_jobs=1, min_samples_leaf=2)
    if kind == "gbm": return GradientBoostingRegressor(n_estimators=trees, max_depth=3, learning_rate=0.05, random_state=seed)
    if kind == "ridge": return make_pipeline(StandardScaler(), Ridge(alpha=1.0))
    raise ValueError(kind)

def load_city(city):
    p = os.path.join(ARCH, "nanjing", "results", "cities", city, "cells.csv")
    df = pd.read_csv(p)
    df["built_frac"] = df["built_frac"].fillna(0.0)
    df["log_pop"] = np.log1p(df["pop"].clip(lower=0)); df["x_km"] = df["x_utm"] / 1000.0; df["y_km"] = df["y_utm"] / 1000.0
    return df

def run_task(task):
    city, model, rate, arms, draws, trees, delta, seed, top_fraction, pop_percentile = task
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    pop_thr = np.percentile(pop, pop_percentile); ndvi_thr = float(df["ndvi"].quantile(0.5))
    vuln = ((pop >= pop_thr) & (df["ndvi"] <= ndvi_thr))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy())
    top_n = int(round(top_fraction * n)); T = float(np.percentile(y, 75))
    X = df[FEATURES].to_numpy()
    pred_clean = make_model(model, trees, seed).fit(X, y).predict(X)
    order = np.argsort(-pred_clean); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    rho_clean = float(spearmanr(pred_clean, vs).statistic)
    clean_vuln_in_top = int((clean_top & vuln).sum())
    clean_budget_vuln = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
    rows = []
    m = int(round(rate * n))
    for draw in range(draws):
        for arm in arms:
            rng = np.random.default_rng(det_seed(seed, city, rate, draw, arm))
            y_c = y.copy(); idx_set = np.array([], dtype=int)
            if arm == "directional":
                idx_set = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx_set] -= delta
            elif arm == "random":
                idx_set = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx_set] -= delta
            elif arm == "threshold":
                pool = np.flatnonzero(vuln & (y > T))
                if len(pool) == 0: pool = np.flatnonzero(vuln)
                idx_set = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx_set] = np.minimum(y_c[idx_set], T)
            pred = make_model(model, trees, seed).fit(X, y_c).predict(X)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            vi_clean = vuln & clean_top; dropped = vi_clean & ~top
            dropout = 100.0 * dropped.sum() / max(vi_clean.sum(), 1)
            jac = np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)
            rho = float(spearmanr(pred, vs).statistic)
            bias = float(np.mean(pred[vuln] - y[vuln]))
            buget_vuln = float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))
            rows.append(dict(city=city, model=model, arm=arm, rate_pct=round(100 * rate, 1), draw=draw,
                             n=n, n_vuln=int(vuln.sum()), n_poisoned=int(len(idx_set)),
                             dropout_pct=round(dropout, 3), jaccard=round(jac, 4), spearman_rho=round(rho, 4),
                             bias_vulnerable_c=round(bias, 3), clean_budget_vuln_share=round(clean_budget_vuln, 4),
                             budget_vuln_share=round(buget_vuln, 4),
                             budget_shift_per_10k=round(10000.0 * (clean_budget_vuln - buget_vuln), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2),
                             rho_clean=round(rho_clean, 4), clean_vuln_in_top=clean_vuln_in_top))
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cities", nargs="+", default=["nanjing", "beijing", "shanghai"])
    ap.add_argument("--models", nargs="+", default=["rf", "gbm", "ridge"])
    ap.add_argument("--rates", nargs="+", type=float, default=[0.01, 0.05, 0.10, 0.20])
    ap.add_argument("--arms", nargs="+", default=["directional", "random", "threshold"])
    ap.add_argument("--draws", type=int, default=30)
    ap.add_argument("--trees", type=int, default=300)
    ap.add_argument("--delta", type=float, default=2.0)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--top-fraction", type=float, default=0.10)
    ap.add_argument("--pop-percentile", type=float, default=70.0)
    ap.add_argument("--jobs", type=int, default=12)
    ap.add_argument("--out", default=os.path.join(HERE, "results", "draws.csv"))
    a = ap.parse_args()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    tasks = [(c, m, r, tuple(a.arms), a.draws, a.trees, a.delta, a.seed, a.top_fraction, a.pop_percentile)
             for c in a.cities for m in a.models for r in a.rates]
    t0 = time.time(); rows = []
    with Pool(processes=min(a.jobs, len(tasks))) as pool:
        for i, res in enumerate(pool.imap_unordered(run_task, tasks), 1):
            rows.extend(res); print("done task %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "rate_pct", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(a.out, index=False, lineterminator="\n")
    meta = {"cities": a.cities, "models": a.models, "rates": a.rates, "arms": a.arms, "draws": a.draws,
            "trees": a.trees, "delta": a.delta, "seed": a.seed, "top_fraction": a.top_fraction,
            "pop_percentile": a.pop_percentile, "python": platform.python_version(), "sklearn": sklearn.__version__,
            "numpy": np.__version__, "pandas": pd.__version__, "elapsed_s": round(time.time() - t0, 1),
            "seed_scheme": "zlib.crc32('%d|city|rate|draw|arm') deterministic across processes",
            "data_source": "ScienceDB archive (Landsat 8 Collection 2 L2; GHSL R2023A); cells.csv per city"}
    json.dump(meta, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote", a.out, len(out), "rows; elapsed", round(time.time() - t0, 1), "s")

if __name__ == "__main__":
    main()
