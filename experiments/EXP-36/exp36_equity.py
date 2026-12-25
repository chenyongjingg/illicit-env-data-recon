# -*- coding: utf-8 -*-
"""EXP-36 (Nature Cities): multi-dimensional equity outcomes under the EXP-21 out-of-fold protocol (rate 10%, delta 2 C, 30 draws).
Inequality indices are computed on predicted heat in kelvin (ratio scale): population-weighted Gini, Theil T with
between/within decomposition by vulnerable status, Atkinson (eps = 0.5 and 1). Group-level: population-weighted mean
predicted heat change (arm - clean) by population-density quintile (quintiles of cell population). Priority-list
representation: vulnerable share of the top-decile population (budget share) under each arm.
Outputs: results/equity_k_draws.csv, results/quintile_draws.csv, results/run_metadata.json
"""
import os, sys, json, time, argparse
import numpy as np, pandas as pd
from multiprocessing import Pool
from sklearn.model_selection import KFold
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1")); sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-29"))
from exp1_poisoning import make_model, zscore, FEATURES, det_seed
from exp29_multiobjective import load_city, ORIGINAL, ARCHIVED_EXTRA, NEW, wgini, theil_t, theil_decomp, atkinson
CITIES = ORIGINAL + ARCHIVED_EXTRA + NEW
TREES = 200; DRAWS = 30; RATE = 0.10; DELTA = 2.0; SEED = 7; ARMS = ["directional", "random", "threshold"]

def task(args):
    city, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy(); X = df[FEATURES].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5)); m = int(round(RATE * n)); w = np.maximum(pop, 0)
    top_n = int(round(0.10 * n)); T = float(np.percentile(y, 75))
    q = np.asarray(pd.qcut(pop, 5, labels=False, duplicates="drop")); nq = int(q.max()) + 1
    eq_rows = []; q_rows = []
    def oof(yy, fold):
        pred = np.zeros(n)
        for f in np.unique(fold):
            tr = fold != f; te = ~tr; pred[te] = make_model(model, TREES, seed).fit(X[tr], yy[tr]).predict(X[te])
        return pred
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=draw).split(X)): fold[te] = i
        pc = oof(y, fold); Kc = pc + 273.15
        def eqstats(K, tag):
            tb, tw = theil_decomp(K, w, vuln.astype(int))
            return dict(arm=tag, gini=round(wgini(K, w), 6), theil=round(theil_t(K, w), 7), theil_between=round(tb, 7), theil_within=round(tw, 7),
                        atkinson_05=round(atkinson(K, w, 0.5), 7), atkinson_1=round(atkinson(K, w, 1.0), 7))
        eq_rows.append(dict(city=city, model=model, draw=draw, **eqstats(Kc, "clean")))
        for gq in range(nq):
            mk = q == gq; q_rows.append(dict(city=city, model=model, draw=draw, quintile=gq + 1, arm="clean", dmean=0.0, pop=float(pop[mk].sum()), lst_mean=float(np.average(pc[mk], weights=w[mk]))))
        for arm in ARMS:
            rng = np.random.default_rng(det_seed(seed, city, RATE, draw, arm)); y_c = y.copy()
            if arm == "directional":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= DELTA
            elif arm == "random":
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx] -= DELTA
            else:
                pool = np.flatnonzero(vuln & (y > T))
                if len(pool) == 0: pool = np.flatnonzero(vuln)
                idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] = np.minimum(y_c[idx], T)
            pred = oof(y_c, fold); K = pred + 273.15
            eq_rows.append(dict(city=city, model=model, draw=draw, **eqstats(K, arm)))
            d = pred - pc
            for gq in range(nq):
                mk = q == gq
                q_rows.append(dict(city=city, model=model, draw=draw, quintile=gq + 1, arm=arm, dmean=float(np.average(d[mk], weights=w[mk])), pop=float(pop[mk].sum()), lst_mean=float(np.average(pred[mk], weights=w[mk]))))
    return eq_rows, q_rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cities", nargs="+", default=CITIES); ap.add_argument("--models", nargs="+", default=["rf", "gbm", "ridge"])
    ap.add_argument("--jobs", type=int, default=14); ap.add_argument("--outdir", default=os.path.join(HERE, "results")); a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True); t0 = time.time(); tasks = [(c, m, SEED) for c in a.cities for m in a.models]
    eq, qq = [], []
    with Pool(min(a.jobs, len(tasks))) as pool:
        for i, (r1, r2) in enumerate(pool.imap_unordered(task, tasks), 1):
            eq.extend(r1); qq.extend(r2); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    pd.DataFrame(eq).sort_values(["city", "model", "arm", "draw"]).to_csv(os.path.join(a.outdir, "equity_k_draws.csv"), index=False, lineterminator="\n")
    pd.DataFrame(qq).sort_values(["city", "model", "arm", "draw", "quintile"]).to_csv(os.path.join(a.outdir, "quintile_draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": a.cities, "models": a.models, "arms": ARMS, "rate": RATE, "delta": DELTA, "draws": DRAWS, "trees": TREES, "seed": SEED, "units": "predicted LST in kelvin (pred + 273.15)",
               "quintiles": "quintiles of cell population (pd.qcut(pop, 5)); dmean = population-weighted mean (pred_arm - pred_clean) in C per quintile",
               "elapsed_s": round(time.time() - t0, 1), "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, open(os.path.join(a.outdir, "run_metadata.json"), "w"), indent=1)
    print("wrote", len(eq), "equity rows,", len(qq), "quintile rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
