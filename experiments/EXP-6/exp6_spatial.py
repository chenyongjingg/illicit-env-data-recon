# -*- coding: utf-8 -*-
"""EXP-6: spatial robustness.
(A) Moran's I of LST and of clean model residuals (kNN k=6 weights, 999 permutations).
(B) Contamination experiment at 10% under random 5-fold CV vs spatial-block 5-fold CV (5 km blocks),
    with UTM coordinates vs without, and a spatial-error model (ridge + kNN smoothing of residuals).
Deterministic seeds; multiprocessing over (city, variant)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

FEAT_FULL = ["ndvi", "built_frac", "log_pop", "x_km", "y_km"]
FEAT_NC = ["ndvi", "built_frac", "log_pop"]
K_BLOCKS = 5; BLOCK_KM = 5.0

def det_seed(seed, city, draw, arm, tag=""):
    return int(zlib.crc32(("%d|%s|%d|%s|%s" % (seed, city, draw, arm, tag)).encode()) & 0x7FFFFFFF)

def knn_weights(xy, k=6):
    from scipy.spatial import cKDTree
    d, idx = cKDTree(xy).query(xy, k=k + 1)
    idx = idx[:, 1:]; n = len(xy)
    W = np.zeros((n, n))
    for i in range(n): W[i, idx[i]] = 1.0 / k
    return W

def morans_i(z, W, n_perm=999, seed=0):
    z = z - z.mean(); n = len(z); S0 = W.sum()
    I = (n / S0) * float(z @ (W @ z)) / float(z @ z)
    rng = np.random.default_rng(seed); cnt = 0; ge = 0
    for _ in range(n_perm):
        zp = rng.permutation(z); Ip = (n / S0) * float(zp @ (W @ zp)) / float(zp @ zp)
        if Ip >= I: ge += 1
    p = (ge + 1) / (n_perm + 1)
    return float(I), float(p)

def spatial_folds(df):
    bx = np.floor(df["x_utm"].to_numpy() / (BLOCK_KM * 1000)).astype(int)
    by = np.floor(df["y_utm"].to_numpy() / (BLOCK_KM * 1000)).astype(int)
    bid = ["%d_%d" % (a, b) for a, b in zip(bx, by)]
    fold = np.array([zlib.crc32(("fold|" + b).encode()) % K_BLOCKS for b in bid])
    return fold, bid

def random_folds(n, seed=2024):
    rng = np.random.default_rng(seed); f = np.arange(n) % K_BLOCKS; rng.shuffle(f); return f

def spatial_error_predict(Xtr, ytr, Xte, xytr, xyte, k=8):
    from scipy.spatial import cKDTree
    m = make_pipeline(StandardScaler(), Ridge(alpha=1.0)).fit(Xtr, ytr)
    r = ytr - m.predict(Xtr)
    d, idx = cKDTree(xytr).query(xyte, k=min(k, len(xytr)))
    if idx.ndim == 1: idx = idx[:, None]
    return m.predict(Xte) + r[idx].mean(axis=1)

def oof_predict(df, y, fold, kind, trees=300, seed=7):
    """Out-of-fold predictions. kind in {rf,gbm,ridge,rf_nc,gbm_nc,ridge_nc,spatial}."""
    nc = kind.endswith("_nc"); base = kind.replace("_nc", "")
    feats = FEAT_NC if nc else FEAT_FULL
    X = df[feats].to_numpy(); xy = df[["x_km", "y_km"]].to_numpy()
    pred = np.zeros(len(df))
    for f in np.unique(fold):
        tr = fold != f; te = ~tr
        if base == "spatial":
            pred[te] = spatial_error_predict(X[tr], y[tr], X[te], xy[tr], xy[te])
        else:
            m = make_model(base, trees, seed).fit(X[tr], y[tr]); pred[te] = m.predict(X[te])
    return pred

MODELS = ["rf", "gbm", "ridge", "rf_nc", "gbm_nc", "ridge_nc", "spatial"]

def run_task(task):
    city, variant, rate, draws, arms, trees, seed = task
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n))
    T = float(np.percentile(y, 75))
    fold_sp, _ = spatial_folds(df); fold_rd = random_folds(n)
    rows = []
    if variant.startswith("randomcv_"):
        kind = variant.split("_", 1)[1]; fold = fold_rd; scheme = "randomcv"
    else:
        kind = variant; fold = fold_sp; scheme = "spatialcv"
    # clean reference (per fold scheme and model kind)
    pk = "rf_nc" if kind == "spatial" else kind  # spatial uses full features for clean ref internally handled below
    pred_clean = oof_predict(df, y, fold, kind, trees, seed)
    order = np.argsort(-pred_clean); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    rho_clean = float(spearmanr(pred_clean, vs).statistic)
    clean_budget_vuln = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
    resid = y - pred_clean
    m = int(round(rate * n))
    for draw in range(draws):
        for arm in arms:
            rng = np.random.default_rng(det_seed(seed, city, draw, arm, variant))
            y_c = y.copy()
            if arm == "directional":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= 2.0
            elif arm == "random":
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx] -= 2.0
            elif arm == "threshold":
                pool = np.flatnonzero(vuln & (y > T))
                if len(pool) == 0: pool = np.flatnonzero(vuln)
                idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] = np.minimum(y_c[idx], T)
            pred = oof_predict(df, y_c, fold, kind, trees, seed)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            dropped = vuln & clean_top & ~top
            rows.append(dict(city=city, scheme=scheme, model=kind, arm=arm, rate_pct=round(100 * rate, 1), draw=draw,
                             dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                             jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                             spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                             bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                             budget_shift_per_10k=round(10000.0 * (clean_budget_vuln - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2),
                             rho_clean=round(rho_clean, 4)))
    return rows

def moran_summary(city):
    df = load_city(city); y = df["lst_c"].to_numpy(); xy = df[["x_km", "y_km"]].to_numpy()
    W = knn_weights(xy, 6)
    fold_sp, bid = spatial_folds(df); fold_rd = random_folds(len(df))
    out = {"city": city, "n": len(df), "n_blocks_5km": len(set(bid)), "fold_sizes_spatial": [int((fold_sp == f).sum()) for f in range(K_BLOCKS)]}
    I, p = morans_i(y, W, 999, 1); out["moran_I_LST"] = round(I, 3); out["p_LST"] = p
    for scheme, fold in (("randomcv", fold_rd), ("spatialcv", fold_sp)):
        pred = oof_predict(df, y, fold, "rf", 300, 7)
        I, p = morans_i(y - pred, W, 999, 2); out["moran_I_resid_rf_%s" % scheme] = round(I, 3); out["p_resid_%s" % scheme] = p
    return out

def main():
    t0 = time.time(); cities = ["nanjing", "beijing", "shanghai"]; arms = ("directional", "random", "threshold")
    variants = ["rf", "gbm", "ridge", "rf_nc", "gbm_nc", "ridge_nc", "spatial", "randomcv_rf", "randomcv_gbm", "randomcv_ridge"]
    mi = [moran_summary(c) for c in cities]
    json.dump(mi, open(os.path.join(HERE, "results", "moran.json"), "w"), indent=1)
    for r in mi: print(r, flush=True)
    tasks = [(c, v, 0.10, 30, arms, 300, 7) for c in cities for v in variants]
    rows = []
    with Pool(8) as pool:
        for i, res in enumerate(pool.imap_unordered(run_task, tasks), 1):
            rows.extend(res); print("task %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["scheme", "model", "city", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": cities, "variants": variants, "arms": list(arms), "rate_pct": 10.0, "draws": 30, "folds": K_BLOCKS,
               "block_km": BLOCK_KM, "delta": 2.0, "seed": 7, "elapsed_s": round(time.time() - t0, 1)},
              open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote draws", len(out), "elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
