# -*- coding: utf-8 -*-
"""EXP-35 summarise: detection -> repair -> recovery table; output results/repair_summary.csv, results/closed_loop.csv, results/headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, "results")

def main():
    d = pd.read_csv(os.path.join(RES, "repair_draws.csv"))
    # detection stats (same for every arm within city-model-draw): take arm == "none"
    base = d[d.arm == "none"].copy()
    det = base.groupby(["city", "model"]).agg(n_poisoned=("n_poisoned", "first"), n_audited=("n_audited", "first"), n_flagged=("n_flagged", "mean"),
                                               n_true_flagged=("n_true_flagged", "mean"), n_false_pos=("n_false_pos", "mean")).reset_index()
    det["TPR"] = (det.n_true_flagged / det.n_poisoned).round(4); det["FPR_per_audit"] = (det.n_false_pos / det.n_audited).round(4)
    det["PPV"] = (det.n_true_flagged / det.n_flagged.replace(0, np.nan)).round(4); det["audits_per_caught"] = (det.n_audited / det.n_true_flagged.replace(0, np.nan)).round(1)
    det.round(3).to_csv(os.path.join(RES, "detection_summary.csv"), index=False, lineterminator="\n")
    # arm summary per city-model
    g = d.groupby(["city", "model", "arm"]).agg(dropout_pct=("dropout_pct", "mean"), jaccard=("jaccard", "mean"), spearman_rho=("spearman_rho", "mean"),
                                                bias_vulnerable_c=("bias_vulnerable_c", "mean"), budget_shift_per_10k=("budget_shift_per_10k", "mean"),
                                                vuln_pop_dropped_per_100k=("vuln_pop_dropped_per_100k", "mean")).reset_index()
    none = g[g.arm == "none"].set_index(["city", "model"])
    g["recovery_pct"] = [round(100.0 * (1 - r.dropout_pct / none.loc[(r.city, r.model), "dropout_pct"]), 2) if none.loc[(r.city, r.model), "dropout_pct"] > 0 else np.nan for _, r in g.iterrows()]
    g["bias_removed_pct"] = [round(100.0 * (1 - r.bias_vulnerable_c / none.loc[(r.city, r.model), "bias_vulnerable_c"]), 2) if none.loc[(r.city, r.model), "bias_vulnerable_c"] != 0 else np.nan for _, r in g.iterrows()]
    g.round(3).to_csv(os.path.join(RES, "repair_summary.csv"), index=False, lineterminator="\n")
    # overall (rf, all 13 cities; gbm/ridge for 3 original cities separately)
    def overall(sub, label):
        s = sub.groupby("arm").agg(n_configs=("city", "size"), dropout_mean=("dropout_pct", "mean"), dropout_median=("dropout_pct", "median"),
                                   recovery_mean=("recovery_pct", "mean"), recovery_median=("recovery_pct", "median"), recovery_min=("recovery_pct", "min"), recovery_max=("recovery_pct", "max"),
                                   bias_median=("bias_vulnerable_c", "median"), jaccard_median=("jaccard", "median"),
                                   budget_shift_median=("budget_shift_per_10k", "median"), n_configs_recovery_gt_50=("recovery_pct", lambda x: int((x > 50).sum()))).reset_index().round(2)
        s["scope"] = label; return s
    ov = pd.concat([overall(g[g.model == "rf"], "rf_all_cities"), overall(g[g.model != "rf"], "gbm_ridge_original_3")], ignore_index=True)
    ov.to_csv(os.path.join(RES, "repair_overall.csv"), index=False, lineterminator="\n")
    dsum = det.groupby("model").agg(TPR_mean=("TPR", "mean"), TPR_min=("TPR", "min"), TPR_max=("TPR", "max"), PPV_median=("PPV", "median"), audits_per_caught_median=("audits_per_caught", "median"),
                                    n_false_pos_mean=("n_false_pos", "mean")).round(3).reset_index()
    dsum.to_csv(os.path.join(RES, "detection_overall.csv"), index=False, lineterminator="\n")
    print(ov.to_string(index=False)); print(dsum.to_string(index=False))
    json.dump({"overall": ov.to_dict("records"), "detection_by_model": dsum.to_dict("records")}, open(os.path.join(RES, "headline.json"), "w"), indent=1, default=str)

if __name__ == "__main__":
    main()
