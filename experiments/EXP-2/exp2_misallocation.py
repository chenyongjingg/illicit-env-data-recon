# -*- coding: utf-8 -*-
"""EXP-2: welfare/allocation consequences from EXP-1 draws.

Uniform budget across top-decile cells (assumption stated): the budget share reaching vulnerable
cells under clean vs contaminated ranking; budget redirected away from vulnerable cells per
10,000 RMB; vulnerable residents dropped from the priority list per 100,000 residents.
Groups compared: directional vs random (paired by draw), rate gradient, city and model heterogeneity.
"""
import os, json
import numpy as np, pandas as pd
from scipy.stats import wilcoxon, kruskal
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "experiments", "EXP-1", "results", "draws.csv")
OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)

def ci(x):
    x = np.asarray(x, float); m = x.mean()
    if len(x) < 2: return m, np.nan, np.nan
    se = x.std(ddof=1) / np.sqrt(len(x)); return m, m - 1.96 * se, m + 1.96 * se

def main():
    d = pd.read_csv(SRC)
    d = d[d["arm"].isin(["directional", "random", "threshold"])]
    metrics = ["dropout_pct", "jaccard", "spearman_rho", "bias_vulnerable_c", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]
    rows = []
    for (city, model, arm, rate), g in d.groupby(["city", "model", "arm", "rate_pct"]):
        r = dict(city=city, model=model, arm=arm, rate_pct=rate, n_draws=len(g))
        for m in metrics:
            mean, lo, hi = ci(g[m]); r[m + "_mean"] = round(mean, 3); r[m + "_lo"] = round(lo, 3); r[m + "_hi"] = round(hi, 3)
        rows.append(r)
    summ = pd.DataFrame(rows); summ.to_csv(os.path.join(OUT, "exp2_summary_by_config.csv"), index=False)

    # paired directional vs random (same city, model, rate, draw)
    key = ["city", "model", "rate_pct", "draw"]
    piv = d.pivot_table(index=key, columns="arm", values=metrics).reset_index()
    piv.columns = ["_".join([c for c in col if c]) if isinstance(col, tuple) else col for col in piv.columns]
    pair_rows = []
    for (city, model, rate), g in piv.groupby(["city", "model", "rate_pct"]):
        for m in metrics:
            a = g[m + "_directional"].to_numpy(); b = g[m + "_random"].to_numpy()
            diff = a - b; mean, lo, hi = ci(diff)
            try: p = float(wilcoxon(diff).pvalue)
            except Exception: p = np.nan
            pair_rows.append(dict(city=city, model=model, rate_pct=rate, metric=m, mean_abs=round(a.mean(), 3),
                                  contrast_mean=round(mean, 3), contrast_lo=round(lo, 3), contrast_hi=round(hi, 3), wilcoxon_p=p))
    pairs = pd.DataFrame(pair_rows); pairs.to_csv(os.path.join(OUT, "exp2_paired_contrasts.csv"), index=False)

    # headline pooled at 10% across city x model
    d10 = d[(d["rate_pct"] == 10.0)]
    head = {}
    for arm in ["directional", "random", "threshold"]:
        g = d10[d10["arm"] == arm]
        head[arm] = {m: {"mean": round(float(g[m].mean()), 3), "median": round(float(g[m].median()), 3),
                         "lo": round(float(g[m].quantile(.025)), 3), "hi": round(float(g[m].quantile(.975)), 3)} for m in metrics}
    # dose-response: pooled directional by rate
    dose = {}
    for rate, g in d[d["arm"] == "directional"].groupby("rate_pct"):
        dose[str(rate)] = {m: round(float(g[m].mean()), 3) for m in ["dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]}
    # heterogeneity tests (directional at 10%): Kruskal-Wallis across cities and across models
    het = {}
    g = d10[d10["arm"] == "directional"]
    for dim, col in [("city", "city"), ("model", "model")]:
        groups = [gg["dropout_pct"].to_numpy() for _, gg in g.groupby(col)]
        try: stat, p = kruskal(*groups)
        except Exception: stat, p = np.nan, np.nan
        het[dim] = {"H": round(float(stat), 3), "p": float(p)}
    out = {"headline_10pct_pooled": head, "dose_response_directional": dose, "heterogeneity_directional_10pct": het,
           "assumption": "Uniform per-cell budget across the top-decile priority list; vulnerable = pop >= 70th pct and NDVI <= median; priority = predicted LST."}
    json.dump(out, open(os.path.join(OUT, "exp2_headline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
