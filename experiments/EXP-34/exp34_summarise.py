# -*- coding: utf-8 -*-
"""EXP-34 summarise: mapping scenarios vs the direct directional arm (EXP-21/EXP-28 OOF draws) and the random null.
Outputs: results/mapping_summary.csv, results/mapping_city_model.csv, results/headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, "results"); ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    m = pd.read_csv(os.path.join(RES, "mapping_draws.csv"))
    oof = pd.concat([pd.read_csv(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")), pd.read_csv(os.path.join(ROOT, "experiments/EXP-28/results/oof_draws.csv"))], ignore_index=True)
    oof = oof[oof.rate_pct == 10.0]
    ref = oof.groupby(["city", "model", "arm"])["dropout_pct"].mean().unstack().reset_index().rename(columns={"directional": "direct_dir_drop", "random": "random_drop", "threshold": "threshold_drop"})
    ref = ref[ref.city.isin(m.city.unique())]
    cm = m.groupby(["scenario", "city", "model"]).agg(dropout_pct=("dropout_pct", "mean"), achieved_dose=("achieved_dose", "mean"), target_dose=("target_dose", "first"),
                                                        dose_vuln_share=("dose_vuln_share", "mean"), jaccard=("jaccard", "mean"), spearman_rho=("spearman_rho", "mean"),
                                                        bias_vulnerable_c=("bias_vulnerable_c", "mean"), budget_shift_per_10k=("budget_shift_per_10k", "mean"),
                                                        vuln_pop_dropped_per_100k=("vuln_pop_dropped_per_100k", "mean")).reset_index()
    cm = cm.merge(ref, on=["city", "model"], how="left")
    cm["ratio_to_direct"] = (cm["dropout_pct"] / cm["direct_dir_drop"].replace(0, np.nan)).round(3)
    cm["above_random"] = cm["dropout_pct"] > cm["random_drop"]
    cm.round(3).to_csv(os.path.join(RES, "mapping_city_model.csv"), index=False, lineterminator="\n")
    sm = cm.groupby(["scenario", "model"]).agg(n_configs=("city", "size"), dropout_median=("dropout_pct", "median"), dropout_min=("dropout_pct", "min"), dropout_max=("dropout_pct", "max"),
                                               achieved_dose_median=("achieved_dose", "median"), target_dose=("target_dose", "first"),
                                               dose_vuln_share_median=("dose_vuln_share", "median"), ratio_to_direct_median=("ratio_to_direct", "median"),
                                               direct_drop_median=("direct_dir_drop", "median"), random_drop_median=("random_drop", "median"),
                                               configs_above_random=("above_random", "sum"), bias_median=("bias_vulnerable_c", "median"),
                                               budget_shift_median=("budget_shift_per_10k", "median")).reset_index().round(2)
    sm.to_csv(os.path.join(RES, "mapping_summary.csv"), index=False, lineterminator="\n")
    rf = sm[sm.model == "rf"]
    head = {"main_scenario": "buffer_2km", "scenario_summary_rf": rf.to_dict("records"),
            "per_city_rf": cm[cm.model == "rf"][["scenario", "city", "dropout_pct", "achieved_dose", "target_dose", "dose_vuln_share", "ratio_to_direct", "direct_dir_drop", "random_drop"]].round(2).to_dict("records")}
    json.dump(head, open(os.path.join(RES, "headline.json"), "w"), indent=1, default=str)
    print(sm.to_string(index=False)); print(cm[cm.model == "rf"].pivot_table(index="city", columns="scenario", values="dropout_pct").round(1).to_string())

if __name__ == "__main__":
    main()
