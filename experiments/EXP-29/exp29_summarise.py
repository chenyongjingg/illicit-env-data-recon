# -*- coding: utf-8 -*-
"""EXP-29 / EXP-36 summarise: multi-objective priority and equity outcomes at 10% contamination (OOF).
Outputs: results/mo_summary_city.csv, results/mo_overall.csv, results/equity_summary.csv, results/headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, "results"); ROOT = os.path.dirname(os.path.dirname(HERE))

def main():
    mo = pd.read_csv(os.path.join(RES, "mo_draws.csv")); eq = pd.read_csv(os.path.join(RES, "equity_draws.csv"))
    key = ["city", "model", "rule", "scheme"]
    p = mo.pivot_table(index=key + ["draw"], columns="arm", values="dropout_pct").reset_index()
    p["diff_dr"] = p["directional"] - p["random"]; p["diff_dt"] = p["directional"] - p["threshold"]
    cm = p.groupby(key).agg(drop_dir=("directional", "mean"), drop_rnd=("random", "mean"), drop_thr=("threshold", "mean"),
                            contrast_dr=("diff_dr", "mean"), contrast_dt=("diff_dt", "mean")).reset_index().round(2)
    jac = mo.pivot_table(index=key + ["draw"], columns="arm", values="jaccard").reset_index()
    cm = cm.merge(jac.groupby(key).agg(jaccard_dir=("directional", "mean"), jaccard_rnd=("random", "mean")).reset_index().round(4), on=key)
    # per-city (mean over models)
    cs = cm.groupby(["city", "rule", "scheme"]).agg(drop_dir=("drop_dir", "mean"), drop_rnd=("drop_rnd", "mean"), drop_thr=("drop_thr", "mean"),
                                                     contrast_dr=("contrast_dr", "mean"), contrast_dt=("contrast_dt", "mean"),
                                                     n_models_pos=("contrast_dr", lambda x: int((x > 0).sum()))).reset_index().round(2)
    cs.to_csv(os.path.join(RES, "mo_summary_city.csv"), index=False, lineterminator="\n")
    # overall by rule/scheme (city-level means across the 13 cities; also config-level counts)
    ov = cs.groupby(["rule", "scheme"]).agg(n_cities=("city", "size"), cities_pos=("contrast_dr", lambda x: int((x > 0).sum())),
                                             contrast_median=("contrast_dr", "median"), contrast_min=("contrast_dr", "min"), contrast_max=("contrast_dr", "max"),
                                             drop_dir_median=("drop_dir", "median"), drop_dir_min=("drop_dir", "min"), drop_dir_max=("drop_dir", "max"),
                                             drop_rnd_median=("drop_rnd", "median"), contrast_dt_median=("contrast_dt", "median"),
                                             cities_dt_pos=("contrast_dt", lambda x: int((x > 0).sum()))).reset_index().round(2)
    cfg = cm.groupby(["rule", "scheme"]).agg(n_configs=("contrast_dr", "size"), configs_pos=("contrast_dr", lambda x: int((x > 0).sum())),
                                             contrast_median=("contrast_dr", "median"), contrast_min=("contrast_dr", "min"), contrast_max=("contrast_dr", "max")).reset_index().round(2)
    ov = ov.merge(cfg, on=["rule", "scheme"])
    ov.to_csv(os.path.join(RES, "mo_overall.csv"), index=False, lineterminator="\n")
    # paired comparison: multiobjective scheme vs single (same city-model)
    m = cm.merge(cm[cm.rule == "single_lst"][["city", "model", "contrast_dr"]].rename(columns={"contrast_dr": "single_contrast"}), on=["city", "model"])
    m = m[m.rule == "multiobjective"]
    pair = m.groupby("scheme").agg(n_configs=("contrast_dr", "size"), mo_lower_than_single=("contrast_dr", lambda x: int((x < m.loc[x.index, "single_contrast"] - 1e-9).sum())),
                                   mo_higher_than_single=("contrast_dr", lambda x: int((x > m.loc[x.index, "single_contrast"] + 1e-9).sum())),
                                   median_single=("single_contrast", "median"), median_mo=("contrast_dr", "median"),
                                   median_drop_dir_single=("drop_dir", "median")).reset_index().round(2)
    # also median drop_dir of single for comparison
    s_drop = cm[cm.rule == "single_lst"].groupby("scheme").agg(median_drop_dir_single=("drop_dir", "median")).reset_index()
    sg = cm[cm.rule == "single_lst"]["drop_dir"].median(); pair["median_drop_dir_single_all"] = round(float(sg), 2)
    pair.to_csv(os.path.join(RES, "mo_vs_single.csv"), index=False, lineterminator="\n")
    # ---------------- equity (EXP-36) ----------------
    ev = eq.pivot_table(index=["city", "model", "draw"], columns="arm", values=["gini", "theil", "atkinson_05", "atkinson_1", "theil_between", "theil_within"]).reset_index()
    ec = []
    for metric in ["gini", "theil", "atkinson_05", "atkinson_1", "theil_between", "theil_within"]:
        d = pd.DataFrame({"city": ev["city"], "model": ev["model"], "draw": ev["draw"], "clean": ev[(metric, "clean")], "directional": ev[(metric, "directional")], "random": ev[(metric, "random")], "threshold": ev[(metric, "threshold")]})
        d["chg_dir"] = d["directional"] - d["clean"]; d["chg_rnd"] = d["random"] - d["clean"]; d["diff_dir_rnd"] = d["chg_dir"] - d["chg_rnd"]
        g = d.groupby(["city", "model"]).agg(**{metric + "_clean": ("clean", "mean"), metric + "_dir": ("directional", "mean"), metric + "_rnd": ("random", "mean"),
                                                 metric + "_chg_dir": ("chg_dir", "mean"), metric + "_chg_rnd": ("chg_rnd", "mean"), metric + "_diff_dir_rnd": ("diff_dir_rnd", "mean")}).reset_index()
        ec.append(g)
    e = ec[0]
    for g in ec[1:]: e = e.merge(g, on=["city", "model"])
    e = e.round(5); e.to_csv(os.path.join(RES, "equity_city_model.csv"), index=False, lineterminator="\n")
    city_e = e.groupby("city").mean(numeric_only=True).reset_index().round(5)
    city_e.to_csv(os.path.join(RES, "equity_summary.csv"), index=False, lineterminator="\n")
    def agg_metric(m):
        return dict(clean_median=round(float(e[m + "_clean"].median()), 4), dir_median=round(float(e[m + "_dir"].median()), 4), rnd_median=round(float(e[m + "_rnd"].median()), 4),
                    chg_dir_median=round(float(e[m + "_chg_dir"].median()), 4), chg_dir_min=round(float(e[m + "_chg_dir"].min()), 4), chg_dir_max=round(float(e[m + "_chg_dir"].max()), 4),
                    n_configs_chg_dir_neg=int((e[m + "_chg_dir"] < 0).sum()), n_configs=int(len(e)),
                    diff_dir_rnd_median=round(float(e[m + "_diff_dir_rnd"].median()), 4),
                    n_configs_dir_below_rnd=int((e[m + "_diff_dir_rnd"] < 0).sum()))
    eq_head = {m: agg_metric(m) for m in ["gini", "theil", "atkinson_05", "atkinson_1", "theil_between", "theil_within"]}
    head = {"multobjective": ov.to_dict("records"), "mo_vs_single": pair.to_dict("records"), "equity": eq_head}
    json.dump(head, open(os.path.join(RES, "headline.json"), "w"), indent=1, default=str)
    print(ov.to_string(index=False)); print(pair.to_string(index=False)); print(json.dumps(eq_head, indent=1))

if __name__ == "__main__":
    main()
