# -*- coding: utf-8 -*-
import os, sys, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from stats_utils import boot_ci, paired_contrast, bh
d = pd.read_csv(os.path.join(HERE, "results", "draws.csv"))
# cross-city pooled summary by scheme/model/arm
rows = []
for (scheme, model, arm), g in d.groupby(["scheme", "model", "arm"]):
    lo, hi = boot_ci(g["dropout_pct"].to_numpy(), 2000, seed=13)
    rows.append(dict(scheme=scheme, model=model, arm=arm, n=len(g), dropout_mean=round(g["dropout_pct"].mean(), 2), boot_lo=round(lo, 2), boot_hi=round(hi, 2),
                     budget_mean=round(g["budget_shift_per_10k"].mean(), 0), popdrop_mean=round(g["vuln_pop_dropped_per_100k"].mean(), 0),
                     bias_mean=round(g["bias_vulnerable_c"].mean(), 2), rho_clean=round(g["rho_clean"].mean(), 3)))
s = pd.DataFrame(rows); s.to_csv(os.path.join(HERE, "results", "summary.csv"), index=False)
# paired directional - random per (scheme, model, city)
piv = d.pivot_table(index=["scheme", "model", "city", "draw"], columns="arm", values=["dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]).reset_index()
piv.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in piv.columns]
crows = []
for (scheme, model, city), g in piv.groupby(["scheme", "model", "city"]):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        a = g[metric + "_directional"].to_numpy(); b = g[metric + "_random"].to_numpy()
        m, lo, hi, p = paired_contrast(a, b, 2000, seed=7)
        crows.append(dict(scheme=scheme, model=model, city=city, metric=metric, mean_dir=round(a.mean(), 3), mean_rnd=round(b.mean(), 3),
                          contrast=round(m, 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3), wilcoxon_p=p))
c = pd.DataFrame(crows)
for metric, g in c.groupby("metric"):
    c.loc[g.index, "bh_q"] = bh(g["wilcoxon_p"].to_numpy())
c.to_csv(os.path.join(HERE, "results", "contrasts_bh.csv"), index=False)
cd = c[c.metric == "dropout_pct"]
moran = json.load(open(os.path.join(HERE, "results", "moran.json")))
head = {"moran": moran,
        "spatialcv_models": cd[(cd.scheme == "spatialcv")][["model", "city", "contrast", "bh_q"]].round(3).to_dict("records"),
        "randomcv_models": cd[(cd.scheme == "randomcv")][["model", "city", "contrast", "bh_q"]].round(3).to_dict("records"),
        "n_positive_contrasts_spatialcv": int((cd[cd.scheme == "spatialcv"]["contrast"] > 0).sum()), "n_spatialcv_tests": int((cd.scheme == "spatialcv").sum()),
        "n_sig_bh05_spatialcv": int((cd[cd.scheme == "spatialcv"]["bh_q"] < 0.05).sum())}
json.dump(head, open(os.path.join(HERE, "results", "headline.json"), "w"), indent=1, default=str)
print(json.dumps(head, indent=1, default=str)[:3000])
