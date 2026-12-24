# -*- coding: utf-8 -*-
"""EXP-16: variance decomposition of the EXP-7 parameter grid + random-effects pooled estimate and prediction interval."""
import os, sys, json
import numpy as np, pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)
d = pd.read_csv(os.path.join(ROOT, "experiments/EXP-7/results/draws.csv"))
# config-level means for directional arm (216 configs)
cfg = d[d.arm == "directional"].groupby(["city", "model", "delta", "rate_pct"]).agg(
    dropout=("dropout_pct", "mean"), budget=("budget_shift_per_10k", "mean"), popdrop=("vuln_pop_dropped_per_100k", "mean"),
    within_sd=("dropout_pct", "std")).reset_index()
# variance decomposition (type-II SS, additive model on config means)
dec = {}
for outcome in ("dropout", "budget", "popdrop"):
    m = smf.ols("%s ~ C(city) + C(model) + C(delta) + C(rate_pct)" % outcome, data=cfg).fit()
    a = anova_lm(m, typ=2)
    ss_tot = ((cfg[outcome] - cfg[outcome].mean()) ** 2).sum()
    dec[outcome] = {k.strip(): {"SS": round(float(a.loc[k, "sum_sq"]), 2), "eta2": round(float(a.loc[k, "sum_sq"] / ss_tot), 3),
                                "p": float(a.loc[k, "PR(>F)"])} for k in a.index if k != "Residual"}
    dec[outcome]["Residual"] = {"SS": round(float(a.loc["Residual", "sum_sq"]), 2), "eta2": round(float(a.loc["Residual", "sum_sq"] / ss_tot), 3)}
    dec[outcome]["model_R2"] = round(float(m.rsquared), 3)
# within-config draw variation relative to total draw-level variance (directional arm)
dird = d[d.arm == "directional"]
tot_var = float(dird["dropout_pct"].var(ddof=1)); within_var = float(dird.groupby(["city", "model", "delta", "rate_pct"])["dropout_pct"].var(ddof=1).mean())
dec["draw_variance_share_within_config"] = round(within_var / tot_var, 3)

# random-effects meta-analysis (DerSimonian-Laird) on paired contrasts for each (delta, rate)
piv = d.pivot_table(index=["city", "model", "delta", "rate_pct", "draw"], columns="arm", values="dropout_pct").reset_index()
piv["diff"] = piv["directional"] - piv["random"]
met = []
def dl(effects, variances):
    effects = np.asarray(effects, float); variances = np.asarray(variances, float)
    w = 1 / variances; fe = (w * effects).sum() / w.sum()
    Q = (w * (effects - fe) ** 2).sum(); k = len(effects); df = k - 1
    C = w.sum() - (w ** 2).sum() / w.sum(); tau2 = max(0.0, (Q - df) / C) if C > 0 else 0.0
    ws = 1 / (variances + tau2); mu = (ws * effects).sum() / ws.sum(); se = np.sqrt(1 / ws.sum())
    from scipy.stats import t as tdist, norm
    ci = (mu - 1.96 * se, mu + 1.96 * se)
    tcrit = tdist.ppf(0.975, max(df, 1)); pi = (mu - tcrit * np.sqrt(tau2 + se ** 2), mu + tcrit * np.sqrt(tau2 + se ** 2))
    I2 = max(0.0, (Q - df) / Q) * 100 if Q > 0 else 0.0
    return dict(k=k, pooled=float(mu), se=float(se), ci_lo=float(ci[0]), ci_hi=float(ci[1]), tau2=float(tau2), I2=float(I2),
                pi_lo=float(pi[0]), pi_hi=float(pi[1]), Q=float(Q), p_Q=float(1 - __import__("scipy.stats").stats.chi2.cdf(Q, df)))
for (delta, rate), g in piv.groupby(["delta", "rate_pct"]):
    eff = g.groupby(["city", "model"])["diff"].agg(["mean", "var", "count"]).reset_index()
    variances = np.maximum((eff["var"] / eff["count"]).to_numpy(), 1e-6); effects = eff["mean"].to_numpy()
    r = dl(effects, variances); r.update({"delta": delta, "rate_pct": rate}); met.append(r)
meta = pd.DataFrame(met).sort_values(["delta", "rate_pct"]); meta.to_csv(os.path.join(OUT, "meta_analysis_paired_contrasts.csv"), index=False)
main = meta[(meta.delta == 2.0) & (meta.rate_pct == 10.0)].iloc[0].to_dict()
# per-config effects at delta=2, rate=10
g = piv[(piv.delta == 2.0) & (piv.rate_pct == 10.0)]
cfg10 = g.groupby(["city", "model"]).agg(mean_dir=("directional", "mean"), mean_rnd=("random", "mean"), diff_mean=("diff", "mean"), diff_sd=("diff", "std"), n=("diff", "size")).reset_index()
cfg10["diff_se"] = cfg10["diff_sd"] / np.sqrt(cfg10["n"]); cfg10.to_csv(os.path.join(OUT, "config_effects_delta2_rate10.csv"), index=False)
# ties (zero contrast) in the 216 configs
cfg3 = piv.groupby(["city", "model", "delta", "rate_pct"])["diff"].agg(["mean", "std"]).reset_index()
ties = cfg3[cfg3["mean"].abs() < 1e-12].copy(); ties.to_csv(os.path.join(OUT, "tie_configs.csv"), index=False)
out = {"variance_decomposition": dec, "meta_main_delta2_rate10": main,
       "ties": {"n": int(len(ties)), "by_city_model": ties.groupby(["city", "model"]).size().reset_index(name="n").to_dict("records")},
       "meta_all": meta.round(3).to_dict("records")}
json.dump(out, open(os.path.join(OUT, "headline.json"), "w"), indent=1, default=str)
print("model_R2:", {o: dec[o]["model_R2"] for o in ("dropout", "budget", "popdrop")}, "| within-config draw variance share:", dec["draw_variance_share_within_config"])
for o in ("dropout", "budget", "popdrop"):
    print(o, {k: (v["eta2"] if isinstance(v, dict) and "eta2" in v else v) for k, v in dec[o].items()})
print("pooled (delta=2, rate=10%):", {k: round(main[k], 3) for k in ("pooled", "se", "ci_lo", "ci_hi", "tau2", "I2", "pi_lo", "pi_hi")})
print("ties:", len(ties)); print(ties.to_string(index=False))
