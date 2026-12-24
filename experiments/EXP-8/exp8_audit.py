# -*- coding: utf-8 -*-
"""EXP-8: risk-based audit vs random audit under equal budget (3 cities, 30 draws, 10% contamination).
Strategies: random; residual-score (low OOF residual); uncertainty (RF tree sd); local Moran of residuals;
combined rank (residual + local Moran). Audit coverage 1-30%; re-measurement noise sigma=0.5 C, flag if
reported < re-measured - 1.5 C. Deterministic seeds; Pool over (city, arm)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, zscore
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold

FRACS = [0.01, 0.05, 0.10, 0.20, 0.30]; TAU = 1.5; SIGMA = 0.5; DELTA = 2.0; DRAWS = 30; RATE = 0.10

def det_seed(seed, city, draw, arm):
    return int(zlib.crc32(("%d|%s|%d|%s" % (seed, city, draw, arm)).encode()) & 0x7FFFFFFF)

def local_moran(resid, xy, k=6):
    d, idx = cKDTree(xy).query(xy, k=k + 1); idx = idx[:, 1:]
    z = (resid - resid.mean()) / resid.std()
    lag = z[idx].mean(axis=1)
    return z * lag

def rank01(s):
    r = np.argsort(np.argsort(s)) / max(len(s) - 1, 1); return r

def run_task(args):
    city, arm, draws = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    xy = df[["x_km", "y_km"]].to_numpy(); X = df[["ndvi", "built_frac", "log_pop", "x_km", "y_km"]].to_numpy()
    rows = []; m = int(round(RATE * n))
    for draw in range(draws):
        rng = np.random.default_rng(det_seed(7, city, draw, arm))
        y_c = y.copy()
        pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
        idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= DELTA
        poisoned = np.zeros(n, bool); poisoned[idx] = True
        # OOF residuals and uncertainty from 5-fold RF
        oof = np.zeros(n); unc = np.zeros(n); kf = KFold(5, shuffle=True, random_state=draw)
        for tr, te in kf.split(X):
            rf = RandomForestRegressor(n_estimators=200, random_state=7, min_samples_leaf=2, n_jobs=1).fit(X[tr], y_c[tr])
            oof[te] = rf.predict(X[te])
            unc[te] = np.std([t.predict(X[te]) for t in rf.estimators_], axis=0)
        resid = y_c - oof
        lm = local_moran(resid, xy)
        re = y + np.random.default_rng(draw + 4242).normal(0, SIGMA, n)
        flag_possible = (y_c - re) < -TAU
        scores = {"random": np.random.default_rng(draw + 77).random(n),
                  "residual": -resid,                      # most negative residual first
                  "uncertainty": unc,
                  "local_moran": lm,
                  "combined": rank01(-resid) + rank01(lm)}
        for strat, s in scores.items():
            order = np.argsort(-s)
            for f in FRACS:
                k = max(1, int(round(f * n))); audited = np.zeros(n, bool); audited[order[:k]] = True
                flagged = audited & flag_possible
                rows.append(dict(city=city, arm=arm, draw=draw, strategy=strat, audit_frac=f, n_audited=int(audited.sum()),
                                 n_poisoned=int(poisoned.sum()), detected=int((flagged & poisoned).sum()),
                                 false_positives=int((flagged & ~poisoned).sum())))
    return rows

def main():
    t0 = time.time(); cities = ["nanjing", "beijing", "shanghai"]
    tasks = [(c, a, DRAWS) for c in cities for a in ("directional", "random")]
    rows = []
    with Pool(6) as pool:
        for i, res in enumerate(pool.imap_unordered(run_task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    d = pd.DataFrame(rows); d.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    g = d.groupby(["arm", "strategy", "audit_frac"]).agg(n_poisoned=("n_poisoned", "sum"), detected=("detected", "sum"),
                                                          fp=("false_positives", "sum"), n_audited=("n_audited", "sum")).reset_index()
    g["TPR"] = g.detected / g.n_poisoned; g["FPR_per_audit"] = g.fp / g.n_audited
    g["PPV"] = g.detected / (g.detected + g.fp).replace(0, np.nan)
    g["audits_per_caught"] = g.n_audited / g.detected.replace(0, np.nan)
    g.to_csv(os.path.join(HERE, "results", "summary.csv"), index=False)
    json.dump({"cities": cities, "arms": ["directional", "random"], "strategies": ["random", "residual", "uncertainty", "local_moran", "combined"],
               "audit_fracs": FRACS, "tau": TAU, "sigma": SIGMA, "delta": DELTA, "rate": RATE, "draws": DRAWS,
               "elapsed_s": round(time.time() - t0, 1)}, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print(g[g.arm == "directional"].round(3).to_string(index=False))

if __name__ == "__main__":
    main()
