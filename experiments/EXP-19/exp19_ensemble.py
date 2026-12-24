# -*- coding: utf-8 -*-
"""EXP-19: majority-vote ensemble clean-ranking sensitivity (in-sample, EXP-1 protocol).

Question: is the directional-minus-random dropout an artefact of ranking cells with a single model class?
Design: for each city (Nanjing, Beijing, Shanghai) and each of 30 draws at 10% contamination, delta = 2 C, fit the
three model classes (random forest, gradient boosting, ridge; 300 trees; seed 7; features as EXP-1) on clean labels
and on contaminated labels of the directional and random arms. Contamination index sets are drawn with the EXP-1
seed key (det_seed(7, city, 0.10, draw, arm)), so the poisoned cells are identical to EXP-1.
Ensemble reference list = cells in the top decile (top 10% by predicted LST) of at least two of the three models
("majority vote"); the same rule is applied to clean and contaminated fits.
Outcome: share of vulnerable cells in the clean majority-vote list that leave the majority-vote list after
contamination (dropout_pct); Jaccard overlap of clean and contaminated majority-vote lists.
"""
import os, sys, json, time
import numpy as np, pandas as pd
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES, det_seed

CITIES = ["nanjing", "beijing", "shanghai"]; MODELS = ["rf", "gbm", "ridge"]
RATE = 0.10; DELTA = 2.0; DRAWS = 30; TREES = 300; SEED = 7; TOP_FRAC = 0.10

def majority_top(preds, n, top_n):
    votes = np.zeros(n, dtype=int)
    for p in preds:
        o = np.argsort(-p); m = np.zeros(n, bool); m[o[:top_n]] = True; votes += m
    return votes >= 2

def task(city):
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= float(df["ndvi"].quantile(0.5)))
    X = df[FEATURES].to_numpy(); top_n = int(round(TOP_FRAC * n)); m = int(round(RATE * n))
    pc = [make_model(k, TREES, SEED).fit(X, y).predict(X) for k in MODELS]
    clean = majority_top(pc, n, top_n); v_clean = vuln & clean
    rows = []
    for draw in range(DRAWS):
        for arm in ("directional", "random"):
            rng = np.random.default_rng(det_seed(SEED, city, RATE, draw, arm)); y_c = y.copy()
            if arm == "directional":
                idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False)
            else:
                idx = rng.choice(np.arange(n), size=min(m, n), replace=False)
            y_c[idx] -= DELTA
            pa = [make_model(k, TREES, SEED).fit(X, y_c).predict(X) for k in MODELS]
            maj = majority_top(pa, n, top_n)
            dropped = v_clean & ~maj
            rows.append(dict(city=city, arm=arm, rate_pct=round(100 * RATE, 1), draw=draw, n=n, n_vuln=int(vuln.sum()),
                             n_majority_clean=int(clean.sum()), n_majority_contam=int(maj.sum()),
                             n_vuln_in_majority_clean=int(v_clean.sum()),
                             dropout_pct=round(100.0 * dropped.sum() / max(v_clean.sum(), 1), 3),
                             jaccard=round(float(np.logical_and(maj, clean).sum() / max(np.logical_or(maj, clean).sum(), 1)), 4)))
    return rows

def boot_ci(v, n_boot=2000, seed=5):
    v = np.asarray(v, float); rng = np.random.default_rng(seed)
    bs = v[rng.integers(0, len(v), size=(n_boot, len(v)))].mean(axis=1)
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))

def main():
    t0 = time.time(); RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
    with Pool(3) as p: parts = p.map(task, CITIES)
    d = pd.DataFrame([r for part in parts for r in part]); d.to_csv(os.path.join(RES, "draws.csv"), index=False)
    rows = []
    for city, g in d.groupby("city"):
        for arm, ga in g.groupby("arm"):
            m_, lo, hi = boot_ci(ga["dropout_pct"].to_numpy())
            rows.append(dict(city=city, arm=arm, n_draws=len(ga), dropout_mean=round(m_, 2), ci_lo=round(lo, 2), ci_hi=round(hi, 2),
                             jaccard_mean=round(float(ga["jaccard"].mean()), 4)))
    summ = pd.DataFrame(rows)
    pv = d.pivot_table(index=["city", "draw"], columns="arm", values="dropout_pct")
    dif = (pv["directional"] - pv["random"])
    dm, dlo, dhi = boot_ci(dif.to_numpy())
    gm, glo, ghi = boot_ci(d[d.arm == "directional"]["dropout_pct"].to_numpy()); rm, rlo, rhi = boot_ci(d[d.arm == "random"]["dropout_pct"].to_numpy())
    summ.to_csv(os.path.join(RES, "summary.csv"), index=False)
    head = dict(design="majority-vote (>=2 of 3 model classes) top-decile list; in-sample EXP-1 protocol; rate 10%, delta 2 C, 30 draws, 300 trees, seed 7",
                directional_dropout_mean=round(gm, 2), directional_ci=[round(glo, 2), round(ghi, 2)],
                random_dropout_mean=round(rm, 2), random_ci=[round(rlo, 2), round(rhi, 2)],
                contrast_mean_pp=round(dm, 2), contrast_ci=[round(dlo, 2), round(dhi, 2)],
                n_units=int(len(dif)), n_units_positive=int((dif > 0).sum()),
                by_city={c: {a: float(summ[(summ.city == c) & (summ.arm == a)]["dropout_mean"].iloc[0]) for a in ("directional", "random")} for c in CITIES},
                mean_majority_clean_size=float(d[d.arm == "directional"]["n_majority_clean"].mean()),
                mean_vuln_in_majority_clean=float(d[d.arm == "directional"]["n_vuln_in_majority_clean"].mean()),
                elapsed_s=round(time.time() - t0, 1), created_at=time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    json.dump(head, open(os.path.join(RES, "headline.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump({"cities": CITIES, "models": MODELS, "rate": RATE, "delta": DELTA, "draws": DRAWS, "trees": TREES, "seed": SEED,
               "seed_key": "identical to EXP-1 det_seed(7, city, 0.10, draw, arm)", "elapsed_s": head["elapsed_s"],
               "created_at": head["created_at"]}, open(os.path.join(RES, "run_metadata.json"), "w", encoding="utf-8"), indent=1)
    print(summ.to_string(index=False)); print(json.dumps(head, ensure_ascii=False)[:500])

if __name__ == "__main__":
    main()
