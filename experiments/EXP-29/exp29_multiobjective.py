# -*- coding: utf-8 -*-
"""EXP-29 (Nature Cities): multi-objective priority (heat x population vulnerability x green supply) and
EXP-36 equity indices, under the EXP-21 out-of-fold contamination protocol (rate 10%, delta 2.0 C, 30 draws).

For each city x model x draw the 5-fold OOF predictions are computed clean and under three arms (directional,
random, threshold; det_seed identical to EXP-1/EXP-21). On the same predictions three decision rules are evaluated:
  - single-objective (top decile of predicted LST; parity check with EXP-21),
  - multi-objective composite top decile for three weight schemes (heat_led 0.5/0.3/0.2; equal 1/3 each;
    equity_green 0.2/0.4/0.4), where component percentiles are H = rank01(pred), P = rank01(pop), G = 1 - rank01(ndvi)
    (green deficit). Priority list = top 10% by the composite.
Outcomes: dropout of vulnerable cells (pop >= p70 & ndvi <= median) from the clean top decile, Jaccard with the
clean top decile, change in the vulnerable population share of the top decile.
Equity indices (population-weighted, on predicted heat = OOF predicted LST): Gini, Theil T with between/within
decomposition by vulnerable status, Atkinson (eps = 0.5 and 1).

Outputs: results/mo_draws.csv, results/equity_draws.csv, results/run_metadata.json
"""
import os, sys, json, time, zlib, argparse
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
from sklearn.model_selection import KFold
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import make_model, zscore, FEATURES, det_seed
ARCH_CITIES = os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "cities")
NEW_CITIES = os.path.join(ROOT, "experiments", "EXP-28", "results", "cities")
NEW = ["phoenix", "delhi", "singapore", "athens", "berlin"]; ARCHIVED_EXTRA = ["hangzhou", "hefei", "wuhan", "xian", "zhengzhou"]; ORIGINAL = ["nanjing", "beijing", "shanghai"]
TREES = 200; DRAWS = 30; ARMS = ["directional", "random", "threshold"]; DELTA = 2.0
SCHEMES = {"heat_led": (0.5, 0.3, 0.2), "equal": (1/3, 1/3, 1/3), "equity_green": (0.2, 0.4, 0.4)}

def rank01(x):
    return np.argsort(np.argsort(x)) / max(len(x) - 1, 1)

def load_city(city, cells_dir=None):
    if cells_dir:
        p = os.path.join(cells_dir, city, "cells.csv")
    else:
        p = os.path.join(ARCH_CITIES, city, "cells.csv")
        if not os.path.exists(p): p = os.path.join(NEW_CITIES, city, "cells.csv")
    df = pd.read_csv(p)
    df["built_frac"] = df["built_frac"].fillna(0.0)
    df["log_pop"] = np.log1p(df["pop"].clip(lower=0)); df["x_km"] = df["x_utm"] / 1000.0; df["y_km"] = df["y_utm"] / 1000.0
    return df

def oof(y, X, fold, kind, seed):
    pred = np.zeros(len(y))
    for f in np.unique(fold):
        tr = fold != f; te = ~tr
        pred[te] = make_model(kind, TREES, seed).fit(X[tr], y[tr]).predict(X[te])
    return pred

def wgini(x, w):
    """Population-weighted Gini (Brown 1994 cumulative-share formula)."""
    o = np.argsort(x); x = x[o].astype(float); w = np.asarray(w, float)[o]
    s = w * x; W = w.sum(); S = s.sum()
    if S <= 0 or W <= 0: return float("nan")
    cw = np.concatenate([[0.0], np.cumsum(w) / W]); cs = np.concatenate([[0.0], np.cumsum(s) / S])
    return float(1.0 - np.sum((cw[1:] - cw[:-1]) * (cs[1:] + cs[:-1])))
def theil_t(x, w):
    W = w.sum(); mu = (w * x).sum() / W; r = x / mu
    return float((w / W * r * np.log(r)).sum())
def theil_decomp(x, w, g):
    W = w.sum(); mu = (w * x).sum() / W; T = theil_t(x, w); tb = 0.0; tw = 0.0
    for v in (0, 1):
        m = g == v; Wg = w[m].sum(); mug = (w[m] * x[m]).sum() / Wg
        tb += (Wg / W) * (mug / mu) * np.log(mug / mu); tw += (Wg / W) * (mug / mu) * theil_t(x[m], w[m])
    return float(tb), float(tw)
def atkinson(x, w, eps):
    W = w.sum(); mu = (w * x).sum() / W
    if eps == 1: return float(1 - np.exp((w * np.log(np.maximum(x, 1e-9))).sum() / W) / mu)
    return float(1 - ((w / W * (x / mu) ** (1 - eps)).sum()) ** (1 / (1 - eps)))

