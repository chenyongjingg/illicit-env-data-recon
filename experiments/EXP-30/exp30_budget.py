# -*- coding: utf-8 -*-
"""EXP-30 (Nature Cities): cross-city audit budget allocation (detection - recovery - equity frontier).

Part A (per-city detection curves): directional contamination at rate 10%, delta 2.0 C (EXP-1/EXP-21 det_seed),
RF 200 trees, 5-fold OOF, residual-risk score (-residual) vs random audit; re-measure noise sigma = 0.5 C,
flag threshold tau = 1.5 C (EXP-8 values, same noise seed draw + 4242 and random-audit seed draw + 77).
For each draw the cumulative detected poisoned cells and their population are stored on a fine audit-fraction grid
(0.25% steps to 100%).

Part B (allocation): total audit capacity K_total = F_total * N_total over the 13 cities, allocated by
  equal_share        K_c = K_total / n_cities
  risk_weighted      K_c ∝ n_c                (records at risk; equal coverage)
  equity_weighted    K_c ∝ V_c                (V_c = population in vulnerable cells)
  combined           K_c ∝ sqrt(n_c * V_c)
Objectives: detected poisoned records, recovered misallocated funds (EXP-21/28 budget_shift_per_10k x TPR,
per 10,000 programme budget, aggregated with programme budget 1,000 RMB x n_c), recovered vulnerable population
(persons in detected poisoned cells, as share of total vulnerable population). Cost per audited record
c in {50, 200, 500} RMB (assumed range, not observed audit fees).

Outputs: results/detection_curves.csv, results/allocation_summary.csv, results/pareto_frontier.csv, results/headline.json
"""
import os, sys, json, time, zlib, argparse
import numpy as np, pandas as pd
from multiprocessing import Pool
from sklearn.model_selection import KFold
from sklearn.ensemble import RandomForestRegressor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1")); sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-29"))
from exp1_poisoning import make_model, zscore, FEATURES, det_seed
from exp29_multiobjective import load_city, ORIGINAL, ARCHIVED_EXTRA, NEW
CITIES = ORIGINAL + ARCHIVED_EXTRA + NEW
TREES = 200; DRAWS = 30; RATE = 0.10; DELTA = 2.0; SIGMA = 0.5; TAU = 1.5; SEED = 7
FGRID = np.round(np.arange(0.0025, 1.0001, 0.0025), 4)   # 400 points

