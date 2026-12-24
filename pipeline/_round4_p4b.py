# -*- coding: utf-8 -*-
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 # abstract trims
 ("—produced by regulated firms and contractors. From 53 coded public records, we document fees and illegal gains recorded for falsified compliance records:",
  "—produced by regulated firms. From 53 coded public records we document fees and illegal gains recorded for falsified compliance records:"),
 ("with a modular supply chain (a Shenzhen testing company reused one OBD code across nearly 2,000 reports).",
  "with a modular supply chain (Shenzhen: one reused OBD code across nearly 2,000 reports)."),
 ("out-of-fold in 9 of 9 city–model configurations (pooled difference 40.6 percentage points, 95% CI 30.6–50.5; I² = 99.9%; 95% prediction interval 3.7–77.4).",
  "out-of-fold in 9 of 9 city–model configurations (pooled difference 40.6 percentage points, 95% CI 30.6–50.5; I² = 99.9%; prediction interval 3.7–77.4)."),
 ("net recovery is positive at assumed costs of ¥50–200 per record and near zero at ¥500.",
  "net recovery is positive at assumed costs of ¥50–200 per record, near zero at ¥500."),
 # P10: drop configuration-level average clause (values remain in ED Table 17; V-check)
 (" (Extended Data Table 17); configuration-level differences averaged {{oof_diff}} percentage points (95% CI {{oof_diff_lo}}–{{oof_diff_hi}}). The in-sample design (EXP-1)",
  " (Extended Data Table 17). The in-sample design (EXP-1)"),
 # P14 trims
 ("Connecting audit to misallocation (EXP-15) gives a feasibility boundary under explicit cost assumptions (¥50, ¥200 or ¥500 per re-measured record; not observed fees; population-weighted misallocation ¥1,575 per ¥10,000).",
  "Connecting audit to misallocation (EXP-15; assumed costs ¥50, ¥200 or ¥500 per re-measured record, not observed fees; misallocation ¥1,575 per ¥10,000) gives a feasibility boundary."),
 ("Net recovery is therefore favourable only in the lower part of the assumed cost range, and these figures are not estimates of an operating net benefit.",
  "Net recovery is thus favourable only in the lower part of the assumed cost range, and these are not estimates of operating net benefit."),
 # P11 trims
 ("**Sensitivity to evaluation design, spatial dependence, contamination geometry, shift size, targeting and allocation rules.**",
  "**Sensitivity to evaluation design, spatial dependence, geometry, shift size, targeting and allocation rules.**"),
 ("(EXP-7; 216 paired contrasts at 150 trees)", "(EXP-7; 216 paired contrasts, 150 trees)"),
 ("is the pooled estimate reported above (τ² = {{e16_tau2}}; Extended Data Table 16).", "is the pooled estimate above (τ² = {{e16_tau2}}; Extended Data Table 16)."),
 # P12, P13, P18, P19, P21, P22, P3, P9, P2 trims
 ("(4-km radius; mean {{e14_cluster_size}} cells in {{e14_ncenters}} clusters per draw)", "(4-km radius; {{e14_cluster_size}} cells in {{e14_ncenters}} clusters per draw)"),
 ("Using the same draws, a uniform per-cell rule gave", "A uniform per-cell rule gave"),
 ("Interpretive fields (transaction role, chain tier, actor type and the four mechanism scores, read as division of labour, learning through repeat offending, demand and institutional lag) are exploratory and are not used as evidence in the main results {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}.",
  "Interpretive fields (transaction role, chain tier, actor type and four mechanism scores) are exploratory and are not used as evidence in the main results {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}."),
 ("The asymmetry survives out-of-fold evaluation, spatial-block validation, removal of coordinate features, a spatial-error model, clustered poisoning and a sweep of shifts and rates;",
  "The asymmetry survives spatial-block validation, removal of coordinate features, a spatial-error model, clustered poisoning and a sweep of shifts and rates;"),
 ("(1) Verification as a condition of use: labels near the compliance boundary should be independently re-measured before entering allocation models.",
  "(1) Verification as a condition of use: labels near the compliance boundary should be re-measured before entering allocation models."),
 ("two public Telegram channels (two further candidates empty), two darknet-intelligence reports", "two public Telegram channels, two darknet-intelligence reports"),
 ("the Xi'an amount is refined from an official news article; no legitimate-fee counterfactual is available, so the illicit premium is unobserved.",
  "the Xi'an amount is refined from a news article; no legitimate-fee counterfactual exists, so the illicit premium is unobserved."),
 ("the random arm lowers the same number of randomly chosen cells.", "the random arm lowers the same number of random cells."),
 ("Fourth, a residual-risk audit is evaluated as a computable countermeasure with explicit cost assumptions,", "Fourth, a residual-risk audit is evaluated as a computable countermeasure with explicit costs,"),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("p4b applied")
