# -*- coding: utf-8 -*-
"""Three-city residual-screen AUC (replaces the two-city EXP-3 residual screen): 3 cities x rates {5,10,20}% x
arms {directional, random} x 30 draws, deterministic seeds, 5-fold CV RF residuals. Parallel over city."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from multiprocessing import Pool
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold
from sklearn.metrics import roc_auc_score
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city
FEAT = ["ndvi", "built_frac", "log_pop", "x_km", "y_km"]

def run(args):
    city, rate = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5)); X = df[FEAT].to_numpy()
    rows = []
    for rate in [rate]:
        m = int(round(rate * n))
        for draw in range(30):
            for arm in ("directional", "random"):
                seed = int(zlib.crc32(("%d|%s|%.4f|%d|%s|rauc" % (7, city, rate, draw, arm)).encode()) & 0x7FFFFFFF)
                rng = np.random.default_rng(seed); y_c = y.copy()
                pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
                idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= 2.0
                pois = np.zeros(n, bool); pois[idx] = True
                oof = np.zeros(n); kf = KFold(5, shuffle=True, random_state=draw)
                for tr, te in kf.split(X):
                    oof[te] = RandomForestRegressor(n_estimators=150, random_state=7, min_samples_leaf=2, n_jobs=1).fit(X[tr], y_c[tr]).predict(X[te])
                res = y_c - oof
                if pois.sum() and (~pois).sum():
                    auc = roc_auc_score(pois, -res); neg = res[~pois]; pos = res[pois]
                    t5 = np.percentile(neg, 5); t10 = np.percentile(neg, 10)
                    rows.append(dict(city=city, rate_pct=round(100 * rate), arm=arm, draw=draw, auc=auc,
                                     tpr5=float((pos < t5).mean()), tpr10=float((pos < t10).mean())))
    return rows

def main():
    t0 = time.time()
    tasks = [(c, r) for c in ["nanjing", "beijing", "shanghai"] for r in (0.05, 0.10, 0.20)]
    with Pool(5) as p: out = p.map(run, tasks)
    d = pd.DataFrame([r for sub in out for r in sub]); d.to_csv(os.path.join(HERE, "results", "residual_draws_3city.csv"), index=False)
    g = d.groupby(["arm", "rate_pct"]).agg(auc_mean=("auc", "mean"), auc_lo=("auc", "quantile"), auc_hi=("auc", "quantile"),
        tpr5=("tpr5", "mean"), tpr10=("tpr10", "mean")).reset_index()
    # quantile(0.025/0.975) properly
    g2 = d.groupby(["arm", "rate_pct"]).agg(auc_mean=("auc", "mean"), auc_lo=("auc", lambda s: s.quantile(.025)), auc_hi=("auc", lambda s: s.quantile(.975)),
                                             tpr5=("tpr5", "mean"), tpr10=("tpr10", "mean"), res_pois=("auc", "size")).reset_index()
    g2.to_csv(os.path.join(HERE, "results", "residual_summary_3city.csv"), index=False)
    json.dump({"cities": ["nanjing", "beijing", "shanghai"], "rates": [5, 10, 20], "arms": ["directional", "random"], "draws": 30,
               "elapsed_s": round(time.time() - t0, 1)}, open(os.path.join(HERE, "results", "residual_run_metadata.json"), "w"), indent=1)
    print(g2.round(3).to_string(index=False)); print("elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
