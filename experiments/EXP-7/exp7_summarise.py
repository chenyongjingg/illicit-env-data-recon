# -*- coding: utf-8 -*-
import os, sys, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from stats_utils import boot_ci, paired_contrast, bh
d = pd.read_csv(os.path.join(HERE, "results", "draws.csv"))
# heatmap cells: pooled over cities and models, by arm, delta, rate
rows = []
for (arm, delta, rate), g in d.groupby(["arm", "delta", "rate_pct"]):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k", "bias_vulnerable_c"):
        lo, hi = boot_ci(g[metric].to_numpy(), 2000, seed=11)
        rows.append(dict(arm=arm, delta=delta, rate_pct=rate, metric=metric, n=len(g), mean=round(g[metric].mean(), 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3)))
summ = pd.DataFrame(rows); summ.to_csv(os.path.join(HERE, "results", "summary_heatmap.csv"), index=False)
# paired contrasts directional - random at the finest independent unit: draw within (city, model, delta, rate)
piv = d.pivot_table(index=["city", "model", "delta", "rate_pct", "draw"], columns="arm", values=["dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]).reset_index()
piv.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in piv.columns]
crows = []
for (city, model, delta, rate), g in piv.groupby(["city", "model", "delta", "rate_pct"]):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        a = g[metric + "_directional"].to_numpy(); b = g[metric + "_random"].to_numpy()
        m, lo, hi, p = paired_contrast(a, b, 2000, seed=int(delta * 100 + rate * 10 + len(city)))
        crows.append(dict(city=city, model=model, delta=delta, rate_pct=rate, metric=metric, mean_dir=round(a.mean(), 3), mean_rnd=round(b.mean(), 3),
                          contrast=round(m, 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3), wilcoxon_p=p))
con = pd.DataFrame(crows)
for metric, g in con.groupby("metric"):
    con.loc[g.index, "bh_q"] = bh(np.nan_to_num(g["wilcoxon_p"].to_numpy(), nan=1.0))
con.to_csv(os.path.join(HERE, "results", "contrasts_bh.csv"), index=False)
cd = con[con.metric == "dropout_pct"]
head = {"n_contrast_tests": int(len(cd)), "n_sig_bh05": int((cd.bh_q < 0.05).sum()), "n_ties": int((cd["contrast"] == 0).sum()), "n_negative": int((cd["contrast"] < 0).sum()),
        "n_positive": int((cd["contrast"] > 0).sum()), "n_nonpositive": int((cd["contrast"] <= 0).sum()),
        "min_contrast": float(cd["contrast"].min()), "max_contrast": float(cd["contrast"].max()),
        "nonpositive_configs": cd[cd["contrast"] <= 0][["city", "model", "delta", "rate_pct", "contrast", "wilcoxon_p"]].to_dict("records"),
        "by_rate_directional_dropout": d[d.arm == "directional"].groupby("rate_pct")["dropout_pct"].mean().round(2).to_dict(),
        "by_delta_directional_dropout": d[(d.arm == "directional") & (d.rate_pct == 10.0)].groupby("delta")["dropout_pct"].mean().round(2).to_dict(),
        "by_delta_random_dropout": d[(d.arm == "random") & (d.rate_pct == 10.0)].groupby("delta")["dropout_pct"].mean().round(2).to_dict(),
        "by_delta_budget_dir": d[(d.arm == "directional") & (d.rate_pct == 10.0)].groupby("delta")["budget_shift_per_10k"].mean().round(0).to_dict()}
json.dump(head, open(os.path.join(HERE, "results", "headline.json"), "w"), indent=1, default=str)
print(json.dumps(head, indent=1, default=str)[:2500])
