# -*- coding: utf-8 -*-
"""EXP-28 sweep summarise: EXP-7 delta x rate sweep replicated on the five new cities.
Config = (city, model, delta, rate); contrast = mean(directional dropout) - mean(random dropout) over 30 draws.
Outputs: results/sweep_config.csv, results/sweep_summary.csv, results/sweep_headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, "results"); ROOT = os.path.dirname(os.path.dirname(HERE))
def summarize(d, label):
    p = d.pivot_table(index=["city", "model", "delta", "rate_pct", "draw"], columns="arm", values="dropout_pct").reset_index()
    p["diff"] = p["directional"] - p["random"]
    cfg = p.groupby(["city", "model", "delta", "rate_pct"]).agg(drop_dir=("directional", "mean"), drop_rnd=("random", "mean"), contrast=("diff", "mean"), contrast_sd=("diff", "std")).reset_index()
    cfg["sign"] = np.where(cfg.contrast > 1e-9, "positive", np.where(cfg.contrast < -1e-9, "negative", "tie"))
    return cfg
def main():
    d = pd.read_csv(os.path.join(RES, "sweep_draws.csv")); cfg = summarize(d, "new5")
    cfg.round(3).to_csv(os.path.join(RES, "sweep_config.csv"), index=False, lineterminator="\n")
    base = summarize(pd.read_csv(os.path.join(ROOT, "experiments/EXP-7/results/draws.csv")), "orig3")
    base.round(3).to_csv(os.path.join(RES, "sweep_config_orig3_recomputed.csv"), index=False, lineterminator="\n")
    def tab(c):
        return dict(n_configs=int(len(c)), n_positive=int((c.sign == "positive").sum()), n_ties=int((c.sign == "tie").sum()), n_negative=int((c.sign == "negative").sum()),
                    min_contrast=float(c.contrast.min()), max_contrast=float(c.contrast.max()), median_contrast=float(c.contrast.median()),
                    ties_by_model=c[c.sign == "tie"].groupby("model").size().to_dict(), neg_by_city_model={ "%s|%s" % k: int(v) for k, v in c[c.sign == "negative"].groupby(["city", "model"]).size().items()})
    out = {"new5": tab(cfg), "orig3_exp7": tab(base)}
    # main cell delta=2, rate=10
    mc = cfg[(cfg.delta == 2.0) & (cfg.rate_pct == 10.0)].round(2)
    mc.to_csv(os.path.join(RES, "sweep_main_cell.csv"), index=False, lineterminator="\n")
    out["main_cell"] = mc.to_dict("records")
    # by city (mean over models) at each delta x rate: count positive
    bc = cfg.groupby(["city", "delta", "rate_pct"]).agg(contrast=("contrast", "mean")).reset_index()
    out["city_cells"] = {"n": int(len(bc)), "n_positive": int((bc.contrast > 1e-9).sum()), "n_tie": int((bc.contrast.abs() <= 1e-9).sum()), "n_negative": int((bc.contrast < -1e-9).sum()),
                         "min": float(bc.contrast.min()), "max": float(bc.contrast.max())}
    out["ties_detail"] = cfg[cfg.sign == "tie"][["city", "model", "delta", "rate_pct"]].to_dict("records")[:60]
    json.dump(out, open(os.path.join(RES, "sweep_headline.json"), "w"), indent=1, default=str)
    print(json.dumps({k: v for k, v in out.items() if k not in ("ties_detail", "main_cell")}, indent=1, default=str)); print(mc.to_string(index=False))
if __name__ == "__main__":
    main()
