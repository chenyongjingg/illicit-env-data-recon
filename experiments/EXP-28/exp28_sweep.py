# -*- coding: utf-8 -*-
"""EXP-28 (Nature Cities): replicate the EXP-7 delta x rate sweep on the new cities.

Same design as EXP-7 (in-sample protocol): delta in {0.5,1,1.5,2,2.5,3} C x rate {1,5,10,20}% x models rf/gbm/ridge
x 30 draws x arms {directional, random}; 300 trees; seed 7; identical det_seed key (zlib.crc32('%d|city|rate|delta|draw|arm')).
Cities: the five new cities (phoenix, delhi, singapore, athens, berlin). Output: results/sweep_draws.csv.
"""
import os, sys, json, time, argparse, zlib
import numpy as np, pandas as pd, sklearn
from scipy.stats import spearmanr
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import make_model, zscore, FEATURES
from exp28_oof import load_city
NEW = ["phoenix", "delhi", "singapore", "athens", "berlin"]

def det_seed(seed, city, rate, delta, draw, arm):
    return int(zlib.crc32(("%d|%s|%.4f|%.2f|%d|%s" % (seed, city, rate, delta, draw, arm)).encode()) & 0x7FFFFFFF)

def task(args):
    city, model, delta, rate, draws, trees, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    pc = make_model(model, trees, seed).fit(X, y).predict(X)
    order = np.argsort(-pc); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    clean_budget_vuln = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
    rows = []; m = int(round(rate * n))
    for draw in range(draws):
        for arm in ("directional", "random"):
            rng = np.random.default_rng(det_seed(seed, city, rate, delta, draw, arm))
            y_c = y.copy(); pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
            idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= delta
            pred = make_model(model, trees, seed).fit(X, y_c).predict(X)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            dropped = vuln & clean_top & ~top
            rows.append(dict(city=city, model=model, delta=delta, rate_pct=round(100 * rate, 1), arm=arm, draw=draw,
                             dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                             jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                             spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                             bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                             budget_shift_per_10k=round(10000.0 * (clean_budget_vuln - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)))
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cities", nargs="+", default=NEW)
    ap.add_argument("--models", nargs="+", default=["rf", "gbm", "ridge"])
    ap.add_argument("--deltas", nargs="+", type=float, default=[0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    ap.add_argument("--rates", nargs="+", type=float, default=[0.01, 0.05, 0.10, 0.20])
    ap.add_argument("--draws", type=int, default=30)
    ap.add_argument("--trees", type=int, default=300)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--jobs", type=int, default=14)
    ap.add_argument("--out", default=os.path.join(HERE, "results", "sweep_draws.csv"))
    a = ap.parse_args(); t0 = time.time()
    tasks = [(c, m, d, r, a.draws, a.trees, a.seed) for c in a.cities for m in a.models for d in a.deltas for r in a.rates]
    rows = []
    with Pool(min(a.jobs, len(tasks))) as pool:
        for i, res in enumerate(pool.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "delta", "rate_pct", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(a.out, index=False, lineterminator="\n")
    meta = {"cities": a.cities, "models": a.models, "deltas": a.deltas, "rates": a.rates, "arms": ["directional", "random"],
            "draws": a.draws, "trees": a.trees, "seed": a.seed, "elapsed_s": round(time.time() - t0, 1),
            "sklearn": sklearn.__version__, "numpy": np.__version__, "pandas": pd.__version__,
            "seed_scheme": "zlib.crc32('%d|city|rate|delta|draw|arm') - identical to EXP-7", "protocol": "EXP-7 in-sample sweep",
            "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    json.dump(meta, open(os.path.join(HERE, "results", "sweep_run_metadata.json"), "w"), indent=1)
    print("wrote", a.out, len(out), "rows; elapsed", round(time.time() - t0, 1), "s")

if __name__ == "__main__":
    main()
