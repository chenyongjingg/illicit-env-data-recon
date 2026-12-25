# -*- coding: utf-8 -*-
"""EXP-35 (Nature Cities): contaminated -> detected -> repaired -> recovered. Detection-then-repair under the EXP-21
out-of-fold protocol (directional arm, rate 10%, delta 2.0 C, 30 draws, 5-fold random CV, det_seed identical to EXP-1/21/28).

Detection: residual-risk screen (score = -(y_c - OOF prediction)); audit top f = 10% of cells (k = round(f*n));
re-measurement noise sigma = 0.5 C, flag if reported < re-measured - 1.5 C (EXP-8 values; noise seed draw + 4242).
Repair arms (all refit out-of-fold and scored against clean labels):
  none            contaminated baseline
  drop            drop flagged cells from training
  correct         replace flagged labels by the re-measured value
  downweight      flagged cells weighted 0.1 in training
  trimmed         robust retraining without audit: iteratively drop the 10% most negative training residuals (one trim step)
  huber           Huber/robust loss where defined (ridge: HuberRegressor; gbm: loss='huber'); RF has no huber arm
Metrics: vulnerable-cell dropout from the clean top decile, Jaccard, bias on vulnerable cells, Spearman rho vs
vulnerability score, budget shift per 10k, vulnerable population dropped per 100k; recovery = 1 - dropout_arm/dropout_none.

Outputs: results/repair_draws.csv, results/run_metadata.json
"""
import os, sys, json, time, argparse
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
from sklearn.model_selection import KFold
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import HuberRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1")); sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-29"))
from exp1_poisoning import make_model, zscore, FEATURES, det_seed
from exp29_multiobjective import load_city, ORIGINAL, ARCHIVED_EXTRA, NEW
CITIES = ORIGINAL + ARCHIVED_EXTRA + NEW
TREES = 200; DRAWS = 30; RATE = 0.10; DELTA = 2.0; SIGMA = 0.5; TAU = 1.5; SEED = 7; FA = 0.10; TRIM_Q = 0.10

def fit_predict(kind, Xtr, ytr, Xte, seed, w=None):
    if kind == "huber":
        from sklearn.linear_model import HuberRegressor as H
        m = make_pipeline(StandardScaler(), H(alpha=1e-2, epsilon=1.35, max_iter=500)); m.fit(Xtr, ytr); return m.predict(Xte)
    if kind == "rf":
        m = RandomForestRegressor(n_estimators=TREES, random_state=seed, n_jobs=1, min_samples_leaf=2)
        m.fit(Xtr, ytr, sample_weight=w); return m.predict(Xte)
    if kind == "gbm":
        if w is None:
            m = GradientBoostingRegressor(n_estimators=TREES, max_depth=3, learning_rate=0.05, random_state=seed); m.fit(Xtr, ytr); return m.predict(Xte)
        m = GradientBoostingRegressor(n_estimators=TREES, max_depth=3, learning_rate=0.05, random_state=seed, loss="huber"); m.fit(Xtr, ytr); return m.predict(Xte)
    m = make_model(kind, TREES, seed); m.fit(Xtr, ytr); return m.predict(Xte)

def oof(kind, y, X, fold, seed, w=None, flag=None, mode="plain"):
    pred = np.zeros(len(y))
    for f in np.unique(fold):
        tr = fold != f; te = ~tr
        if mode == "drop" and flag is not None: tr = tr & ~flag
        if mode == "trimmed":
            m = make_model(kind, TREES, seed).fit(X[tr], y[tr])
            rtr = y[tr] - m.predict(X[tr]); thr = np.quantile(rtr, TRIM_Q)   # 10th percentile (most negative 10%)
            keep = rtr > thr
            if keep.sum() < max(20, 0.5 * tr.sum()): keep = np.ones(len(rtr), bool)
            m = make_model(kind, TREES, seed).fit(X[tr][keep], y[tr][keep]); pred[te] = m.predict(X[te]); continue
        if mode == "huber":
            if kind == "gbm":
                from sklearn.ensemble import GradientBoostingRegressor as G
                m = G(n_estimators=TREES, max_depth=3, learning_rate=0.05, random_state=seed, loss="huber").fit(X[tr], y[tr]); pred[te] = m.predict(X[te])
            else:
                pred[te] = fit_predict("huber", X[tr], y[tr], X[te], seed)
            continue
        ww = w[tr] if (w is not None and mode == "downweight") else None
        m = make_model(kind, TREES, seed) if ww is None else RandomForestRegressor(n_estimators=TREES, random_state=seed, n_jobs=1, min_samples_leaf=2, warm_start=False)
        if ww is None: m.fit(X[tr], y[tr])
        else: m.fit(X[tr], y[tr], sample_weight=ww)
        pred[te] = m.predict(X[te])
    return pred

