# -*- coding: utf-8 -*-
"""Round 5 Phase 4: main-text compression (sensitivity paragraph details to ED; audit paragraph; Limitations merged to six items);
EXP-26 replaces in-sample EXP-22 in the primary matched-dose statement."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"; s = io.open(p, encoding="utf-8").read()
L = s.split("\n")
def line_starting(prefix):
    idx = [i for i, l in enumerate(L) if l.startswith(prefix)]; assert len(idx) == 1, (prefix, len(idx)); return idx[0]

# ---- P10: EXP-26 (out-of-fold dose-matched controls) replaces the in-sample EXP-22 statement ----
i = line_starting("At 10% contamination, the out-of-fold directional arm removed")
L[i] = ("At 10% contamination, the out-of-fold directional arm removed more vulnerable cells than random contamination in {{oof_npos}} of 9 city–model configurations; the pooled random-effects difference was {{e16_pool}} pp (95% CI {{e16_ci_lo}}–{{e16_ci_hi}}), with high between-configuration heterogeneity (I² = {{e16_I2}}%; 95% prediction interval {{e16_pi_lo}}–{{e16_pi_hi}} pp), so the magnitude is setting-dependent (Fig. 3; Extended Data Table 16). "
 "Across the nine configurations, the directional arm removed {{oof_drop10}}% (95% CI {{oof_drop10_lo}}–{{oof_drop10_hi}}; bootstrap over configurations) of vulnerable cells that were in the clean-label top-decile priority list, against {{oof_rdrop10}}% under random contamination and {{oof_tdrop10}}% under the threshold rule (Extended Data Table 17). "
 "The in-sample design (EXP-1) gave {{drop10}}% against {{rdrop10}}% ({{drdiff}} pp; Extended Data Table 5). "
 "At matched dose, out-of-fold lowering of the same number of non-vulnerable cells removed {{e26_nonvuln}}% of vulnerable cells, and random-sign contamination of the same number of vulnerable cells removed {{e26_randsign}}%, against {{e26_dir}}% for the directional arm (directional minus random-sign {{e26_diff_rs}} pp, 95% CI {{e26_diff_rs_lo}}–{{e26_diff_rs_hi}}; 9 of 9 configurations; Extended Data Table 25; in-sample counterparts in Extended Data Table 18 gave {{e22_dir}}%, {{e22_randsign}}% and {{e22_nonvuln}}%). "
 "A majority-vote ensemble of the three model classes gave directional dropout of 62.4% against 12.1% for random contamination (contrast 50.3 pp, 95% CI 46.0–54.3; positive in 90 of 90 city–draw units; in-sample; Extended Data Table 24). "
 "Direction matters at matched dose; targeting the vulnerable set accounts for most of the gap between directional and all-cell random arms.")

# ---- P11: sensitivity paragraph compressed: details to Extended Data, one sentence per robustness check ----
i = line_starting("**Sensitivity to evaluation design, spatial dependence, geometry, shift size, targeting and allocation rules.**")
L[i] = ("**Sensitivity to evaluation design, spatial dependence, geometry, shift size, targeting and allocation rules.** Surface temperature is strongly autocorrelated (Moran's I {{moran_nj}}, {{moran_bj}}, {{moran_sh}}). "
 "Under spatial-block cross-validation the asymmetry persists across the three model classes, with and without coordinate features and with a spatial-error model (21 of 21 model–city contrasts positive; Extended Data Table 9); larger blocks (10 and 20 km) and training–test buffers of 2.5–5 km leave the directional–random contrast positive (Extended Data Table 26). "
 "Sweeping shift (0.5–3 °C) and rate (1–20%) gave {{exp7_npos}} positive contrasts, {{exp7_nonpos}} exact ties (all ridge) and none reversed (Extended Data Table 11); contamination rate explained 46% of dropout variance and within-configuration draw variance was 3% of the total (Extended Data Table 16). "
 "An archived four-date Landsat 8 check and two Landsat 9 scenes reproduced the Nanjing cell-level pattern (Extended Data Tables 22 and 23).")

# ---- audit paragraph compressed ----
i = line_starting("Audit re-measurement is precise but low-yield at random locations")
L[i] = ("Audit re-measurement is precise but low-yield at random locations: at 10% coverage, random audit detected {{exp8_rand_tpr10}}% (PPV {{exp8_rand_ppv10}}%). "
 "A residual risk score raised detection to {{exp8_resid_tpr10}}% (PPV {{exp8_resid_ppv10}}%) and cut audits per poisoned cell caught from {{exp8_rand_audits}} to {{exp8_resid_audits}} (paired difference {{e23_diff_res}} pp, 95% CI {{e23_diff_res_lo}}–{{e23_diff_res_hi}}; Extended Data Table 19). "
 "Under clustered contamination the residual score remained best but its yield fell ({{e14d_res_clu}}% against {{e14d_rand_clu}}%); the residual-screen AUC was {{e14d_auc_clu}} versus {{e14d_auc_ind}} when independent (Fig. 4; Extended Data Table 14). "
 "Connecting audit to misallocation (EXP-15; assumed costs ¥50–¥500 per re-measured record, not observed fees; misallocation ¥1,575 per ¥10,000) gives a feasibility boundary: at 10% coverage a residual-score audit recovers ¥508 per ¥10,000 of programme budget against ¥132 for random audit, so net recovery is +¥458, +¥308 and +¥8 at ¥50, ¥200 and ¥500 per record, favourable only in the lower part of the assumed cost range (Fig. 5; Extended Data Table 15).")

# ---- Limitations: eight items merged into six ----
i = line_starting("(a) The absence of an observed training-data market")
L[i] = (
 "(a) The absence of an observed training-data market is not evidence of absence: our search covered 15 queries to one public darknet index in two same-day snapshots (identical match counts; mean top-10 overlap {{e18_overlap}}/10), eight additional query variants, two Telegram channels and non-machine-readable e-commerce pages, while Chinese judgment texts, indictments and systematic administrative-credit search were inaccessible. Retrieval is a single-day snapshot (24 December 2026), the case expansion is targeted rather than exhaustive, and the longitudinal cohort has one baseline observation; no trend claim is supported.\n\n"
 "(b) Coding was performed by language-model coders without human coders. The fields used in the main results are source-verbatim—identifiers, source type, URL, amounts, quantities, dates, penalties and documented conduct—and each reported case number is anchored to its snapshot quote (Methods); interpretive fields (transaction role, chain tier, actor type, mechanism scores) are exploratory and not used as evidence in the main results. Cross-model-family replication was not possible without external API access.\n\n"
 "(c) The 53 records are an enforcement-selected, non-systematic sample from one jurisdiction, 11 of them market-index, Telegram, academic or non-China records; Chinese records are called falsified only where a regulator, procuratorate or court made a finding, and administrative findings are not criminal convictions. Derived unit prices divide reported totals by quantities that are sometimes rounded (Shenzhen \"nearly 2,000\") or lower bounds (Xiamen bank receipts; Pudong \"1,000+\"), the Xi'an amount is refined from a news article, and no legitimate-fee counterfactual exists, so the illicit premium is unobserved.\n\n"
 "(d) The experiments are simulation-based: judicial records do not report magnitudes; a 2 °C shift is the primary assumption (swept 0.5–3 °C); the directional arm assumes knowledge of the vulnerable set (relaxed to proxies in EXP-9); and contamination acts on training labels only (covariate contamination in EXP-9). In a validation-fold contamination check (EXP-27), corrupting validation rather than training labels changed apparent validation error and, in some units, model selection, with limited effect on top-decile lists (Extended Data Table 27). EXP-1 is an in-sample sensitivity alongside the out-of-fold primary analysis (EXP-21); EXP-7 used 150 trees versus 200–300, so magnitudes are not strictly comparable across experiments.\n\n"
 "(e) Spatial autocorrelation is strong (Moran's I 0.42–0.55) and the 5-km blocks were shorter than the residual autocorrelation range; spatial blocks of 10 and 20 km with training–test buffers of 2.5–5 km are reported in EXP-25 (Extended Data Table 26).\n\n"
 "(f) Population and built-up surfaces are GHSL R2023A epoch-2020 model-based estimates (GHS-POP disaggregates census counts), not direct counts; the mapping from a falsified certificate or report to a 1-km training label is assumed; the audit model uses σ = 0.5 °C and τ = 1.5 °C; cost–recovery relies on assumed audit costs (¥50–¥500 per record), a ¥10,000-per-cell budget and linearity in contamination rate.")

s = "\n".join(L)
# Discussion P2: out-of-fold matched-dose numbers
a = "and at matched vulnerable-cell dose the systematic direction roughly doubles the harm ({{e22_dir}}% against {{e22_randsign}}%)."
b = "and at matched vulnerable-cell dose the systematic direction roughly doubles the harm (out-of-fold {{e26_dir}}% against {{e26_randsign}}%)."
assert s.count(a) == 1; s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("phase4 text edits applied")
