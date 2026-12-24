# -*- coding: utf-8 -*-
"""EXP-14 (b): do risk-based audit strategies change under spatially clustered contamination?
3 cities x {independent, clustered} x 30 draws, 10% directional contamination, delta = 2 C.
Strategies as in EXP-8: random, residual score, uncertainty, local Moran, combined; coverage 1-30%.
Also ROC AUC of the residual score (poisoned vs clean). Deterministic seeds; Pool over (city, mode)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from multiprocessing import Pool
from scipy.spatial import cKDTree
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold
from sklearn.metrics import roc_auc_score
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1")); sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-14"))
from exp1_poisoning import load_city
from exp14_clustered import clustered_indices

FRACS = [0.01, 0.05, 0.10, 0.20, 0.30]; TAU = 1.5; SIGMA = 0.5; DELTA = 2.0; DRAWS = 30; RATE = 0.10

def det_seed(seed, city, draw, mode):
    return int(zlib.crc32(("%d|%s|%d|%s|exp14det" % (seed, city, draw, mode)).encode()) & 0x7FFFFFFF)

def local_moran(resid, xy, k=6):
    d, idx = cKDTree(xy).query(xy, k=k + 1); idx = idx[:, 1:]
    z = (resid - resid.mean()) / resid.std(); return z * z[idx].mean(axis=1)

def rank01(s): return np.argsort(np.argsort(s)) / max(len(s) - 1, 1)

def run_task(args):
    city, mode, draws = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    xy = df[["x_km", "y_km"]].to_numpy(); X = df[["ndvi", "built_frac", "log_pop", "x_km", "y_km"]].to_numpy()
    m = int(round(RATE * n)); rows = []
    for draw in range(draws):
        rng = np.random.default_rng(det_seed(7, city, draw, mode))
        y_c = y.copy()
        if mode == "independent":
            idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False)
        else:
            idx, _ = clustered_indices(rng, xy, np.flatnonzero(vuln), min(m, int(vuln.sum())))
        y_c[idx] -= DELTA; poisoned = np.zeros(n, bool); poisoned[idx] = True
        oof = np.zeros(n); unc = np.zeros(n); kf = KFold(5, shuffle=True, random_state=draw)
        for tr, te in kf.split(X):
            rf = RandomForestRegressor(n_estimators=200, random_state=7, min_samples_leaf=2, n_jobs=1).fit(X[tr], y_c[tr])
            oof[te] = rf.predict(X[te]); unc[te] = np.std([t.predict(X[te]) for t in rf.estimators_], axis=0)
        resid = y_c - oof; lm = local_moran(resid, xy)
        try: auc = float(roc_auc_score(poisoned, -resid))
        except Exception: auc = np.nan
        re = y + np.random.default_rng(draw + 4242).normal(0, SIGMA, n); flag_possible = (y_c - re) < -TAU
        scores = {"random": np.random.default_rng(draw + 77).random(n), "residual": -resid, "uncertainty": unc,
                  "local_moran": lm, "combined": rank01(-resid) + rank01(lm)}
        for strat, s in scores.items():
            order = np.argsort(-s)
            for f in FRACS:
                k = max(1, int(round(f * n))); audited = np.zeros(n, bool); audited[order[:k]] = True
                flagged = audited & flag_possible
                rows.append(dict(city=city, mode=mode, draw=draw, strategy=strat, audit_frac=f, n_audited=int(audited.sum()),
                                 n_poisoned=int(poisoned.sum()), detected=int((flagged & poisoned).sum()), fp=int((flagged & ~poisoned).sum()), auc=auc))
    return rows

def main():
    t0 = time.time(); tasks = [(c, m, DRAWS) for c in ["nanjing", "beijing", "shanghai"] for m in ("independent", "clustered")]
    rows = []
    with Pool(6) as p:
        for i, res in enumerate(p.imap_unordered(run_task, tasks), 1):
            rows.extend(res); print("done %d/%d %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    d = pd.DataFrame(rows); d.to_csv(os.path.join(HERE, "results", "detection_draws.csv"), index=False, lineterminator="\n")
    g = d.groupby(["mode", "strategy", "audit_frac"]).agg(n_poisoned=("n_poisoned", "sum"), detected=("detected", "sum"), fp=("fp", "sum"), n_audited=("n_audited", "sum")).reset_index()
    g["TPR"] = g.detected / g.n_poisoned; g["PPV"] = g.detected / (g.detected + g.fp).replace(0, np.nan); g["audits_per_caught"] = g.n_audited / g.detected.replace(0, np.nan)
    g.to_csv(os.path.join(HERE, "results", "detection_summary.csv"), index=False)
    auc = d.groupby(["mode", "draw"]).auc.first().groupby("mode").agg(["mean", "std"]).reset_index()
    # per-draw auc distribution summary
    dd = d.drop_duplicates(["mode", "city", "draw"])[["mode", "city", "draw", "auc"]]
    ddg = dd.groupby("mode").auc.agg(["mean", lambda s: s.quantile(.025), lambda s: s.quantile(.975)]).reset_index()
    ddg.columns = ["mode", "auc_mean", "auc_lo", "auc_hi"]; ddg.to_csv(os.path.join(HERE, "results", "auc_summary.csv"), index=False)
    json.dump({"cities": ["nanjing", "beijing", "shanghai"], "modes": ["independent", "clustered"], "draws": DRAWS, "rate": RATE, "delta": DELTA,
               "elapsed_s": round(time.time() - t0, 1)}, open(os.path.join(HERE, "results", "detection_run_metadata.json"), "w"), indent=1)
    print(g[(g.audit_frac == 0.10)].round(3).to_string(index=False)); print(ddg.round(3).to_string(index=False))

if __name__ == "__main__":
    main()
