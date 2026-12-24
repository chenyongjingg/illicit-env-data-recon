# -*- coding: utf-8 -*-
"""EXP-22: dose-matched controls for the directional arm (in-sample, EXP-1 protocol, 300 trees).
New arms: (1) nonvuln: same number m of NON-vulnerable cells lowered by delta (tests targeting vs dose);
(2) randsign: m vulnerable cells, signs randomised +/- delta (same vulnerable-cell dose, no direction).
Directional arm is taken from EXP-1 (identical seed key -> identical draws)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES
RATES = [0.01, 0.05, 0.10, 0.20]; DRAWS = 30; TREES = 300; DELTA = 2.0

def task(args):
    city, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    pc = make_model(model, TREES, seed).fit(X, y).predict(X)
    order = np.argsort(-pc); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    clean_budget = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9)); rows = []
    for rate in RATES:
        m = int(round(rate * n))
        for draw in range(DRAWS):
            for arm in ("nonvuln", "randsign"):
                rng = np.random.default_rng(int(zlib.crc32(("%d|%s|%.4f|%d|%s|exp22" % (seed, city, rate, draw, arm)).encode()) & 0x7FFFFFFF))
                y_c = y.copy()
                if arm == "nonvuln":
                    pool = np.flatnonzero(~vuln); idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= DELTA
                else:
                    idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False)
                    signs = rng.choice([-1.0, 1.0], size=len(idx)); y_c[idx] += signs * DELTA
                pred = make_model(model, TREES, seed).fit(X, y_c).predict(X)
                order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
                dropped = vuln & clean_top & ~top
                rows.append(dict(city=city, model=model, arm=arm, rate_pct=round(100 * rate, 1), draw=draw, n_poisoned=int(len(idx)),
                                 vulnerable_dose=round(float(vuln[idx].sum() / max(n, 1)), 4),
                                 dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                                 jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                                 spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                                 bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                                 budget_shift_per_10k=round(10000.0 * (clean_budget - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                                 vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)))
    return rows

def main():
    t0 = time.time(); tasks = [(c, m, 7) for c in ["nanjing", "beijing", "shanghai"] for m in ["rf", "gbm", "ridge"]]
    rows = []
    with Pool(8) as p:
        for i, res in enumerate(p.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "rate_pct", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": ["nanjing", "beijing", "shanghai"], "models": ["rf", "gbm", "ridge"], "rates": RATES, "arms_new": ["nonvuln", "randsign"],
               "draws": DRAWS, "trees": TREES, "delta": DELTA, "elapsed_s": round(time.time() - t0, 1),
               "directional_source": "experiments/EXP-1/results/draws.csv (identical seed key)"}, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))
if __name__ == "__main__": main()
