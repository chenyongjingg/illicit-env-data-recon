# -*- coding: utf-8 -*-
import io, os, re, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = os.path.join(ROOT, "manuscript_ns", "manuscript_ns_template.md")
txt = io.open(p, encoding="utf-8").read()
R = [
 ("Access to Chinese judgment texts, procuratorate indictment texts, e-commerce listings and systematic administrative-credit search was blocked or not machine-readable (Extended Data Fig. 1); the search is not exhaustive.",
  "Access to Chinese judgment texts, indictments, e-commerce listings and systematic administrative-credit search was blocked or not machine-readable (Extended Data Fig. 1); the search is not exhaustive."),
 ("Four prompt variants of the same model family gave Fleiss' κ", "Four prompt variants gave Fleiss' κ"),
 ("Audit re-measurement is precise but low-yield if locations are chosen at random: at 10% coverage, random audit detected {{exp8_rand_tpr10}}% of poisoned cells (positive predictive value {{exp8_rand_ppv10}}%).",
  "Audit re-measurement is precise but low-yield at random locations: at 10% coverage, random audit detected {{exp8_rand_tpr10}}% (positive predictive value {{exp8_rand_ppv10}}%)."),
 ("at 10% contamination the random forest lost {{exp6_rf_dir}}% of vulnerable cells under directional contamination against {{exp6_rf_rnd}}% under random; without coordinate features {{exp6_rf_nc_dir}}% against {{exp6_rf_nc_rnd}}%; and a spatial-error model {{exp6_sp_dir}}% against {{exp6_sp_rnd}}%",
  "at 10% contamination the random forest lost {{exp6_rf_dir}}% under directional contamination against {{exp6_rf_rnd}}% under random; without coordinate features {{exp6_rf_nc_dir}}% against {{exp6_rf_nc_rnd}}%; a spatial-error model {{exp6_sp_dir}}% against {{exp6_sp_rnd}}%"),
 ("produce the record (Fig. 2), and the structural counts are exploratory because role and chain tier failed the reliability gate.",
  "produce the record (Fig. 2); structural counts are exploratory because role and chain tier failed the reliability gate."),
 ("Contamination geometry and realistic targeting were varied next.", "We next varied contamination geometry and targeting."),
 ("We therefore model compliance-pass perturbations, bracketing the rate by", "We model compliance-pass perturbations, bracketing the rate by"),
 ("The wide prediction interval ({{e16_pi_lo}}–{{e16_pi_hi}} pp) states what the variance decomposition shows: the sign is robust, the magnitude is setting-dependent.",
  "The wide prediction interval ({{e16_pi_lo}}–{{e16_pi_hi}} pp) and the variance decomposition agree: the sign is robust, the magnitude setting-dependent."),
 (" A 2026 vendor list quotes legal 0.3–0.5 m satellite imagery at ¥500–2,500 per km² {{maisi2026}}; units differ and no price comparison is drawn.", ""),
]
for old, new in R:
    n = txt.count(old); assert n == 1, (n, old[:80]); txt = txt.replace(old, new)
if "--apply" in sys.argv:
    io.open(p, "w", encoding="utf-8", newline="\n").write(txt); print("applied", len(R))
body = txt.split("## Introduction")[1].split("## References")[0]
body = re.sub(r"</?sup>", "", body)
print("main words now:", len(body.split()))
