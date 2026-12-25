# -*- coding: utf-8 -*-
"""Threshold inversion of the delta x rate sweep (SA Phase 2; red-team SA2 request): per city and model, the smallest
shift delta at which the directional-minus-random contrast is positive, from the existing sweep draws only
(EXP-7: 3 original cities; EXP-28 sweep: 5 new cities; in-sample, 300 trees, 30 draws, delta 0.5-3 C, rate 1-20%).
Outputs: experiments/EXP-28/results/threshold_table.csv, threshold_headline.json
"""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); RES = os.path.join(HERE, "results")
d7 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-7/results/draws.csv")); d28 = pd.read_csv(os.path.join(RES, "sweep_draws.csv"))
d = pd.concat([d7, d28], ignore_index=True)
p = d.pivot_table(index=["city", "model", "delta", "rate_pct", "draw"], columns="arm", values="dropout_pct").reset_index(); p["diff"] = p["directional"] - p["random"]
cfg = p.groupby(["city", "model", "delta", "rate_pct"])["diff"].mean().reset_index()
cd = cfg.groupby(["city", "model", "delta"])["diff"].mean().reset_index()          # averaged over rates
c10 = cfg[cfg.rate_pct == 10.0].rename(columns={"diff": "diff_rate10"})
tab = cd.pivot_table(index=["city", "model"], columns="delta", values="diff").reset_index()
c10p = c10.pivot_table(index=["city", "model"], columns="delta", values="diff_rate10").reset_index()
tab = tab.merge(c10p, on=["city", "model"], suffixes=("", "_r10"))
def dstar(row, suffix=""):
    for dd in [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        keys = (dd, str(dd), "%g" % dd) if suffix == "" else (("%g%s" % (dd, suffix)), ("%s%s" % (dd, suffix)), ("%.1f%s" % (dd, suffix)))
        for key in keys:
            if key in row.index:
                v = row[key]
                if pd.notna(v) and v > 1e-9: return dd
    return np.nan
out = tab[["city", "model"]].copy()
out["dstar_any_rate"] = tab.apply(lambda r: dstar(r, ""), axis=1); out["dstar_rate10"] = tab.apply(lambda r: dstar(r, "_r10"), axis=1)
def col(t, dd):
    for k in (dd, str(dd), "%g" % dd):
        if k in t.columns: return t[k]
    raise KeyError((dd, list(t.columns)[:6]))
out["contrast_delta0.5"] = col(tab, 0.5).round(2); out["contrast_delta1.0"] = col(tab, 1.0).round(2)
out["contrast_delta2.0"] = col(tab, 2.0).round(2); out["contrast_delta3.0"] = col(tab, 3.0).round(2)
out.to_csv(os.path.join(RES, "threshold_table.csv"), index=False, lineterminator="\n")
vc = out["dstar_any_rate"].value_counts(dropna=False).sort_index()
vc10 = out["dstar_rate10"].value_counts(dropna=False).sort_index()
delta_mean = cd.groupby("delta")["diff"].agg(["mean", "min", "max", lambda x: int((x > 1e-9).sum())]).round(2)
head = {"n_configs": int(len(out)), "dstar_any_rate_counts": {str(k): int(v) for k, v in vc.items()}, "dstar_rate10_counts": {str(k): int(v) for k, v in vc10.items()},
        "never_positive_configs": out[out.dstar_any_rate.isna()][["city", "model"]].to_dict("records"),
        "mean_contrast_by_delta": {str(k): dict(mean=float(v["mean"]), min=float(v["min"]), max=float(v["max"]), n_positive=int(v["<lambda_0>"])) for k, v in delta_mean.iterrows()},
        "note": "in-sample sweep (EXP-7 specification, 300 trees, 30 draws); contrast = mean directional minus random dropout of vulnerable cells from the clean top decile; averaged over the four rates for dstar_any_rate"}
json.dump(head, open(os.path.join(RES, "threshold_headline.json"), "w"), indent=1)
print(json.dumps(head, indent=1)[:1400]); print(out.round(1).to_string(index=False))
