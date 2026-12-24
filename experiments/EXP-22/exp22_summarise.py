# -*- coding: utf-8 -*-
import os, sys, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from stats_utils import boot_ci, paired_contrast, bh
e1 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-1/results/draws.csv"))
e1 = e1[e1.arm == "directional"][["city", "model", "rate_pct", "draw", "dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k", "n_poisoned"]].copy()
e1["arm"] = "directional"
e22 = pd.read_csv(os.path.join(HERE, "results", "draws.csv"))
d = pd.concat([e1, e22[["city", "model", "rate_pct", "draw", "dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k", "n_poisoned", "arm"]]], ignore_index=True)
# summary by arm x rate (pooled)
rows = []
for (arm, rate), g in d.groupby(["arm", "rate_pct"]):
    for m in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        lo, hi = boot_ci(g[m].to_numpy(), 2000, seed=6)
        rows.append(dict(arm=arm, rate_pct=rate, metric=m, n=len(g), mean=round(g[m].mean(), 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3)))
summ = pd.DataFrame(rows); summ.to_csv(os.path.join(HERE, "results", "summary.csv"), index=False)
# paired contrasts directional minus each control at each rate
piv = d.pivot_table(index=["city", "model", "rate_pct", "draw"], columns="arm", values=["dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]).reset_index()
piv.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in piv.columns]
crows = []
for (city, model, rate), g in piv.groupby(["city", "model", "rate_pct"]):
    for ctrl in ("nonvuln", "randsign"):
        for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
            m, lo, hi, p = paired_contrast(g[metric + "_directional"].to_numpy(), g[metric + "_" + ctrl].to_numpy(), 2000, seed=8)
            crows.append(dict(city=city, model=model, rate_pct=rate, control=ctrl, metric=metric, mean_dir=round(g[metric + "_directional"].mean(), 3),
                              mean_ctrl=round(g[metric + "_" + ctrl].mean(), 3), contrast=round(m, 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3), wilcoxon_p=p))
c = pd.DataFrame(crows)
for (ctrl, metric), gi in c.groupby(["control", "metric"]):
    c.loc[gi.index, "bh_q"] = bh(np.nan_to_num(gi["wilcoxon_p"].to_numpy(), nan=1.0))
c.to_csv(os.path.join(HERE, "results", "contrasts.csv"), index=False)
def gv(arm, rate, m="dropout_pct"): return float(d[(d.arm == arm) & (d.rate_pct == rate)][m].mean())
head = {"rate10": {arm: {"dropout": round(gv(arm, 10), 2), "budget": round(gv(arm, 10, "budget_shift_per_10k"), 1), "popdrop": round(gv(arm, 10, "vuln_pop_dropped_per_100k"), 1)} for arm in ("directional", "nonvuln", "randsign")},
        "contrast_dir_minus_randsign_10": c[(c.rate_pct == 10) & (c.control == "randsign") & (c.metric == "dropout_pct")][["city","model","contrast","boot_lo","boot_hi","wilcoxon_p","bh_q"]].round(2).to_dict("records"),
        "n_pos_dir_gt_randsign_10": int((c[(c.rate_pct == 10) & (c.control == "randsign") & (c.metric == "dropout_pct")]["contrast"] > 0).sum()),
        "n_pos_dir_gt_nonvuln_10": int((c[(c.rate_pct == 10) & (c.control == "nonvuln") & (c.metric == "dropout_pct")]["contrast"] > 0).sum())}
json.dump(head, open(os.path.join(HERE, "results", "headline.json"), "w"), indent=1, default=str)
print(json.dumps(head, indent=1, default=str)[:2000])
print(summ[(summ.rate_pct == 10) & (summ.metric == "dropout_pct")].round(2).to_string(index=False))
