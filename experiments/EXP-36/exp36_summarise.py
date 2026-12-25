# -*- coding: utf-8 -*-
"""EXP-36 summarise: equity indices on predicted heat in kelvin and population-quintile changes.
Outputs: results/equity_k_city_model.csv, results/equity_k_overall.csv, results/quintile_summary.csv, results/headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, "results")
METRICS = ["gini", "theil", "atkinson_05", "atkinson_1", "theil_between", "theil_within"]

def main():
    d = pd.read_csv(os.path.join(RES, "equity_k_draws.csv"))
    g = d.groupby(["city", "model", "arm"])[METRICS].mean().reset_index()
    p = g.pivot_table(index=["city", "model"], columns="arm", values=METRICS).reset_index()
    cm = pd.DataFrame({"city": p["city"], "model": p["model"]})
    for m in METRICS:
        cm[m + "_clean"] = p[(m, "clean")]; cm[m + "_dir"] = p[(m, "directional")]; cm[m + "_rnd"] = p[(m, "random")]; cm[m + "_thr"] = p[(m, "threshold")]
        cm[m + "_chg_dir"] = cm[m + "_dir"] - cm[m + "_clean"]; cm[m + "_chg_rnd"] = cm[m + "_rnd"] - cm[m + "_clean"]
        cm[m + "_diff_dir_rnd"] = cm[m + "_chg_dir"] - cm[m + "_chg_rnd"]
    cm.round(7).to_csv(os.path.join(RES, "equity_k_city_model.csv"), index=False, lineterminator="\n")
    rows = []
    for m in METRICS:
        for sub, lab in [(cm, "all_models"), (cm[cm.model == "rf"], "rf_only")]:
            rows.append(dict(metric=m, scope=lab, n_configs=len(sub), clean_median=round(float(sub[m + "_clean"].median()), 6),
                             chg_dir_median=round(float(sub[m + "_chg_dir"].median()), 7), chg_dir_min=round(float(sub[m + "_chg_dir"].min()), 7), chg_dir_max=round(float(sub[m + "_chg_dir"].max()), 7),
                             n_chg_dir_neg=int((sub[m + "_chg_dir"] < 0).sum()), diff_dir_rnd_median=round(float(sub[m + "_diff_dir_rnd"].median()), 7),
                             n_dir_below_rnd=int((sub[m + "_diff_dir_rnd"] < 0).sum()), n_chg_rnd_pos=int((sub[m + "_chg_rnd"] > 0).sum())))
    ov = pd.DataFrame(rows); ov.to_csv(os.path.join(RES, "equity_k_overall.csv"), index=False, lineterminator="\n")
    q = pd.read_csv(os.path.join(RES, "quintile_draws.csv"))
    qs = q.groupby(["arm", "quintile"]).agg(dmean_mean=("dmean", "mean"), dmean_median=("dmean", "median"), dmean_min=("dmean", "min"), dmean_max=("dmean", "max"), n=("dmean", "size")).reset_index().round(4)
    qs.to_csv(os.path.join(RES, "quintile_summary.csv"), index=False, lineterminator="\n")
    qc = q[q.arm == "directional"].groupby(["city", "model", "quintile"])["dmean"].mean().reset_index()
    qwide = qc.pivot_table(index=["city", "model"], columns="quintile", values="dmean").reset_index()
    qwide["most_negative_quintile"] = qwide[[1, 2, 3, 4, 5]].idxmin(axis=1)
    qwide.round(4).to_csv(os.path.join(RES, "quintile_city_model_dir.csv"), index=False, lineterminator="\n")
    head = {"equity_k_overall": ov.to_dict("records"), "quintile_summary": qs.to_dict("records"),
            "most_negative_quintile_counts": qwide["most_negative_quintile"].value_counts().sort_index().to_dict(),
            "n_configs": int(len(qwide)), "quintile_dmean_dir_rf": q[(q.arm == "directional") & (q.model == "rf")].groupby("quintile")["dmean"].agg(["mean", "median"]).round(4).to_dict()}
    json.dump(head, open(os.path.join(RES, "headline.json"), "w"), indent=1, default=str)
    print(ov.to_string(index=False)); print(qs.to_string(index=False)); print(qwide["most_negative_quintile"].value_counts().to_dict())

if __name__ == "__main__":
    main()
