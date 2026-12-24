# -*- coding: utf-8 -*-
"""EXP-15: audit cost - recovered misallocation closed loop.

Assumptions (explicit, not empirical audit fees):
  - Programme budget = 10,000 RMB per priority (top-decile) cell, uniform; top-decile list = 10% of cells.
    Hence audit of fraction f of all records costs f*N*c, and the programme budget is 10,000*0.1*N = 1,000*N RMB;
    audit cost per 10,000 RMB of programme budget = 10*f*c.
  - Cost per re-measured record c in {50, 200, 500} RMB (assumption range; no real fee data used).
  - Detected poisoned records are corrected; residual contamination = r*(1 - TPR); misallocation is linear in rate
    (checked against EXP-7). So recovered misallocation per 10,000 RMB of programme budget = M10 * TPR.
  - TPR(f, strategy, mode) from EXP-8 / EXP-14 detection at 10% contamination, delta = 2 C.
Outputs: net benefit per 10,000 RMB budget, recovered per 10,000 RMB audit budget, optimal coverage, bootstrap CIs over draws."""
import os, sys, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)
COSTS = [50, 200, 500]; FRACS = [0.01, 0.05, 0.10, 0.20, 0.30]
# misallocation per 10,000 budget at 10% directional contamination (population-weighted budget share, EXP-1 definition)
g23 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-23/results/allocation_exp1seeds_summary.csv"))
M_ind = float(g23[(g23.top_frac == 0.10) & (g23.rule == "population")]["budget_mean"].iloc[0])
M_ind_uniform = float(g23[(g23.top_frac == 0.10) & (g23.rule == "uniform")]["budget_mean"].iloc[0])
M_ind_vuln = float(g23[(g23.top_frac == 0.10) & (g23.rule == "vulnerability")]["budget_mean"].iloc[0])
cl = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/clustered_draws.csv"))
M_cl = float(cl[(cl.arm == "directional") & (cl.delta == 2.0) & (cl.rate_pct == 10.0)]["budget_shift_per_10k"].mean())
M_cl_uniform = None  # clustered draws store population-weighted share only
M = {"independent": M_ind, "clustered": M_cl}
# linearity check from EXP-7
d7 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-7/results/draws.csv"))
lin = d7[(d7.arm == "directional") & (d7.delta == 2.0)].groupby("rate_pct")["budget_shift_per_10k"].mean()
slope = float((lin.index.values * lin.values).sum() / (lin.index.values ** 2).sum()); M10_lin = slope * 10
r2 = float(1 - ((lin.values - slope * lin.index.values) ** 2).sum() / ((lin.values - lin.mean()) ** 2).sum())
# detection draws
dd = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/detection_draws.csv"))
rows = []
def boot_ci(vals, n_boot=2000, seed=0):
    rng = np.random.default_rng(seed); idx = rng.integers(0, len(vals), size=(n_boot, len(vals)))
    m = vals[idx].mean(axis=1); return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))
for mode in ("independent", "clustered"):
    for strat in ("random", "residual", "combined", "uncertainty", "local_moran"):
        for f in FRACS:
            sub = dd[(dd["mode"] == mode) & (dd.strategy == strat) & (dd.audit_frac == f)]
            # per-draw TPR (pool across cities within a draw? use unit = city x draw)
            per = sub.groupby(["city", "draw"]).apply(lambda g: g.detected.sum() / g.n_poisoned.sum(), include_groups=False).to_numpy()
            tpr = float(per.mean()); lo, hi = boot_ci(per, 2000, seed=1)
            for c in COSTS:
                cost = 10 * f * c  # per 10,000 RMB programme budget
                rec = M[mode] * tpr
                rows.append(dict(mode=mode, strategy=strat, audit_frac=f, cost_per_record=c, TPR=round(tpr, 4), TPR_lo=round(lo, 4), TPR_hi=round(hi, 4),
                                 misallocation_per_10k=round(M[mode], 1), recovered_per_10k=round(rec, 1), recovered_lo=round(M[mode] * lo, 1), recovered_hi=round(M[mode] * hi, 1),
                                 audit_cost_per_10k=round(cost, 1), net_per_10k=round(rec - cost, 1),
                                 recovered_per_10k_audit_budget=round(rec / cost * 10000.0, 0) if cost > 0 else None,
                                 audit_cost_pct_of_budget=round(100.0 * cost / 10000.0, 2)))
s = pd.DataFrame(rows); s.to_csv(os.path.join(OUT, "cost_benefit_summary.csv"), index=False)
# optimal coverage per mode/strategy/cost (max net benefit)
opt = s.loc[s.groupby(["mode", "strategy", "cost_per_record"])["net_per_10k"].idxmax()].reset_index(drop=True)
opt.to_csv(os.path.join(OUT, "optimal_coverage.csv"), index=False)
# marginal net benefit between successive coverage levels (residual vs random)
marg = []
for (mode, strat, c), g in s.groupby(["mode", "strategy", "cost_per_record"]):
    g = g.sort_values("audit_frac"); prev = None
    for _, r in g.iterrows():
        if prev is not None:
            marg.append(dict(mode=mode, strategy=strat, cost_per_record=c, f_from=prev.audit_frac, f_to=r.audit_frac,
                             delta_recovered=round(r.recovered_per_10k - prev.recovered_per_10k, 1), delta_cost=round(r.audit_cost_per_10k - prev.audit_cost_per_10k, 1),
                             delta_net=round(r.net_per_10k - prev.net_per_10k, 1)))
        prev = r
pd.DataFrame(marg).to_csv(os.path.join(OUT, "marginal_returns.csv"), index=False)
head = {"M10_independent_popweighted": round(M_ind, 1), "M10_independent_uniform": round(M_ind_uniform, 1), "M10_independent_vulnerability": round(M_ind_vuln, 1), "M10_clustered_popweighted": round(M_cl, 1), "M10_linear_fit": round(float(M10_lin), 1), "linearity_R2": round(r2, 4),
        "optimal_by_mode_strategy_cost": opt[["mode", "strategy", "cost_per_record", "audit_frac", "TPR", "recovered_per_10k", "audit_cost_per_10k", "net_per_10k", "recovered_per_10k_audit_budget"]].to_dict("records"),
        "example_10pct_coverage_c200": s[(s.audit_frac == 0.10) & (s.cost_per_record == 200) & (s.strategy.isin(["random", "residual", "combined"]))][["mode", "strategy", "TPR", "recovered_per_10k", "audit_cost_per_10k", "net_per_10k", "recovered_per_10k_audit_budget"]].round(1).to_dict("records")}
json.dump(head, open(os.path.join(OUT, "headline.json"), "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in head.items() if k not in ("optimal_by_mode_strategy_cost", "example_10pct_coverage_c200")}, indent=1))
print(pd.DataFrame(head["example_10pct_coverage_c200"]).to_string(index=False))
print(opt[["mode", "strategy", "cost_per_record", "audit_frac", "TPR", "net_per_10k"]].to_string(index=False))
