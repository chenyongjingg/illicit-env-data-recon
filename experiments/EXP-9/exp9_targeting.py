# -*- coding: utf-8 -*-
"""EXP-9: realistic contamination mechanisms.
(a) Imperfect targeting: poisoners use observable proxies; with probability rho targets are true vulnerable
    cells, otherwise proxy-selected non-vulnerable cells (proxy = z(pop) - z(built_frac)); rho in {0, 0.25, 0.5, 0.75, 1}.
(b) Feature contamination: covariates NDVI (raised to the city 75th percentile) and built fraction (lowered to
    the 25th percentile) of targeted vulnerable cells are altered while labels stay clean ('compliance-pass').
Rate 10%, delta 2 C, 3 cities x 3 models x 30 draws. Deterministic seeds; Pool over (city, model)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES

RATE = 0.10; DELTA = 2.0; DRAWS = 30; RHOS = [0.0, 0.25, 0.5, 0.75, 1.0]

def det_seed(seed, city, draw, arm_tag):
    return int(zlib.crc32(("%d|%s|%d|%s|exp9" % (seed, city, draw, arm_tag)).encode()) & 0x7FFFFFFF)

def run_task(args):
    city, model, draws, trees, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    proxy = zscore(pop) - zscore(df["built_frac"].fillna(0).to_numpy())
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n))
    X = df[FEATURES].to_numpy(); m = int(round(RATE * n))
    pred_clean = make_model(model, trees, seed).fit(X, y).predict(X)
    order = np.argsort(-pred_clean); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    clean_budget_vuln = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
    ndvi_q75 = float(df["ndvi"].quantile(0.75)); bf_q25 = float(df["built_frac"].fillna(0).quantile(0.25))
    rows = []
    def metrics(pred):
        order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
        dropped = vuln & clean_top & ~top
        return dict(dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                    jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                    spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                    bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                    budget_shift_per_10k=round(10000.0 * (clean_budget_vuln - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                    vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2))
    for draw in range(draws):
        for rho in RHOS:
            rng = np.random.default_rng(det_seed(seed, city, draw, "rho%.2f" % rho))
            n_perfect = int(round(rho * m)); n_proxy = m - n_perfect
            idx_perfect = rng.choice(np.flatnonzero(vuln), size=min(n_perfect, int(vuln.sum())), replace=False)
            nonvuln = np.flatnonzero(~vuln)
            proxy_order = nonvuln[np.argsort(-proxy[nonvuln])]
            idx_proxy = proxy_order[:min(n_proxy, len(proxy_order))]
            idx = np.unique(np.concatenate([idx_perfect, idx_proxy]))
            y_c = y.copy(); y_c[idx] -= DELTA
            pred = make_model(model, trees, seed).fit(X, y_c).predict(X)
            precision = float(vuln[idx].mean()) if len(idx) else 0.0
            recall = float(vuln[idx].sum() / max(vuln.sum(), 1)) if len(idx) else 0.0
            rows.append(dict(city=city, model=model, arm="target_rho%.2f" % rho, rho=rho, draw=draw, n_poisoned=len(idx),
                             target_precision=round(precision, 3), target_recall=round(recall, 3), **metrics(pred)))
        for arm_tag, mode in (("feature_pass", "feature"), ("label_directional", "label"), ("label_random", "random")):
            rng = np.random.default_rng(det_seed(seed, city, draw, arm_tag))
            if mode == "label":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c = y.copy(); y_c[idx] -= DELTA; X_c = X
            elif mode == "random":
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c = y.copy(); y_c[idx] -= DELTA; X_c = X
            else:
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c = y.copy(); X_c = X.copy()
                X_c[idx, 0] = np.maximum(X_c[idx, 0], ndvi_q75)   # NDVI raised (greener)
                X_c[idx, 1] = np.minimum(X_c[idx, 1], bf_q25)     # built fraction lowered
            pred = make_model(model, trees, seed).fit(X_c, y_c).predict(X_c)
            rows.append(dict(city=city, model=model, arm=arm_tag, rho=np.nan, draw=draw, n_poisoned=len(idx),
                             target_precision=round(float(vuln[idx].mean()), 3), target_recall=round(float(vuln[idx].sum() / max(vuln.sum(), 1)), 3), **metrics(pred)))
    return rows

def main():
    t0 = time.time(); cities = ["nanjing", "beijing", "shanghai"]; models = ["rf", "gbm", "ridge"]
    tasks = [(c, m, DRAWS, 300, 7) for c in cities for m in models]; rows = []
    with Pool(9) as pool:
        for i, res in enumerate(pool.imap_unordered(run_task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    d = pd.DataFrame(rows); d.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    g = d.groupby(["arm"]).agg(dropout=("dropout_pct", "mean"), dropout_lo=("dropout_pct", lambda s: s.quantile(.025)), dropout_hi=("dropout_pct", lambda s: s.quantile(.975)),
                              prec=("target_precision", "mean"), rec=("target_recall", "mean"), budget=("budget_shift_per_10k", "mean"),
                              popdrop=("vuln_pop_dropped_per_100k", "mean")).reset_index()
    g.to_csv(os.path.join(HERE, "results", "summary.csv"), index=False)
    json.dump({"cities": cities, "models": models, "rate": RATE, "delta": DELTA, "draws": DRAWS, "rhos": RHOS,
               "elapsed_s": round(time.time() - t0, 1)}, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print(g.round(2).to_string(index=False))

if __name__ == "__main__":
    main()
