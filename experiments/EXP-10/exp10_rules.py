# -*- coding: utf-8 -*-
"""EXP-10: allocation-rule sensitivity. Top fractions {5,10,20}% x budget rules {uniform, population, vulnerability}
x arms {directional, random} x 3 cities x 3 models x 30 draws (rate 10%, delta 2 C). Deterministic seeds; Pool."""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES

RATE = 0.10; DELTA = 2.0; DRAWS = 30; TOPS = [0.05, 0.10, 0.20]; RULES = ["uniform", "population", "vulnerability"]

def det_seed(seed, city, draw, arm):
    return int(zlib.crc32(("%d|%s|%d|%s|exp10" % (seed, city, draw, arm)).encode()) & 0x7FFFFFFF)

def weights(pop, vuln_score, rule):
    if rule == "uniform": return np.ones(len(pop))
    if rule == "population": return np.clip(pop, 0, None).astype(float)
    return np.clip(vuln_score - vuln_score.min() + 0.1, 0.1, None)

def run_task(args):
    city, model, draws, trees, seed = args
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); X = df[FEATURES].to_numpy(); m = int(round(RATE * n))
    pred_clean = make_model(model, trees, seed).fit(X, y).predict(X)
    rows = []
    for draw in range(draws):
        for arm in ("directional", "random"):
            rng = np.random.default_rng(det_seed(seed, city, draw, arm))
            y_c = y.copy(); pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
            idx = rng.choice(pool, size=min(m, len(pool)), replace=False); y_c[idx] -= DELTA
            pred = make_model(model, trees, seed).fit(X, y_c).predict(X)
            for top_frac in TOPS:
                top_n = int(round(top_frac * n))
                for rule in RULES:
                    w = weights(pop, vs, rule)
                    def alloc(p):
                        order = np.argsort(-p); top = np.zeros(n, bool); top[order[:top_n]] = True
                        return top, float(w[top & vuln].sum() / max(w[top].sum(), 1e-9)), int((vuln & top).sum())
                    tc, sc, vc = alloc(pred_clean); tt, st, vt = alloc(pred)
                    dropped = vuln & tc & ~tt
                    rows.append(dict(city=city, model=model, arm=arm, draw=draw, top_frac=top_frac, rule=rule,
                                     share_vuln_clean=round(sc, 4), share_vuln_contam=round(st, 4),
                                     budget_shift_per_10k=round(10000.0 * (sc - st), 2),
                                     vuln_cells_clean=vc, vuln_cells_contam=vt,
                                     vuln_cells_dropped=int(dropped.sum()),
                                     dropout_pct=round(100.0 * dropped.sum() / max((vuln & tc).sum(), 1), 3),
                                     vuln_pop_dropped_per_100k=round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)))
    return rows

def main():
    t0 = time.time(); cities = ["nanjing", "beijing", "shanghai"]; models = ["rf", "gbm", "ridge"]
    tasks = [(c, m, DRAWS, 300, 7) for c in cities for m in models]; rows = []
    with Pool(6) as pool:
        for i, res in enumerate(pool.imap_unordered(run_task, tasks), 1):
            rows.extend(res); print("done %d/%d elapsed %.0fs" % (i, len(tasks), time.time() - t0), flush=True)
    d = pd.DataFrame(rows); d.to_csv(os.path.join(HERE, "results", "draws.csv"), index=False, lineterminator="\n")
    g = d.groupby(["arm", "top_frac", "rule"]).agg(budget_shift=("budget_shift_per_10k", "mean"),
        budget_lo=("budget_shift_per_10k", lambda s: s.quantile(.025)), budget_hi=("budget_shift_per_10k", lambda s: s.quantile(.975)),
        dropout=("dropout_pct", "mean"), popdrop=("vuln_pop_dropped_per_100k", "mean")).reset_index()
    g.to_csv(os.path.join(HERE, "results", "summary.csv"), index=False)
    json.dump({"cities": cities, "models": models, "tops": TOPS, "rules": RULES, "rate": RATE, "delta": DELTA, "draws": DRAWS,
               "elapsed_s": round(time.time() - t0, 1)}, open(os.path.join(HERE, "results", "run_metadata.json"), "w"), indent=1)
    print(g[g.arm == "directional"].round(1).to_string(index=False))

if __name__ == "__main__":
    main()
