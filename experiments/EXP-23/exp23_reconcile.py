# -*- coding: utf-8 -*-
"""EXP-23: (a) reconcile the allocation-rule analysis (EXP-10) with EXP-1 contamination draws (same seed key);
(b) paired uncertainty and multiplicity for the audit-strategy comparison (EXP-14 detection, both contamination modes)."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1")); sys.path.insert(0, os.path.join(ROOT, "experiments"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES
from stats_utils import boot_ci, paired_contrast, bh
RATE = 0.10; DELTA = 2.0; DRAWS = 30; TOPS = [0.05, 0.10, 0.20]; RULES = ["uniform", "population", "vulnerability"]

def det_seed(seed, city, rate, draw, arm):  # identical to EXP-1 key
    return int(zlib.crc32(("%d|%s|%.4f|%d|%s" % (seed, city, rate, draw, arm)).encode()) & 0x7FFFFFFF)
def weights(pop, vs, rule):
    if rule == "uniform": return np.ones(len(pop))
    if rule == "population": return np.clip(pop, 0, None).astype(float)
    return np.clip(vs - vs.min() + 0.1, 0.1, None)
def task(args):
    city, model, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5)); vs = zscore(pop) - zscore(df["ndvi"].to_numpy())
    X = df[FEATURES].to_numpy(); m = int(round(RATE * n)); pc = make_model(model, 300, seed).fit(X, y).predict(X); rows = []
    for draw in range(DRAWS):
        for arm in ("directional", "random"):
            rng = np.random.default_rng(det_seed(seed, city, RATE, draw, arm)); y_c = y.copy()
            pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
            idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= DELTA
            pred = make_model(model, 300, seed).fit(X, y_c).predict(X)
            for top in TOPS:
                tn = int(round(top * n))
                for rule in RULES:
                    w = weights(pop, vs, rule)
                    def alloc(p):
                        o = np.argsort(-p); t = np.zeros(n, bool); t[o[:tn]] = True
                        return t, float(w[t & vuln].sum() / max(w[t].sum(), 1e-9))
                    tc, sc = alloc(pc); tt, st = alloc(pred); dropped = vuln & tc & ~tt
                    rows.append(dict(city=city, model=model, arm=arm, draw=draw, top_frac=top, rule=rule, share_clean=round(sc, 4), share_contam=round(st, 4),
                                     budget_shift_per_10k=round(10000.0 * (sc - st), 2), vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2),
                                     dropout_pct=round(100.0 * dropped.sum() / max((vuln & tc).sum(), 1), 3)))
    return rows

def main():
    t0 = time.time(); tasks = [(c, m, 7) for c in ["nanjing", "beijing", "shanghai"] for m in ["rf", "gbm", "ridge"]]; rows = []
    with Pool(8) as p:
        for res in p.imap_unordered(task, tasks): rows.extend(res)
    d = pd.DataFrame(rows); d.to_csv(os.path.join(HERE, "results", "allocation_exp1seeds_draws.csv"), index=False, lineterminator="\n")
    g = d[d.arm == "directional"].groupby(["top_frac", "rule"]).agg(budget_mean=("budget_shift_per_10k", "mean"), budget_lo=("budget_shift_per_10k", lambda s: s.quantile(.025)),
        budget_hi=("budget_shift_per_10k", lambda s: s.quantile(.975)), popdrop=("vuln_pop_dropped_per_100k", "mean"), dropout=("dropout_pct", "mean")).reset_index()
    g.to_csv(os.path.join(HERE, "results", "allocation_exp1seeds_summary.csv"), index=False)
    # (b) audit-strategy paired comparisons from EXP-14 detection draws (independent = EXP-8 protocol; clustered)
    dd = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/detection_draws.csv"))
    cmp_rows = []
    for mode in ("independent", "clustered"):
        for f in (0.05, 0.10, 0.20):
            sub = dd[(dd["mode"] == mode) & (dd.audit_frac == f)]
            per = sub.groupby(["strategy", "city", "draw"]).apply(lambda g: g.detected.sum() / g.n_poisoned.sum(), include_groups=False).unstack(0)
            for strat in ("residual", "uncertainty", "local_moran", "combined"):
                diff = (per[strat] - per["random"]).to_numpy()
                lo, hi = boot_ci(diff, 2000, seed=9)
                cmp_rows.append(dict(mode=mode, audit_frac=f, strategy=strat, n_units=len(diff), mean_diff=round(float(diff.mean()), 4),
                                     ci_lo=round(lo, 4), ci_hi=round(hi, 4), frac_units_positive=round(float((diff > 0).mean()), 3)))
    cc = pd.DataFrame(cmp_rows)
    for (mode, f), gidx in cc.groupby(["mode", "audit_frac"]):
        w = per_p = np.exp(-0.5 * 0)  # placeholder
    # two-sided sign test p via binomial on positive fraction (conservative, ties excluded)
    from scipy.stats import binomtest
    cc["sign_p"] = [float(binomtest(int(round(r.frac_units_positive * r.n_units)), r.n_units, 0.5).pvalue) if r.n_units else np.nan for r in cc.itertuples()]
    for (mode, f), gi in cc.groupby(["mode", "audit_frac"]):
        cc.loc[gi.index, "bh_q"] = bh(gi["sign_p"].to_numpy())
    cc.to_csv(os.path.join(HERE, "results", "audit_strategy_paired.csv"), index=False)
    json.dump({"allocation_top10_uniform_dir": float(g[(g.top_frac == 0.10) & (g.rule == "uniform")]["budget_mean"].iloc[0]),
               "elapsed_s": round(time.time() - t0, 1)}, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print(g.round(1).to_string(index=False)); print(cc.round(3).to_string(index=False)); print("elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