def city_detection(city):
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy(); X = df[FEATURES].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5)); m = int(round(RATE * n))
    rows = []
    for draw in range(DRAWS):
        rng = np.random.default_rng(det_seed(SEED, city, RATE, draw, "directional"))
        y_c = y.copy(); idx = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False); y_c[idx] -= DELTA
        poisoned = np.zeros(n, bool); poisoned[idx] = True
        oof = np.zeros(n); kf = KFold(5, shuffle=True, random_state=draw)
        for tr, te in kf.split(X):
            rf = RandomForestRegressor(n_estimators=TREES, random_state=SEED, min_samples_leaf=2, n_jobs=1).fit(X[tr], y_c[tr]); oof[te] = rf.predict(X[te])
        resid = y_c - oof
        re = y + np.random.default_rng(draw + 4242).normal(0, SIGMA, n)
        flag_possible = (y_c - re) < -TAU
        # undo the noise of the re-measurement: the noise seed is shared across cities (EXP-8 convention), fine
        scores = {"residual": -resid, "random": np.random.default_rng(draw + 77).random(n)}
        for strat, s in scores.items():
            order = np.argsort(-s); cum_det = np.cumsum((poisoned & flag_possible)[order]); cum_pop = np.cumsum(np.where(poisoned & flag_possible, pop, 0.0)[order])
            ks = np.maximum(1, np.rint(FGRID * n).astype(int)); ks = np.minimum(ks, n)
            rows.append(pd.DataFrame(dict(city=city, strategy=strat, draw=draw, f_pct=np.round(100 * FGRID, 2), k=ks,
                                          detected=cum_det[ks - 1], detected_pop=cum_pop[ks - 1], n=n, n_poisoned=int(poisoned.sum()),
                                          vuln_pop_total=float(pop[vuln].sum()))))
    return pd.concat(rows, ignore_index=True)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=14); ap.add_argument("--outdir", default=os.path.join(HERE, "results")); a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True); t0 = time.time()
    with Pool(min(a.jobs, len(CITIES))) as pool:
        parts = []
        for i, r in enumerate(pool.imap_unordered(city_detection, CITIES), 1):
            parts.append(r); print("done %d/%d elapsed %.0fs" % (i, len(CITIES), time.time() - t0), flush=True)
    det = pd.concat(parts, ignore_index=True)
    det.to_csv(os.path.join(a.outdir, "detection_curves.csv"), index=False, lineterminator="\n")

    # ---------- Part B: allocation ----------
    # city risk (misallocation per 10k programme budget at 10% directional, EXP-28 OOF draws: budget_shift_per_10k, mean over models/draws)
    oof = pd.concat([pd.read_csv(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")), pd.read_csv(os.path.join(ROOT, "experiments/EXP-28/results/oof_draws.csv"))], ignore_index=True)
    oof = oof[(oof.arm == "directional") & (oof.rate_pct == 10.0)]
    M = oof.groupby("city")["budget_shift_per_10k"].mean().to_dict()
    n_c = det.groupby("city")["n"].first().to_dict(); V = det.groupby("city")["vuln_pop_total"].first().to_dict()
    N_total = sum(n_c.values()); V_total = sum(V.values())
    cities = sorted(n_c)
    F_TOTAL = [0.01, 0.02, 0.05, 0.10, 0.20, 0.30]; COSTS = [50, 200, 500]
    def weights(rule):
        if rule == "equal_share": return np.array([1.0 / len(cities)] * len(cities))
        if rule == "risk_weighted": return np.array([n_c[c] for c in cities], float) / N_total
        if rule == "equity_weighted": return np.array([V[c] for c in cities], float) / V_total
        if rule == "combined":
            w = np.array([np.sqrt(n_c[c] * V[c]) for c in cities], float); return w / w.sum()
    alloc_rows = []
    for rule in ["equal_share", "risk_weighted", "equity_weighted", "combined"]:
        w = weights(rule)
        for F in F_TOTAL:
            K_total = F * N_total
            Kc = {c: int(min(n_c[c], np.floor(K_total * wi))) for c, wi in zip(cities, w)}
            for strat in ["residual", "random"]:
                for draw in range(DRAWS):
                    tot_det = 0; tot_detpop = 0.0; rec = 0.0; tpr_num = 0.0
                    for c in cities:
                        if Kc[c] <= 0: continue
                        g = det[(det.city == c) & (det.strategy == strat) & (det.draw == draw) & (det.k == Kc[c])]
                        if len(g) == 0:  # exact k may not be on the grid; take the smallest grid k >= Kc
                            gg = det[(det.city == c) & (det.strategy == strat) & (det.draw == draw)]
                            g = gg[gg.k >= Kc[c]].sort_values("k").head(1)
                        g = g.iloc[0]; tot_det += int(g.detected); tot_detpop += float(g.detected_pop)
                        tpr = float(g.detected) / max(int(g.n_poisoned), 1); rec += M[c] * tpr * (0.1 * n_c[c])  # RMB: (M/10000) * (10000*0.1*n_c) * TPR
                        tpr_num += tpr
                    alloc_rows.append(dict(rule=rule, F_total=F, K_total=K_total, strategy=strat, draw=draw, detected=int(tot_det),
                                           detected_pop=float(tot_detpop), detected_pop_share=float(tot_detpop / V_total),
                                           recovered_funds_rmb=float(rec), mean_tpr=tpr_num / len(cities)))
    ad = pd.DataFrame(alloc_rows)
    summ = ad.groupby(["rule", "F_total", "strategy"]).agg(K_total=("K_total", "first"), detected_mean=("detected", "mean"), detected_lo=("detected", lambda x: np.percentile(x, 2.5)), detected_hi=("detected", lambda x: np.percentile(x, 97.5)),
                                                             detected_pop_mean=("detected_pop", "mean"), detected_pop_share_mean=("detected_pop_share", "mean"), detected_pop_share_lo=("detected_pop_share", lambda x: np.percentile(x, 2.5)), detected_pop_share_hi=("detected_pop_share", lambda x: np.percentile(x, 97.5)),
                                                             recovered_funds_mean=("recovered_funds_rmb", "mean"), recovered_funds_lo=("recovered_funds_rmb", lambda x: np.percentile(x, 2.5)), recovered_funds_hi=("recovered_funds_rmb", lambda x: np.percentile(x, 97.5)),
                                                             mean_tpr=("mean_tpr", "mean")).reset_index().round(3)
    for c in COSTS:
        summ["audit_cost_rmb_%d" % c] = summ["K_total"] * c
        summ["net_rmb_%d" % c] = (summ["recovered_funds_mean"] - summ["K_total"] * c).round(1)
    summ.to_csv(os.path.join(a.outdir, "allocation_summary.csv"), index=False, lineterminator="\n")
    summ[summ.strategy == "residual"].to_csv(os.path.join(a.outdir, "pareto_frontier.csv"), index=False, lineterminator="\n")
    json.dump({"cities": cities, "F_total": F_TOTAL, "costs_per_record_rmb": COSTS, "sigma": SIGMA, "tau": TAU, "delta": DELTA, "rate": RATE, "draws": DRAWS,
               "N_total": int(N_total), "V_total": float(V_total), "M_per_10k": {k: round(float(v), 2) for k, v in M.items()},
               "weights": {r: dict(zip(cities, np.round(weights(r), 4).tolist())) for r in ["equal_share", "risk_weighted", "equity_weighted", "combined"]},
               "elapsed_s": round(time.time() - t0, 1), "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "assumption": "costs per audited record are assumed (50/200/500 RMB), not observed audit fees; programme budget 10,000 RMB per priority cell"},
              open(os.path.join(a.outdir, "headline.json"), "w"), indent=1)
    print(summ[summ.strategy == "residual"].round(1).to_string(index=False)); print("elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
