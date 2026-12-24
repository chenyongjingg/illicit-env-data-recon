# -*- coding: utf-8 -*-
"""Summarise EXP-1 draws: means, 95% CI, paired directional-vs-random contrasts, heterogeneity tests."""
import os, json
import numpy as np, pandas as pd
from scipy.stats import wilcoxon, kruskal
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "results")
d = pd.read_csv(os.path.join(OUT, "draws.csv"))
metrics = ["dropout_pct", "jaccard", "spearman_rho", "bias_vulnerable_c", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]
def ci(x):
    x = np.asarray(x, float); m = x.mean(); se = x.std(ddof=1)/np.sqrt(len(x)) if len(x) > 1 else np.nan
    return m, m - 1.96*se, m + 1.96*se
rows = []
for (city, model, arm, rate), g in d.groupby(["city", "model", "arm", "rate_pct"]):
    r = dict(city=city, model=model, arm=arm, rate_pct=rate, n_draws=len(g))
    for m in metrics:
        mean, lo, hi = ci(g[m]); r[m+"_mean"] = round(mean, 3); r[m+"_lo"] = round(lo, 3); r[m+"_hi"] = round(hi, 3)
    rows.append(r)
summ = pd.DataFrame(rows).sort_values(["arm", "rate_pct", "city", "model"])
summ.to_csv(os.path.join(OUT, "summary_by_config.csv"), index=False)
# paired contrasts directional vs random and directional vs threshold, by (city, model, rate)
piv = d.pivot_table(index=["city", "model", "rate_pct", "draw"], columns="arm", values=metrics).reset_index()
piv.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in piv.columns]
pairs = []
for (city, model, rate), g in piv.groupby(["city", "model", "rate_pct"]):
    for other in ["random", "threshold"]:
        for m in metrics:
            if m + "_directional" not in g or m + "_" + other not in g: continue
            a = g[m + "_directional"].to_numpy(); b = g[m + "_" + other].to_numpy(); diff = a - b
            mean, lo, hi = ci(diff)
            try: p = float(wilcoxon(diff).pvalue)
            except Exception: p = float("nan")
            pairs.append(dict(city=city, model=model, rate_pct=rate, comparison="directional_minus_" + other, metric=m,
                              mean_directional=round(float(a.mean()), 3), mean_other=round(float(b.mean()), 3),
                              contrast_mean=round(mean, 3), contrast_lo=round(lo, 3), contrast_hi=round(hi, 3), wilcoxon_p=p))
pairs = pd.DataFrame(pairs); pairs.to_csv(os.path.join(OUT, "paired_contrasts.csv"), index=False)
# headline pooled across cities and models at each rate
head = {}
for rate, g in d.groupby("rate_pct"):
    head[str(int(rate))] = {}
    for arm in ["directional", "random", "threshold"]:
        gg = g[g["arm"] == arm]
        if len(gg) == 0: continue
        head[str(int(rate))][arm] = {m: {"mean": round(float(gg[m].mean()), 3), "p2.5": round(float(gg[m].quantile(.025)), 3),
                                          "p97.5": round(float(gg[m].quantile(.975)), 3)} for m in metrics}
# heterogeneity at 10% directional
g10 = d[(d["rate_pct"] == 10.0) & (d["arm"] == "directional")]
het = {}
for dim, col in [("city", "city"), ("model", "model")]:
    groups = [gg["dropout_pct"].to_numpy() for _, gg in g10.groupby(col)]
    try: stat, p = kruskal(*groups)
    except Exception: stat, p = float("nan"), float("nan")
    het[dim] = {"H": round(float(stat), 3), "p": float(p)}
# archive reproduction check: Nanjing RF directional 10% dropout vs archived conditions file
arch = pd.read_csv(os.path.join(os.path.dirname(HERE), "_archive_sciencedb", "nanjing", "results", "cities", "nanjing", "conditions.csv"))
archv = arch[(arch["condition"] == "directional") & (arch["contamination_pct"] == 10.0)]["dropout_pct"].iloc[0] if len(arch) else None
ours = d[(d["city"]=="nanjing") & (d["model"]=="rf") & (d["arm"]=="directional") & (d["rate_pct"]==10.0)]["dropout_pct"].mean()
out = {"headline_by_rate": head, "heterogeneity_directional_10pct": het,
       "archive_check": {"archive_nanjing_rf_dir10_dropout_pct": float(archv) if archv is not None else None, "our_nanjing_rf_dir10_dropout_pct": round(float(ours), 3)},
       "n_draws_per_config": int(d.groupby(["city","model","arm","rate_pct"]).size().min())}
json.dump(out, open(os.path.join(OUT, "headline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1)[:3500])