def metrics(pred, y, vuln, pop, clean_top, top_n, vs):
    order = np.argsort(-pred); top = np.zeros(len(y), bool); top[order[:top_n]] = True
    dropped = vuln & clean_top & ~top; cv = vuln & clean_top
    return dict(dropout_pct=round(100.0 * dropped.sum() / max(cv.sum(), 1), 3),
                jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                spearman_rho=round(float(spearmanr(pred, vs).statistic), 4),
                bias_vulnerable_c=round(float(np.mean(pred[vuln] - y[vuln])), 3),
                budget_shift_per_10k=round(10000.0 * (float(pop[clean_top & vuln].sum() / max(pop[clean_top].sum(), 1e-9)) - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2),
                vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2))

def task(args):
    city, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5)); vs = zscore(pop) - zscore(df["ndvi"].to_numpy())
    top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy(); m = int(round(RATE * n)); rows = []
    arms = ["none", "drop", "correct", "downweight", "trimmed"] + (["huber"] if model in ("ridge", "gbm") else [])
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=draw).split(X)): fold[te] = i
        rng = np.random.default_rng(det_seed(seed, city, RATE, draw, "directional"))
        y_c = y.copy(); idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= DELTA
        pred_clean = oof(model, y, X, fold, seed); clean_top = np.zeros(n, bool); clean_top[np.argsort(-pred_clean)[:top_n]] = True
        pred_c = oof(model, y_c, X, fold, seed)
        resid = y_c - pred_c; k = max(1, int(round(FA * n))); audited = np.zeros(n, bool); audited[np.argsort(resid)[:k]] = True
        re = y + np.random.default_rng(draw + 4242).normal(0, SIGMA, n)
        flagged = audited & ((y_c - re) < -TAU)
        for arm in arms:
            if arm == "none": pred = pred_c
            elif arm == "drop": pred = oof(model, y_c, X, fold, seed, flag=flagged, mode="drop")
            elif arm == "correct":
                y_fix = y_c.copy(); y_fix[flagged] = re[flagged]; pred = oof(model, y_fix, X, fold, seed)
            elif arm == "downweight":
                w = np.ones(n); w[flagged] = 0.1; pred = oof(model, y_c, X, fold, seed, w=w, mode="downweight")
            elif arm == "trimmed": pred = oof(model, y_c, X, fold, seed, mode="trimmed")
            elif arm == "huber": pred = oof(model, y_c, X, fold, seed, mode="huber")
            mt = metrics(pred, y, vuln, pop, clean_top, top_n, vs)
            rows.append(dict(city=city, model=model, arm=arm, draw=draw, n=n, n_vuln=int(vuln.sum()), n_poisoned=int(len(idx)),
                             audit_frac=FA, n_audited=int(audited.sum()), n_flagged=int(flagged.sum()), n_true_flagged=int((flagged & (y_c != y)).sum()),
                             n_false_pos=int((flagged & ~(y_c != y)).sum()), **mt))
    return rows

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cities", nargs="+", default=CITIES)
    ap.add_argument("--models", nargs="+", default=["rf"]); ap.add_argument("--extra-models-cities", nargs="+", default=ORIGINAL)
    ap.add_argument("--jobs", type=int, default=14); ap.add_argument("--out", default=os.path.join(HERE, "results", "repair_draws.csv"))
    a = ap.parse_args(); t0 = time.time()
    tasks = [(c, m, SEED) for c in a.cities for m in a.models]
    if a.extra_models_cities and a.extra_models_cities != ["none"]:
        tasks += [(c, m, SEED) for c in a.extra_models_cities for m in ("gbm", "ridge") if not (m in a.models)]
    rows = []
    with Pool(min(a.jobs, len(tasks))) as pool:
        for i, res in enumerate(pool.imap_unordered(task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    out = pd.DataFrame(rows).sort_values(["city", "model", "arm", "draw"]).reset_index(drop=True)
    os.makedirs(os.path.dirname(a.out), exist_ok=True); out.to_csv(a.out, index=False, lineterminator="\n")
    json.dump({"cities": a.cities, "models": sorted(set(m for _, m, _ in tasks)), "arms": ["none", "drop", "correct", "downweight", "trimmed", "huber(gbm,ridge only)"],
               "rate": RATE, "delta": DELTA, "sigma": SIGMA, "tau": TAU, "audit_frac": FA, "trim_q": TRIM_Q, "draws": DRAWS, "trees": TREES, "seed": SEED,
               "elapsed_s": round(time.time() - t0, 1), "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "note": "re-measurement noise sigma and flag threshold tau are the EXP-8 assumptions; audit fraction 10%; recovery = 1 - dropout_arm/dropout_none"},
              open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print("wrote", len(out), "rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
