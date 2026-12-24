# -*- coding: utf-8 -*-
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 ("Under clustered contamination the residual score remained the best strategy but its yield fell ({{e14d_res_clu}}% against {{e14d_rand_clu}}% for random audit); the residual-screen AUC was {{e14d_auc_clu}} under clustering against {{e14d_auc_ind}} under independent contamination (Fig. 5; Extended Data Table 14).",
  "Under clustered contamination the residual score remained best but its yield fell ({{e14d_res_clu}}% against {{e14d_rand_clu}}%); the residual-screen AUC was {{e14d_auc_clu}} versus {{e14d_auc_ind}} under independent contamination (Fig. 5; Extended Data Table 14)."),
 ("Access to Chinese judgment texts, indictments, e-commerce listings and systematic administrative-credit search was blocked or not machine-readable (Extended Data Fig. 1); the search is not exhaustive.",
  "Chinese judgment texts, indictments, e-commerce listings and systematic administrative-credit search were blocked or not machine-readable (Extended Data Fig. 1); the search is not exhaustive."),
 ("gave {{exp7_npos}} positive contrasts of {{exp7_ntests}}, {{exp7_nonpos}} exact ties (none reversed), {{exp7_nsig}} significant after Benjamini–Hochberg correction. All 15 ties were ridge (coarsened-denominator floor effect).",
  "gave {{exp7_npos}} positive contrasts of {{exp7_ntests}}, {{exp7_nonpos}} exact ties (all ridge; none reversed), {{exp7_nsig}} significant after Benjamini–Hochberg correction."),
 ("With that caveat, directional contamination of the size, rate and geometry documented in compliance cases removes vulnerable cells from priority lists and redirects budget away.",
  "With that caveat, directional contamination of the documented size, rate and geometry removes vulnerable cells from priority lists and redirects budget away."),
 ("(e) The experiments are simulation-based: judicial records do not report magnitudes; a 2 °C shift is the primary assumption (swept 0.5–3 °C in EXP-7); the directional arm assumes knowledge of the vulnerable set (relaxed to observable proxies in EXP-9); and contamination is applied to training labels only (covariate contamination is in EXP-9; validation-set contamination was not tested).",
  "(e) The experiments are simulation-based: judicial records do not report magnitudes; a 2 °C shift is the primary assumption (swept 0.5–3 °C); the directional arm assumes knowledge of the vulnerable set (relaxed to proxies in EXP-9); and contamination acts on training labels only (covariate contamination in EXP-9; validation-set contamination untested)."),
 ("although the five cases differ mechanistically:", "although the cases differ mechanistically:"),
 ("Further releases add cases without an amount (Anhui Lüshi, EXP-R11 {{mee2022batch4}}; Jiangsu Kunyi, EXP-R12 {{mee2023batch12}}) and two Hebei testing-company cases fined ¥200,000 and ¥165,000 (EXP-R13, EXP-R14 {{hebei2025}});",
  "Further releases add cases without an amount (EXP-R11 {{mee2022batch4}}; EXP-R12 {{mee2023batch12}}) and two Hebei cases fined ¥200,000 and ¥165,000 (EXP-R13, EXP-R14 {{hebei2025}});"),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
