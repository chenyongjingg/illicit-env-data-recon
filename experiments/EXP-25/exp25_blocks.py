# -*- coding: utf-8 -*-
"""EXP-25: larger spatial blocks (10, 20 km) and training-test buffers for spatial-block CV.

Response to Limitations (f). Protocol otherwise identical to EXP-6's spatial-block arm:
10% contamination, delta = 2 C, 30 draws, 3 cities x 3 models, 300 trees, seed 7, 5 folds assigned to blocks by a
deterministic hash; contamination index sets keyed like EXP-6 (det_seed(seed, city, draw, arm, model)).
Variants (block size, training-test buffer):
  b5 (5 km, no buffer)            -- identical settings to EXP-6 spatialcv; used as a reproduction check
  b5_buf2.5 (5 km, 2.5 km buffer)
  b10 (10 km, no buffer)
  b10_buf5 (10 km, 5 km buffer)
  b20 (20 km, no buffer)
  b20_buf5 (20 km, 5 km buffer)
Buffer rule: for each test fold, training cells whose centroid lies within buffer_km (Euclidean, UTM km) of any
test-fold cell centroid are excluded from that fold's training set. Clean reference predictions use the same
fold/buffer split on clean labels. Arms: directional, random.
"""
import os, sys, json, time, zlib, argparse
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from scipy.spatial import cKDTree
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES

def det_seed(seed, city, draw, arm, tag=""):
    """Same key format as EXP-6's spatial-block arm: crc32('%d|city|%d|draw|arm|tag')."""
    return int(zlib.crc32(("%d|%s|%d|%s|%s" % (seed, city, draw, arm, tag)).encode()) & 0x7FFFFFFF)

K_FOLDS = 5; TREES = 300; SEED = 7; DRAWS = 30; RATE = 0.10; DELTA = 2.0
VARIANTS = [("b5", 5.0, 0.0), ("b5_buf2.5", 5.0, 2.5), ("b10", 10.0, 0.0), ("b10_buf5", 10.0, 5.0), ("b20", 20.0, 0.0), ("b20_buf5", 20.0, 5.0)]
CITIES = ["nanjing", "beijing", "shanghai"]; MODELS = ["rf", "gbm", "ridge"]; ARMS = ["directional", "random"]

def folds_for(df, block_km):
    bx = np.floor(df["x_utm"].to_numpy() / (block_km * 1000)).astype(int)
    by = np.floor(df["y_utm"].to_numpy() / (block_km * 1000)).astype(int)
    bid = ["%d_%d" % (a, b) for a, b in zip(bx, by)]
    fold = np.array([zlib.crc32(("fold|" + b).encode()) % K_FOLDS for b in bid])
    return fold, bid

def oof_block(df, y, X, fold, xy_km, block_km, buffer_km, kind, trees, seed):
    """Out-of-fold predictions with block folds and an optional training-test buffer. Returns pred, mean_train_n."""
    n = len(y); pred = np.zeros(n); train_ns = []
    for f in np.unique(fold):
        te = fold == f; tr = ~te
        if buffer_km > 0:
            tree = cKDTree(xy_km[tr]); tr_idx = np.flatnonzero(tr)
            nb = tree.query_ball_point(xy_km[te], r=buffer_km)
            excl = set()
            for lst in nb: excl.update(lst)
            keep = np.ones(len(tr_idx), bool)
            if excl: keep[np.fromiter(excl, int)] = False
            tr = np.zeros(n, bool); tr[tr_idx[keep]] = True
        train_ns.append(int(tr.sum()))
        pred[te] = make_model(kind, trees, seed).fit(X[tr], y[tr]).predict(X[te])
    return pred, float(np.mean(train_ns))

def task(args):
    city, variant, block_km, buffer_km, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    xy_km = df[["x_km", "y_km"]].to_numpy(); fold, bid = folds_for(df, block_km); m = int(round(RATE * n))
    n_blocks = len(set(bid)); rows = []
    # clean reference predictions depend only on (city, variant, model): computed once per task
    pc, trn = oof_block(df, y, X, fold, xy_km, block_km, buffer_km, model, TREES, seed)
    order = np.argsort(-pc); clean_top = np.zeros(n, bool); clean_top[order[:top_n]] = True
    clean_budget = float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9))
    rho_clean = float(spearmanr(pc, vs).statistic); cvit = int((clean_top & vuln).sum())
    for draw in range(DRAWS):
        for arm in ARMS:
            rng = np.random.default_rng(det_seed(seed, city, draw, arm, model))
            y_c = y.copy()
            if arm == "directional":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= DELTA
            else:
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx] -= DELTA
            pred, trn2 = oof_block(df, y_c, X, fold, xy_km, block_km, buffer_km, model, TREES, seed)
            order = np.argsort(-pred); top = np.zeros(n, bool); top[order[:top_n]] = True
            dropped = vuln & clean_top & ~top
            rows.append(dict(city=city, variant=variant, block_km=block_km, buffer_km=buffer_km, model=model, arm=arm, draw=draw,
                             n=n, n_blocks=n_blocks, n_train_mean=round(trn, 1), n_poisoned=int(len(idx)),
                             clean_vuln_in_top=cvit, rho_clean=round(rho_clean, 4),
                             dropout_pct=round(100.0 * dropped.sum() / max((vuln & clean_top).sum(), 1), 3),
                             jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                             spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                             bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                             budget_shift_per_10k=round(10000.0 * (clean_budget - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                             vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)))
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=8); ap.add_argument("--only", default="")
    a = ap.parse_args(); t0 = time.time()
    vs = [v for v in VARIANTS if (not a.only or v[0] in a.only.split(","))]
    tasks = [(c, v, b, bf, m, SEED) for c in CITIES for (v, b, bf) in vs for m in MODELS]
    res_dir = os.path.join(HERE, "results"); os.makedirs(res_dir, exist_ok=True)
    rows = []
    with Pool(a.jobs) as p:
        for i, r in enumerate(p.imap_unordered(task, tasks), 1):
            rows.extend(r); print("task %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["variant", "city", "model", "arm", "draw"]).reset_index(drop=True)
    out.to_csv(os.path.join(res_dir, "draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": CITIES, "models": MODELS, "arms": ARMS, "variants": [{"name": v, "block_km": b, "buffer_km": bf} for v, b, bf in vs],
               "rate_pct": 100 * RATE, "delta": DELTA, "draws": DRAWS, "trees": TREES, "folds": K_FOLDS, "seed": SEED,
               "elapsed_s": round(time.time() - t0, 1), "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
               "protocol": "spatial-block folds as in EXP-6 (hash of block id mod 5); buffer excludes training cells within buffer_km of any test-fold cell; contamination index sets keyed like EXP-6 (det_seed(..., model))"},
              open(os.path.join(res_dir, "run_metadata.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
