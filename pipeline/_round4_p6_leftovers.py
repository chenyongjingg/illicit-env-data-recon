# -*- coding: utf-8 -*-
"""Round 4 leftovers: add EXP-19 (majority-vote ensemble) and EXP-24 (Landsat 9 cross-check) to the main text; trims."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 # add EXP-19 sentence to main-result paragraph
 ("Direction matters at matched dose; targeting the vulnerable set accounts for most of the gap between the directional and the all-cell random arm.",
  "A majority-vote ensemble of the three model classes gave directional dropout of 62.4% against 12.1% for random contamination (contrast 50.3 pp, 95% CI 46.0–54.3; positive in 90 of 90 city–draw units; in-sample; Extended Data Table 24). Direction matters at matched dose; targeting the vulnerable set accounts for most of the gap between the directional and the all-cell random arms."),
 # add EXP-24 sentence at end of sensitivity paragraph
 ("(gap 22.5–34.6 pp; Extended Data Table 22).",
  "(gap 22.5–34.6 pp; Extended Data Table 22). Two Landsat 9 scenes from the same path and season reproduced the Nanjing LST pattern (r = 0.88–0.89; NDVI r = 0.92) with date-specific level offsets (+3.7 and +9.2 °C; Extended Data Table 23)."),
 # trims
 ("contamination acts on training-fold labels only; evaluation labels remain clean. The directional arm lowers the labels of contaminated vulnerable cells by 2 °C; the threshold arm relabels over-threshold vulnerable cells to the 75th percentile; the random arm lowers the same number of random cells.",
  "contamination acts on training-fold labels only. Arms: directional lowers the labels of contaminated vulnerable cells by 2 °C; threshold relabels over-threshold vulnerable cells to the 75th percentile; random lowers the same number of random cells."),
 ("(95% CI {{oof_drop10_lo}}–{{oof_drop10_hi}}; cluster bootstrap over configurations)", "(95% CI {{oof_drop10_lo}}–{{oof_drop10_hi}}; bootstrap over configurations)"),
 ("Surface temperature is strongly autocorrelated (Moran's I = {{moran_nj}}, {{moran_bj}} and {{moran_sh}}),. Under spatial-block cross-validation",
  "Surface temperature is strongly autocorrelated (Moran's I {{moran_nj}}, {{moran_bj}}, {{moran_sh}}). Under spatial-block cross-validation"),
 ("A uniform per-cell rule gave ¥{{e23_uniform10}}, a vulnerability-weighted rule ¥{{e23_vuln10}}, and population weighting ¥{{e23_pop10}}; top-5% and top-20% uniform lists gave ¥{{e23_uniform5}} and ¥{{e23_uniform20}} (Extended Data Table 19).",
  "A uniform per-cell rule gave ¥{{e23_uniform10}} and a vulnerability-weighted rule ¥{{e23_vuln10}} (Extended Data Table 19)."),
 ("Connecting audit to misallocation (EXP-15; assumed costs ¥50, ¥200 or ¥500 per re-measured record, not observed fees; misallocation ¥1,575 per ¥10,000) gives a feasibility boundary.",
  "Connecting audit to misallocation (EXP-15; assumed costs ¥50–¥500 per re-measured record, not observed fees; misallocation ¥1,575 per ¥10,000) gives a feasibility boundary."),
 ("eight further English, Chinese and pinyin query variants returned 0–100 hits", "eight further query variants returned 0–100 hits"),
 ("and our perturbations act on land-surface-temperature labels, not monitoring reports. With that caveat,",
  "our perturbations act on land-surface-temperature labels, not monitoring reports. With that caveat,"),
 (" The wide prediction interval ({{e16_pi_lo}}–{{e16_pi_hi}} pp) and the variance decomposition agree: the sign is robust, the magnitude setting-dependent.", ""),
 ("The Shenzhen case exemplifies a scale market (Fig. 2a): owners of OBD-failing cars pay a standard fee and receive a certificate with a recycled CALID code; detection came from cross-vehicle comparison, not from the report, which appeared complete.",
  "The Shenzhen case exemplifies a scale market (Fig. 2a): owners of OBD-failing cars pay a standard fee and receive a certificate with a recycled CALID code; detection came from cross-vehicle comparison, not from the report."),
 ("the other three monitoring records concern weather-data acquisition. Two cases show the range (Fig. 2); interpretive labels are tabulated in Extended Data Table 21 (exploratory).",
  "three other monitoring records concern weather-data acquisition. Two cases show the range (Fig. 2); interpretive labels are in Extended Data Table 21 (exploratory)."),
 ("\"shapefile\" returned three matches: an ANPR camera site-map shapefile and two unrelated database pages.",
  "\"shapefile\" returned three matches: an ANPR camera site-map and two unrelated database pages."),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("leftover main edits applied")