def task(args):
    city, model, rate, cells_dir, seed = args
    df = load_city(city, cells_dir); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    T = float(np.percentile(y, 75)); m = int(round(rate * n))
    P = rank01(pop); Gdef = 1.0 - rank01(df["ndvi"].to_numpy()); wpop = np.maximum(pop, 0)
    mo_rows = []; eq_rows = []
    def topmask(score):
        t = np.zeros(n, bool); t[np.argsort(-score)[:top_n]] = True; return t
    def summarize(prefix, clean_top, top, comp_top_clean=None):
        cv = vuln & clean_top; dropped = cv & ~top
        return dict(dropout_pct=round(100.0 * dropped.sum() / max(cv.sum(), 1), 3),
                    jaccard=round(float(np.logical_and(top, clean_top).sum() / max(np.logical_or(top, clean_top).sum(), 1)), 4),
                    vuln_share_top_delta_pp=round(100.0 * (float((pop[top & vuln].sum()) / max(pop[top].sum(), 1e-9)) - float((pop[clean_top & vuln].sum()) / max(pop[clean_top].sum(), 1e-9))), 3),
                    vuln_in_top=int((top & vuln).sum()), n_top=int(top.sum()))
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(5, shuffle=True, random_state=draw).split(X)): fold[te] = i
        pc = oof(y, X, fold, model, seed); clean_top = topmask(pc)
        # clean equity & composite tops
        eq = dict(gini=wgini(pc, wpop), theil=theil_t(pc, wpop), atkinson_05=atkinson(pc, wpop, 0.5), atkinson_1=atkinson(pc, wpop, 1.0))
        tb, tw = theil_decomp(pc, wpop, vuln.astype(int)); eq.update(theil_between=tb, theil_within=tw)
        eq_rows.append(dict(city=city, model=model, arm="clean", draw=draw, **{k: round(v, 5) for k, v in eq.items()}))
        Hc = rank01(pc)
        comp_clean = {}
        for sch, (wH, wP, wG) in SCHEMES.items():
            comp_clean[sch] = topmask(wH * Hc + wP * P + wG * Gdef)
        # single-objective clean gives the EXP-21 parity check
        for arm in ARMS:
            rng = np.random.default_rng(det_seed(seed, city, rate, draw, arm)); y_c = y.copy()
            if arm == "directional":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= DELTA
            elif arm == "random":
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False); y_c[idx] -= DELTA
            else:
                pool = np.flatnonzero(vuln & (y > T))
                if len(pool) == 0: pool = np.flatnonzero(vuln)
                idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] = np.minimum(y_c[idx], T)
            pred = oof(y_c, X, fold, model, seed); top = topmask(pred)
            s = summarize("single", clean_top, top)
            mo_rows.append(dict(city=city, model=model, rule="single_lst", scheme="single", arm=arm, rate_pct=round(100 * rate, 1), draw=draw, n=n, n_vuln=int(vuln.sum()), **s))
            He = rank01(pred)
            for sch, (wH, wP, wG) in SCHEMES.items():
                t = topmask(wH * He + wP * P + wG * Gdef)
                s = summarize(sch, comp_clean[sch], t)
                mo_rows.append(dict(city=city, model=model, rule="multiobjective", scheme=sch, arm=arm, rate_pct=round(100 * rate, 1), draw=draw, n=n, n_vuln=int(vuln.sum()), **s))
            eq = dict(gini=wgini(pred, wpop), theil=theil_t(pred, wpop), atkinson_05=atkinson(pred, wpop, 0.5), atkinson_1=atkinson(pred, wpop, 1.0))
            tb, tw = theil_decomp(pred, wpop, vuln.astype(int)); eq.update(theil_between=tb, theil_within=tw)
            eq_rows.append(dict(city=city, model=model, arm=arm, draw=draw, **{k: round(v, 5) for k, v in eq.items()}))
    return mo_rows, eq_rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cities", nargs="+", default=ORIGINAL + ARCHIVED_EXTRA + NEW)
    ap.add_argument("--models", nargs="+", default=["rf", "gbm", "ridge"])
    ap.add_argument("--rate", type=float, default=0.10)
    ap.add_argument("--cells-dir", default=None)
    ap.add_argument("--jobs", type=int, default=14)
    ap.add_argument("--outdir", default=os.path.join(HERE, "results"))
    a = ap.parse_args(); os.makedirs(a.outdir, exist_ok=True); t0 = time.time()
    tasks = [(c, m, a.rate, a.cells_dir, 7) for c in a.cities for m in a.models]
    mo, eq = [], []
    with Pool(min(a.jobs, len(tasks))) as pool:
        for i, (r1, r2) in enumerate(pool.imap_unordered(task, tasks), 1):
            mo.extend(r1); eq.extend(r2); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    pd.DataFrame(mo).sort_values(["city", "rule", "scheme", "model", "arm", "draw"]).to_csv(os.path.join(a.outdir, "mo_draws.csv"), index=False, lineterminator="\n")
    pd.DataFrame(eq).sort_values(["city", "model", "arm", "draw"]).to_csv(os.path.join(a.outdir, "equity_draws.csv"), index=False, lineterminator="\n")
    json.dump({"cities": a.cities, "models": a.models, "rate": a.rate, "arms": ARMS, "schemes": SCHEMES, "draws": DRAWS, "trees": TREES,
               "delta": DELTA, "seed": 7, "folds": 5, "cells_dir": a.cells_dir, "elapsed_s": round(time.time() - t0, 1),
               "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "definition": "composite = wH*rank01(pred_LST) + wP*rank01(pop) + wG*(1-rank01(ndvi)); top 10% by composite; vulnerable = pop>=p70 & ndvi<=median (unchanged)"},
              open(os.path.join(a.outdir, "run_metadata.json"), "w"), indent=1)
    print("wrote", len(mo), "mo rows,", len(eq), "equity rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
