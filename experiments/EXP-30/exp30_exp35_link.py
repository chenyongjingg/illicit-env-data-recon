# -*- coding: utf-8 -*-
"""Link EXP-30 (cross-city audit budget) and EXP-35 (detection -> repair -> recovery): budget efficiency of
'audit + re-measure correction' vs 'audit + robust retraining' vs 'robust retraining without audit'.
Inputs : experiments/EXP-35/results/repair_summary.csv (city, model, arm: dropout_pct, recovery_pct, ...)
         experiments/EXP-35/results/repair_draws.csv (n, n_audited)
Output : experiments/EXP-30/results/link_audit_repair.csv, link_headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); RES35 = os.path.join(ROOT, "experiments", "EXP-35", "results")
COSTS = [50, 200, 500]; ARM_NEEDS_AUDIT = {"none": False, "drop": True, "correct": True, "downweight": True, "trimmed": False, "huber": False}
ARM_LABEL = {"none": "no repair (contaminated baseline)", "drop": "audit + drop flagged", "correct": "audit + re-measure correction", "downweight": "audit + down-weight flagged",
             "trimmed": "trimmed retraining (no audit)", "huber": "Huber/robust loss (no audit)"}
def main():
    g = pd.read_csv(os.path.join(RES35, "repair_summary.csv")); d = pd.read_csv(os.path.join(RES35, "repair_draws.csv"))
    nn = d[d.arm == "none"].groupby(["city", "model"]).agg(n=("n", "first"), n_audited=("n_audited", "first")).reset_index()
    rf = g[g.model == "rf"].merge(nn[nn.model == "rf"], on=["city", "model"], how="left")
    rows = []
    for arm, sub in rf.groupby("arm"):
        cost = {c: float((sub["n_audited"] * c).mean()) for c in COSTS} if ARM_NEEDS_AUDIT.get(arm, False) else {c: 0.0 for c in COSTS}
        rec = float(sub["recovery_pct"].mean()); d0 = float(sub["dropout_pct"].mean())
        row = dict(arm=arm, label=ARM_LABEL.get(arm, arm), needs_audit=ARM_NEEDS_AUDIT.get(arm, False), n_cities=int(len(sub)), dropout_mean_pct=round(d0, 2),
                   recovery_mean_pct=round(rec, 2), recovery_median_pct=round(float(sub["recovery_pct"].median()), 2), recovery_min_pct=round(float(sub["recovery_pct"].min()), 2), recovery_max_pct=round(float(sub["recovery_pct"].max()), 2),
                   cities_recovery_gt_50=int((sub["recovery_pct"] > 50).sum()), bias_vulnerable_median_c=round(float(sub["bias_vulnerable_c"].median()), 3),
                   budget_shift_median=round(float(sub["budget_shift_per_10k"].median()), 1))
        for c in COSTS:
            row["mean_audit_cost_rmb_%d" % c] = round(cost[c], 1)
            row["recovery_pct_per_10k_rmb_%d" % c] = round(rec / cost[c] * 10000.0, 2) if cost[c] > 0 else None
        rows.append(row)
    out = pd.DataFrame(rows); out.to_csv(os.path.join(HERE, "results", "link_audit_repair.csv"), index=False, lineterminator="\n")
    json.dump({"assumption": "audit cost per record assumed 50/200/500 RMB; audit fraction 10% of cells (EXP-35); recovery = 1 - dropout_arm/dropout_none (rf, 13 cities); trimmed retraining needs no audit",
               "table": out.to_dict("records")}, open(os.path.join(HERE, "results", "link_headline.json"), "w"), indent=1, default=str)
    print(out[["arm", "needs_audit", "dropout_mean_pct", "recovery_mean_pct", "recovery_median_pct", "cities_recovery_gt_50", "mean_audit_cost_rmb_200", "recovery_pct_per_10k_rmb_200"]].to_string(index=False))
if __name__ == "__main__":
    main()
