# -*- coding: utf-8 -*-
"""EXP-26: out-of-fold dose-matched controls (EXP-22 arms under the EXP-21 protocol).

Same design as EXP-22 (two controls at the same m as the directional arm: (i) nonvuln: m non-vulnerable cells lowered
by delta; (ii) randsign: m vulnerable cells shifted by +delta/-delta with equal probability) but evaluated
out-of-fold: 5-fold random CV (KFold shuffle, random_state=draw), 200 trees, contamination acting on training-fold
labels only, clean reference predictions from the same folds on clean labels. Contamination index sets use the EXP-22
seed key (identical to EXP-22's in-sample controls). The directional arm for contrasts is EXP-21 (identical folds and
seed key). Rate 10%, delta = 2 C, 30 draws, 3 cities x 3 models.
"""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
from sklearn.model_selection import KFold
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES, det_seed
TREES = 200; DRAWS = 30; RATE = 0.10; DELTA = 2.0; SEED = 7; ARMS = ["nonvuln", "randsign"]
CITIES = ["nanjing", "beijing", "shanghai"]; MODELS = ["rf", "gbm", "ridge"]

def oof(X, y, fold, kind, seed):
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
    m = int(round(RATE * n)); rows = []
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=draw).split(X)): fold[te] = i
        pc = oof(X, y, fold, model, seed)
        order = np.argsort(-pc); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
        clean_budget = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
        rho_clean = float(spearmanr(pc, vs).statistic)
        clean_vuln_in_top = int((clean_top & vuln).sum())
        for arm in ARMS:
            # EXP-22 seed key (identical index sets to the in-sample dose-matched controls)
            rng = np.random.default_rng(int(zlib.crc32(("%d|%s|%.4f|%d|%s|exp22" % (seed, city, RATE, draw, arm)).encode()) & 0x7FFFFFFF))
            y_c = y.copy()
            if arm == "nonvuln":
                pool = np.flatnonzero(~vuln); idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= DELTA
            else:
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False)
                signs = rng.choice([-1.0, 1.0], size=len(idx)); y_c[idx] += signs * DELTA
            pred = oof(X, y_c, fold, model, seed)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            dropped = vuln & clean_top & ~top
            rows.append(dict(city=city, model=model, arm=arm, rate_pct=round(100 * RATE, 1), draw=draw, n=n, n_vuln=int(vuln.sum()),
                             n_poisoned=int(len(idx)), vulnerable_dose=round(float(vuln[idx].sum() / max(n, 1)), 4),
                             dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                             jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                             spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                             bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                             budget_shift_per_10k=round(10000.0 * (clean_budget - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2),
                             rho_clean=round(rho_clean, 4), clean_vuln_in_top=clean_vuln_in_top))
    return rows

def main():
    t0 = time.time(); tasks = [(c, m, SEED) for c in CITIES for m in MODELS]
    rows = []
    with Pool(8) as p:
        for i, res in enumerate(p.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": CITIES, "models": MODELS, "arms_new": ARMS, "rate_pct": round(100 * RATE, 1), "draws": DRAWS, "trees": TREES,
               "folds": 5, "delta": DELTA, "seed": SEED, "elapsed_s": round(time.time() - t0, 1),
               "protocol": "out-of-fold 5-fold random CV (KFold shuffle, random_state=draw); 200 trees; contamination on training-fold labels only",
               "seed_key": "EXP-22 key '%d|city|%.4f|draw|arm|exp22' -> contamination index sets identical to EXP-22",
               "directional_source": "experiments/EXP-21/results/draws.csv (rate 10%, identical folds and seed key)",
               "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, open(os.path.join(HERE, "results", "run_metadata.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
