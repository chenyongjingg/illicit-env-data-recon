# -*- coding: utf-8 -*-
"""Round-3 main-text trim, pass 4 (sentence-level; assert each old occurs exactly once)."""
import io, os, re, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = os.path.join(ROOT, "manuscript_ns", "manuscript_ns_template.md")
txt = io.open(p, encoding="utf-8").read()
R = [
 # 15
 (" Purchased mobility traces can locate individuals {{deboeck2025,subramanian2026}}, and a recent settlement restricts a broker from selling precise location data {{kochava2026}}.", ""),
 # 23
 ("Expansion cases sit within the band: Guangdong Guohuan, 80 of more than 300 reviewed reports false, ¥664,900, or ¥8,311 per report (EXP-R01 {{mee2023batch13}}); a Zhongshan acceptance falsification package at ¥86,000 (RED-REG-005 {{gd2026b3}}); Zhangzhou substitute testing at ¥3,000 or more per vehicle (EXP-R04 {{mee2024batch20}}).",
  "Expansion cases sit within the band: Guangdong Guohuan (80 of more than 300 reviewed reports false, ¥664,900, ¥8,311 per report; EXP-R01 {{mee2023batch13}}), a Zhongshan package at ¥86,000 (RED-REG-005 {{gd2026b3}}), Zhangzhou substitute testing at ¥3,000 or more per vehicle (EXP-R04 {{mee2024batch20}})."),
 ("this is an upper bound (¥3,232 if they cover 80% of fees).", "this is an upper bound."),
 # 25
 ("The ordering is robust to denominators: Shenzhen lowest and Nanjing highest under all variants; whether Xiamen exceeds Xi'an depends on the share of fees receipts cover (at 50%, Xiamen ¥5,171; `analysis/price_layer_sensitivity.json`).",
  "Ordering is robust to denominators, except whether Xiamen exceeds Xi'an (at 50% receipt coverage, Xiamen ¥5,171; `analysis/price_layer_sensitivity.json`)."),
 # 39
 ("The primary analysis uses five-fold out-of-fold predictions (EXP-21; 3 cities × 3 model classes × 4 rates × 3 arms × 30 draws; same contamination index sets as the in-sample EXP-1, reported as a sensitivity); contamination acts on training-fold labels only and evaluation labels remain clean.",
  "The primary analysis uses five-fold out-of-fold predictions (EXP-21; 3 cities × 3 model classes × 4 rates × 3 arms × 30 draws; same contamination index sets as the in-sample EXP-1, a sensitivity); contamination acts on training-fold labels only; evaluation labels remain clean."),
 # 43
 (" and clean residuals remain clustered", ""),
 ("(directional > random in 21 of 21 model–city contrasts; Benjamini–Hochberg q < 0.05)", "(21 of 21 model–city contrasts positive; Benjamini–Hochberg q < 0.05)"),
 ("Across the 216 configuration means, contamination rate explained 46% of the variance in dropout, model class 14%, shift 13%, city 10% and the residual 18% (R² = 0.82); draw-to-draw variance within a configuration was 3% of total draw variance (Extended Data Table 16).",
  "Across the 216 configuration means, contamination rate explained 46% of dropout variance, model class 14%, shift 13%, city 10%, residual 18% (R² = 0.82); within-configuration draw variance was 3% of total (Extended Data Table 16)."),
 ("(95% CI {{e16_ci_lo}}–{{e16_ci_hi}}; τ² = {{e16_tau2}}; I² = {{e16_I2}}%; 95% prediction interval {{e16_pi_lo}}–{{e16_pi_hi}}): the sign is stable, the magnitude setting-dependent.",
  "(95% CI {{e16_ci_lo}}–{{e16_ci_hi}}; τ² = {{e16_tau2}}; I² = {{e16_I2}}%; 95% prediction interval {{e16_pi_lo}}–{{e16_pi_hi}}): sign stable, magnitude setting-dependent."),
 # 45
 ("When targets are chosen by observable proxies only (population and built-up fraction; EXP-9), dropout rises with realised targeting ({{exp9_rho0}}% at proxy-only targeting to {{exp9_rho100}}% at perfect targeting; intermediate: {{exp9_rho25}}, {{exp9_rho50}}, {{exp9_rho75}}%).",
  "With targets chosen by observable proxies (population, built-up fraction; EXP-9), dropout rises with realised targeting, from {{exp9_rho0}}% to {{exp9_rho100}}% ({{exp9_rho25}}, {{exp9_rho50}}, {{exp9_rho75}}% intermediate)."),
 # 47
 (" At 20% contamination the population-weighted shift reached ¥{{budget20}} per ¥10,000.", ""),
 # 51
 (" Predictive uncertainty, local Moran and the combined score gave {{exp8_unc_tpr10}}%, {{exp8_lm_tpr10}}% and {{exp8_comb_tpr10}}%. Under clustered contamination the residual score remained best but its yield fell ({{e14d_res_clu}}% against {{e14d_rand_clu}}% for random audit), while local Moran improved slightly ({{e14d_lm_clu}}% against {{e14d_lm_ind}}%); the residual-screen AUC was",
  " Under clustered contamination the residual score remained the best strategy but its yield fell ({{e14d_res_clu}}% against {{e14d_rand_clu}}% for random audit); the residual-screen AUC was"),
 # 55
 ("Two public Telegram channels offered Iranian provincial shapefiles via an administrator and GIS/remote-sensing analysis services quoting on request.",
  "Two public Telegram channels offered Iranian provincial shapefiles and GIS/remote-sensing services quoting on request."),
 # 57
 (" Two public Telegram channels remained active and two further candidate channels returned no messages.", ""),
 # 61
 ("The records meet the four scope conditions proposed in our framework, each observable in the documents rather than inferred. Value:", "The records meet the four scope conditions proposed in our framework. Value:"),
 ("The four mechanisms also find expression—structural division of labour (RED-CRT-007; RED-REG-005), learning through repeat offending (RED-REG-003; RED-CRT-002; RED-CRT-003), demand from polluters and allowance holders (RED-REG-001; RED-CRT-006), and institutional lag as legal categories were extended in 2017, 2021, 2023 and 2026, a dedicated monitoring regulation taking effect on 1 January 2026 {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}—but cross-codebook agreement on mechanism scores was low (Fleiss κ 0.31–0.54), so these labels are exploratory and not used as evidence for the main results.",
  "The four mechanisms also find expression (division of labour, learning through repeat offending, demand, institutional lag), though cross-codebook agreement on mechanism scores was low (Fleiss κ 0.31–0.54), so these labels are exploratory {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}."),
 # 67
 ("Random re-measurement at 10% coverage is precise (PPV {{exp8_rand_ppv10}}%) but yields {{exp8_rand_tpr10}}%; residual-risk targeting yields {{exp8_resid_tpr10}}% at PPV {{exp8_resid_ppv10}}% and cuts audits per caught record from {{exp8_rand_audits}} to {{exp8_resid_audits}}.",
  "At 10% coverage, residual-risk targeting yields {{exp8_resid_tpr10}}% (PPV {{exp8_resid_ppv10}}%) against {{exp8_rand_tpr10}}% for random audit, cutting audits per caught record from {{exp8_rand_audits}} to {{exp8_resid_audits}}."),
 ("(3) Sanctions should reach both the supplier and the regulated beneficiary, and procurement should treat fee levels and supplier concentration as risk signals.",
  "(3) Sanctions should reach supplier and beneficiary; procurement should treat fee levels and supplier concentration as risk signals."),
 # 71
 ("(a) The absence of an observed training-data market is not evidence of absence. Our search covered 15 queries to one public darknet index in two same-day snapshots (identical match counts; mean top-10 overlap {{e18_overlap}}/10), eight additional query variants, two public Telegram channels (two further candidates returned no messages), two darknet-intelligence reports and non-machine-readable e-commerce pages; Chinese judgment texts, procuratorate indictment texts and systematic administrative-credit search were inaccessible.",
  "(a) The absence of an observed training-data market is not evidence of absence. Our search covered 15 queries to one public darknet index in two same-day snapshots (identical match counts; mean top-10 overlap {{e18_overlap}}/10), eight additional query variants, two public Telegram channels (two further candidates empty), two darknet-intelligence reports and non-machine-readable e-commerce pages; Chinese judgment texts, indictments and systematic administrative-credit search were inaccessible."),
 ("(b) Coding was performed by language-model coders without human coders. Four prompt variants of the same model family gave Fleiss' κ of 0.93 for asset type, 0.79 for environmental link and 0.88 for cross-validation status, against 0.31–0.62 for the other seven fields (mean 0.60); disagreements were arbitrated blind, two record-fields remained disputed, and the human double-coding protocol is prepared but not executed.",
  "(b) Coding used language-model coders without human coders. Four prompt variants of the same model family gave Fleiss' κ of 0.93 (asset type), 0.79 (environmental link) and 0.88 (cross-validation status), against 0.31–0.62 for the other seven fields (mean 0.60); disagreements were arbitrated blind, two record-fields remained disputed, and the human double-coding protocol is prepared but not executed."),
 ("(c) The 53 records are an enforcement-selected, non-systematic sample from one jurisdiction, and 11 are market-index, Telegram, academic or non-China records; Chinese records are described as falsified only where a regulator, procuratorate or court made a finding, and administrative findings are not criminal convictions.",
  "(c) The 53 records are an enforcement-selected, non-systematic sample from one jurisdiction, 11 of them market-index, Telegram, academic or non-China records; Chinese records are called falsified only where a regulator, procuratorate or court made a finding, and administrative findings are not criminal convictions."),
 ("(e) The experiments are simulation-based: judicial records do not report magnitudes; a constant shift of 2 °C is the primary assumption (swept 0.5–3 °C in EXP-7); the directional arm assumes knowledge of the vulnerable set (relaxed to observable proxies in EXP-9); and contamination is applied to training labels only (a covariate-contamination arm is in EXP-9; validation-set contamination was not tested).",
  "(e) The experiments are simulation-based: judicial records do not report magnitudes; a 2 °C shift is the primary assumption (swept 0.5–3 °C in EXP-7); the directional arm assumes knowledge of the vulnerable set (relaxed to observable proxies in EXP-9); and contamination is applied to training labels only (covariate contamination is in EXP-9; validation-set contamination was not tested)."),
 ("(f) Spatial autocorrelation is strong (Moran's I 0.42–0.55) and the 5-km spatial blocks are shorter than the residual autocorrelation range; buffered larger blocks remain to be tested.",
  "(f) Spatial autocorrelation is strong (Moran's I 0.42–0.55) and the 5-km blocks are shorter than the residual autocorrelation range; buffered larger blocks remain to be tested."),
]
for old, new in R:
    n = txt.count(old)
    assert n == 1, (n, old[:80])
    txt = txt.replace(old, new)
if "--apply" in sys.argv:
    io.open(p, "w", encoding="utf-8", newline="\n").write(txt); print("applied", len(R))
body = txt.split("## Introduction")[1].split("## References")[0]
body = re.sub(r"</?sup>", "", body)
print("main words now:", len(body.split()))
