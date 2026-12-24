# -*- coding: utf-8 -*-
import os, sys, json
import numpy as np, pandas as pd
from scipy.stats import wilcoxon
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from stats_utils import boot_ci, paired_contrast, bh
cl = pd.read_csv(os.path.join(HERE, "results", "clustered_draws.csv")); cl["contamination"] = "clustered"
ind = pd.read_csv(os.path.join(ROOT, "experiments/EXP-7/results/draws.csv"))
ind = ind[ind.arm.isin(["directional", "random"])].copy(); ind["contamination"] = "independent"
cols = ["city", "model", "arm", "contamination", "delta", "rate_pct", "draw", "n_poisoned", "dropout_pct", "jaccard", "spearman_rho", "bias_vulnerable_c", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]
ind["n_centers"] = np.nan; ind["n_poisoned"] = np.nan
d = pd.concat([ind[cols + ["n_centers"]], cl[cols + ["n_centers"]]], ignore_index=True)
# marginal summary: contamination x arm x delta x rate (pooled over cities, models, draws)
rows = []
for (cont, arm, delta, rate), g in d.groupby(["contamination", "arm", "delta", "rate_pct"]):
    for m in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        lo, hi = boot_ci(g[m].to_numpy(), 2000, seed=5)
        rows.append(dict(contamination=cont, arm=arm, delta=delta, rate_pct=rate, metric=m, n=len(g), mean=round(g[m].mean(), 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3)))
summ = pd.DataFrame(rows); summ.to_csv(os.path.join(HERE, "results", "summary_marginal.csv"), index=False)
# contrasts: clustered minus independent within arm; and directional minus random within contamination
piv = d.pivot_table(index=["contamination", "arm", "city", "model", "delta", "rate_pct", "draw"], values=["dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]).reset_index()
piv.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in piv.columns]
crows = []
for (delta, rate), g in piv.groupby(["delta", "rate_pct"]):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        for city in ["nanjing", "beijing", "shanghai"]:
            for model in ["rf", "gbm", "ridge"]:
                gg = g[(g.city == city) & (g.model == model)]
                # directional minus random within contamination mode
                for cont in ("clustered", "independent"):
                    a = gg[(gg.contamination == cont) & (gg.arm == "directional")][metric + "_dropout_pct" if metric == "dropout_pct" else metric + "_" + metric.replace("_pct", "")].to_numpy() if False else None
                # easier: merge on draw for site pairs
        for model in ["rf", "gbm", "ridge"]:
            pass
# build contrasts cleanly by merging arms on keys
def contrast_table(metric):
    out = []
    for (cont, city, model, delta, rate), g in piv.groupby(["contamination", "city", "model", "delta", "rate_pct"]):
        col_d = metric + "_directional" if metric + "_directional" in piv.columns else metric + "_directional"
        sub = d[(d.contamination == cont) & (d.city == city) & (d.model == model) & (d.delta == delta) & (d.rate_pct == rate)]
        p = sub.pivot_table(index="draw", columns="arm", values=metric)
        m, lo, hi, pv = paired_contrast(p["directional"].to_numpy(), p["random"].to_numpy(), 2000, seed=3)
        out.append(dict(contamination=cont, city=city, model=model, delta=delta, rate_pct=rate, metric=metric, mean_dir=round(p["directional"].mean(), 3),
                        mean_rnd=round(p["random"].mean(), 3), contrast=round(m, 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3), wilcoxon_p=pv))
    return pd.DataFrame(out)
ct = pd.concat([contrast_table(m) for m in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k")], ignore_index=True)
for metric, g in ct.groupby("metric"):
    ct.loc[g.index, "bh_q"] = bh(np.nan_to_num(g["wilcoxon_p"].to_numpy(), nan=1.0))
ct.to_csv(os.path.join(HERE, "results", "contrasts_dir_vs_rnd.csv"), index=False)
# clustered vs independent (directional arm, per config)
ci_rows = []
for (city, model, delta, rate), g in piv.groupby(["city", "model", "delta", "rate_pct"]):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        p = d[(d.city == city) & (d.model == model) & (d.delta == delta) & (d.rate_pct == rate) & (d.arm == "directional")].pivot_table(index="draw", columns="contamination", values=metric)
        m, lo, hi, pv = paired_contrast(p["clustered"].to_numpy(), p["independent"].to_numpy(), 2000, seed=4)
        ci_rows.append(dict(city=city, model=model, delta=delta, rate_pct=rate, metric=metric, mean_clustered=round(p["clustered"].mean(), 3), mean_independent=round(p["independent"].mean(), 3),
                            contrast=round(m, 3), boot_lo=round(lo, 3), boot_hi=round(hi, 3), wilcoxon_p=pv))
ci = pd.DataFrame(ci_rows); ci.to_csv(os.path.join(HERE, "results", "contrasts_clustered_vs_independent.csv"), index=False)
# headline
h = {}
for cont in ("independent", "clustered"):
    for arm in ("directional", "random"):
        g = d[(d.contamination == cont) & (d.arm == arm) & (d.delta == 2.0) & (d.rate_pct == 10.0)]
        h["%s_%s_dir10" % (cont, arm)] = {"dropout": round(float(g.dropout_pct.mean()), 2), "budget": round(float(g.budget_shift_per_10k.mean()), 1),
                                           "popdrop": round(float(g.vuln_pop_dropped_per_100k.mean()), 1)}
cl10 = d[(d.contamination == "clustered") & (d.arm == "directional") & (d.delta == 2.0) & (d.rate_pct == 10.0)]
h["clustered_cluster_size_mean"] = round(float((cl10.n_poisoned / cl10.n_centers).mean()), 1); h["clustered_n_centers_mean"] = round(float(cl10.n_centers.mean()), 1)
# share of contrasts directional>random under clustered (delta=2, rate=10, dropout)
c10 = ct[(ct.metric == "dropout_pct") & (ct.delta == 2.0) & (ct.rate_pct == 10.0)]
h["dropout_dir_gt_rnd_counts"] = c10.groupby("contamination").apply(lambda g: int((g["contrast"] > 0).sum()), include_groups=False).to_dict()
h["dropout_contrasts_total"] = int(len(c10) / 2)
json.dump(h, open(os.path.join(HERE, "results", "headline.json"), "w"), indent=1, default=str)
print(json.dumps(h, indent=1, default=str))
print(summ[(summ.delta == 2.0) & (summ.rate_pct == 10.0) & (summ.metric == "dropout_pct")].round(2).to_string(index=False))
