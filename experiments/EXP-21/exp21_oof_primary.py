# -*- coding: utf-8 -*-
"""EXP-21: out-of-fold (5-fold random CV) version of the primary EXP-1 design.
Identical contamination index sets to EXP-1 (same det_seed key), 3 cities x 3 models x rates {1,5,10,20}% x 3 arms x 30 draws;
for each draw/fold the model is trained on contaminated labels of the training folds and predicts the held-out fold.
Clean reference predictions use the same folds on clean labels. 200 trees (tractability; recorded in metadata)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
from sklearn.model_selection import KFold
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES, det_seed
TREES = 200; DRAWS = 30; RATES = [0.01, 0.05, 0.10, 0.20]; ARMS = ["directional", "random", "threshold"]

def oof(df, y, X, fold, kind, seed):
    pred = np.zeros(len(y))
    for f in np.unique(fold):
        tr = fold != f; te = ~tr
        pred[te] = make_model(kind, TREES, seed).fit(X[tr], y[tr]).predict(X[te])
    return pred

def task(args):
    city, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    T = float(np.percentile(y, 75)); rows = []
    for rate in RATES:
        m = int(round(rate * n))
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
                    idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= 2.0
                elif arm == "random":
                    idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx] -= 2.0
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
    t0 = time.time(); tasks = [(c, m, 7) for c in ["nanjing", "beijing", "shanghai"] for m in ["rf", "gbm", "ridge"]]
    rows = []
    with Pool(8) as p:
        for i, res in enumerate(p.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "rate_pct", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": ["nanjing", "beijing", "shanghai"], "models": ["rf", "gbm", "ridge"], "rates": RATES, "arms": ARMS, "draws": DRAWS,
               "trees": TREES, "folds": 5, "delta": 2.0, "seed": 7, "elapsed_s": round(time.time() - t0, 1),
               "seed_scheme": "same det_seed as EXP-1 (indices identical to EXP-1); folds KFold(shuffle, random_state=draw)",
               "evaluation": "out-of-fold (5-fold random CV)"}, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))
if __name__ == "__main__": main()
