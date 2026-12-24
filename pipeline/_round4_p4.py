# -*- coding: utf-8 -*-
"""Round 4 Phase 4 edits: direction-consistency-first reporting; EXP-15 feasibility boundary; derived-data documentation; ScienceDB access state."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"

# ---------------- main template ----------------
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()

# 1. Abstract (final)
old_ab = s.split("## Abstract\n\n")[1].split("\n\n## Introduction")[0]
new_ab = ("Climate-adaptation funds are allocated through environmental records—monitoring reports, certificates and carbon accounts—produced by regulated firms and contractors. "
 "From 53 coded public records, we document fees and illegal gains recorded for falsified compliance records: ¥170–¥18,576 per report in the price layer and ¥30–¥6,430 in the proceeds layer, "
 "with a modular supply chain (a Shenzhen testing company reused one OBD code across nearly 2,000 reports). "
 "In simulation-based experiments on Landsat 8 and GHSL data (3 cities, 3 model classes, 30 draws), directional \"compliance-pass\" contamination of 10% of training labels removed vulnerable cells from a top-decile priority list out-of-fold in 9 of 9 city–model configurations "
 "(pooled difference 40.6 percentage points, 95% CI 30.6–50.5; I² = 99.9%; 95% prediction interval 3.7–77.4). "
 "A residual-risk audit detected 32.9% of poisoned records at 10% coverage versus 8.0% for random audit; net recovery is positive at assumed costs of ¥50–200 per record and near zero at ¥500. "
 "Two same-day snapshots found no evidence of an environmental training-data market in accessible channels.")
assert s.count(old_ab) == 1
s = s.replace(old_ab, new_ab)

# 2. Results main-result paragraph: direction consistency first, pooled effect, heterogeneity
old10 = s.split("\n")[[i for i, l in enumerate(s.split("\n")) if l.startswith("At 10% contamination, the out-of-fold directional arm removed")][0]]
new10 = ("At 10% contamination, the out-of-fold directional arm removed more vulnerable cells than random contamination in {{oof_npos}} of 9 city–model configurations; the pooled random-effects difference was {{e16_pool}} pp (95% CI {{e16_ci_lo}}–{{e16_ci_hi}}), with high between-configuration heterogeneity (I² = {{e16_I2}}%; 95% prediction interval {{e16_pi_lo}}–{{e16_pi_hi}} pp), so the magnitude is setting-dependent (Fig. 3; Extended Data Table 16). "
 "Across the nine configurations, the directional arm removed {{oof_drop10}}% (95% CI {{oof_drop10_lo}}–{{oof_drop10_hi}}; cluster bootstrap over configurations) of vulnerable cells that were in the clean-label top-decile priority list, against {{oof_rdrop10}}% under random contamination and {{oof_tdrop10}}% under the threshold rule (Extended Data Table 17); configuration-level differences averaged {{oof_diff}} percentage points (95% CI {{oof_diff_lo}}–{{oof_diff_hi}}). "
 "The in-sample design (EXP-1) gave {{drop10}}% against {{rdrop10}}% ({{drdiff}} pp; Extended Data Table 5). "
 "At matched dose, lowering the same number of non-vulnerable cells removed {{e22_nonvuln}}% of vulnerable cells, and contaminating the same number of vulnerable cells with random sign removed {{e22_randsign}}%, against {{e22_dir}}% for the directional arm (directional minus random-sign {{e22_diff_rs}} pp; 9 of 9 configurations; Extended Data Table 18). "
 "Direction matters at matched vulnerable-cell dose; targeting the vulnerable set accounts for most of the gap between the directional and the all-cell random arm.")
assert s.count(old10) == 1; s = s.replace(old10, new10)

# 3. sensitivity paragraph: pooling sentence now points back (heterogeneity already in main result)
old_pool = "Random-effects pooling of the nine city–model contrasts at δ = 2 °C and 10% gave {{e16_pool}} pp (95% CI {{e16_ci_lo}}–{{e16_ci_hi}}; τ² = {{e16_tau2}}; I² = {{e16_I2}}%; 95% prediction interval {{e16_pi_lo}}–{{e16_pi_hi}}): sign stable, magnitude setting-dependent."
new_pool = "The nine-contrast random-effects model at δ = 2 °C and 10% is the pooled estimate reported above (τ² = {{e16_tau2}}; Extended Data Table 16)."
assert s.count(old_pool) == 1; s = s.replace(old_pool, new_pool)

# 4. EXP-15 Results sentence: feasibility boundary with three cost tiers
_i15 = s.find("Connecting audit to misallocation (EXP-15)"); _j15 = s.find("(Fig. 7; Extended Data Table 15).", _i15) + len("(Fig. 7; Extended Data Table 15).")
old15 = s[_i15:_j15]
new15 = ("Connecting audit to misallocation (EXP-15) gives a feasibility boundary under explicit cost assumptions (¥50, ¥200 or ¥500 per re-measured record; not observed fees; population-weighted misallocation ¥1,575 per ¥10,000). "
 "At 10% coverage, a residual-score audit recovers ¥508 per ¥10,000 of programme budget against ¥132 for random audit, so net recovery is +¥458, +¥308 and +¥8 per ¥10,000 at ¥50, ¥200 and ¥500 per record, and the best fixed coverage at ¥500 yields no gain (Fig. 7; Extended Data Table 15). "
 "Net recovery is therefore favourable only in the lower part of the assumed cost range, and these figures are not estimates of an operating net benefit.")
assert s.count(old15) == 1; s = s.replace(old15, new15)

# 5. Discussion P2: drop redundant closing sentence (sign/magnitude already stated)
old_d = " The compliance layer is therefore a plausible, not an observed, entry point for integrity failure in adaptation models."
assert s.count(old_d) == 1; s = s.replace(old_d, "")

# 6. Discussion policy (2): feasibility boundary wording
old_p2 = "(2) The cost-recovery arithmetic is favourable only for targeted audit at moderate unit costs: at ¥200 per re-measured record, residual-score audit nets about ¥308 per ¥10,000 of programme budget at 10% coverage and random audit −¥68; at ¥500 the net benefit is near zero (Fig. 7). These figures are assumption-based and require real audit-cost data."
new_p2 = "(2) Cost–recovery is favourable only for targeted audit at low to moderate assumed costs: at 10% coverage, residual-score audit nets +¥458, +¥308 or +¥8 per ¥10,000 of programme budget at ¥50, ¥200 or ¥500 per re-measured record, against −¥50, −¥68 or −¥368 for random audit; these scenarios require real audit-cost data (Fig. 7)."
assert s.count(old_p2) == 1; s = s.replace(old_p2, new_p2)

# 7. Limitations (b) shorten; (g) add GHS-POP model-based estimate
old_b = "The fields used in the main results are source-verbatim—record identifiers, source type, URL, amounts, quantities, dates, penalties and documented conduct—and each reported case number is anchored to the quoted span of its stored snapshot (Methods); the interpretive fields (transaction role, chain tier, actor type and mechanism scores) are exploratory and are not used as evidence in the main results."
new_b = "The fields used in the main results are source-verbatim—identifiers, source type, URL, amounts, quantities, dates, penalties and documented conduct—and each reported case number is anchored to its snapshot quote (Methods); interpretive fields (transaction role, chain tier, actor type, mechanism scores) are exploratory and not used as evidence in the main results."
assert s.count(old_b) == 1; s = s.replace(old_b, new_b)
old_g = "(g) The mapping from a falsified certificate or report to a 1-km training label is assumed; the audit model uses σ = 0.5 °C and τ = 1.5 °C; the cost–recovery analysis relies on assumed audit costs (¥50–¥500 per record), a ¥10,000-per-cell budget normalisation and linearity in contamination rate."
new_g = "(g) Population and built-up surfaces are GHSL R2023A epoch-2020 model-based estimates (GHS-POP disaggregates census counts), not direct counts; the mapping from a falsified certificate or report to a 1-km training label is assumed; the audit model uses σ = 0.5 °C and τ = 1.5 °C; cost–recovery relies on assumed audit costs (¥50–¥500 per record), a ¥10,000-per-cell budget and linearity in contamination rate."
assert s.count(old_g) == 1; s = s.replace(old_g, new_g)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---------------- Methods ----------------
p = ROOT + r"\manuscript_ns\methods_template.md"
s = io.open(p, encoding="utf-8").read()
old_data = s.split("\n")[[i for i, l in enumerate(s.split("\n")) if l.startswith("**Data.** Cell-level tables for Nanjing")][0]]
new_data = ("**Data.** Cell-level tables for Nanjing, Beijing and Shanghai come from the archived Science Data Bank release (`10.57760/sciencedb.01dcm`; registered in DataCite on 9 December 2026, access currently recorded as restricted). Each city is a 1-km grid in UTM (zone 50N for Nanjing and Beijing, 51N for Shanghai) built from one Landsat 8 Collection 2 Level-2 scene: `LC08_L2SP_120038_20210801_02_T1` (Nanjing, 1 August 2021), `LC08_L2SP_123032_20210502_02_T1` (Beijing, 2 May 2021) and `LC08_L2SP_118038_20210429_02_T1` (Shanghai, 29 April 2021). "
 "Land-surface temperature (ST_B10; DN × 0.00341802 + 149.0, converted to °C), red and near-infrared reflectance (SR_B4/SR_B5; DN × 2.75 × 10⁻⁵ − 0.2), population density and built-up fraction (GHSL R2023A, 30 arc-seconds: GHS-POP and GHS-BUILT-S, epoch 2020 — the E2020 products; the 2025 and 2030 epochs in the same release are projections and were not used) were reprojected to the 1-km grid by average resampling, as was the QA_PIXEL cloud/shadow flag fraction. "
 "Cells were retained when LST, NDVI and population were present, cloud fraction ≤ 0.10 and built-up fraction ≥ 0.05: 727 cells (Nanjing), 1,379 (Beijing) and 1,596 (Shanghai). A cell is vulnerable if population is at or above the 70th percentile and NDVI at or below the median (162, 288 and 304 vulnerable cells). Planting priority is predicted LST. The derivation is documented in `data/derived_data_README.md`.")
assert s.count(old_data) == 1; s = s.replace(old_data, new_data)

old_av = "The archived cell-level tables were released in ScienceDB record `10.57760/sciencedb.01dcm`."
new_av = "The archived cell-level tables are deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`; registered in DataCite on 9 December 2026); the record is currently marked restricted access, so public download depends on the depositor opening access (see `HUMAN_TASKS.md`)."
assert s.count(old_av) == 1; s = s.replace(old_av, new_av)

old_a15 = s.split("\n")[[i for i, l in enumerate(s.split("\n")) if l.startswith("Assumptions (explicit, not empirically observed audit fees)")][0]]
new_a15 = ("Assumptions (explicit, not empirically observed audit fees): programme budget = ¥10,000 per priority (top-decile) cell; auditing a fraction f of all records costs 10fc per ¥10,000 of budget at cost c ∈ {¥50, ¥200, ¥500} per re-measured record; detected poisoned records are corrected, residual contamination is r(1 − TPR), and misallocation scales linearly with the contamination rate (checked against EXP-7: R² = 0.997). "
 "Recovered misallocation per ¥10,000 of budget = M10 × TPR, with M10 the population-weighted directional misallocation at 10% contamination (¥1,575). Net recovery = recovered − audit cost; recovered per ¥10,000 of audit budget = recovered / cost × 10,000. TPR is taken from the EXP-14 detection draws (90 city × draw units, 2,000-resample bootstrap). "
 "The analysis defines a feasibility boundary across the three cost tiers (Extended Data Table 15C): it is a set of scenarios under assumed costs, not an estimate of operating net benefit.")
assert s.count(old_a15) == 1; s = s.replace(old_a15, new_a15)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("phase4 template/methods edits applied")
