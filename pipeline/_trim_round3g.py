# -*- coding: utf-8 -*-
import io, os, re, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = os.path.join(ROOT, "manuscript_ns", "manuscript_ns_template.md")
txt = io.open(p, encoding="utf-8").read()
R = [
 ("Prices in enforcement records mix what buyers paid, what sellers gained, and what authorities fined or valued; we therefore separate",
  "Enforcement records mix what buyers paid, what sellers gained, and what authorities fined; we therefore separate"),
 ("Fourth, searches of the darknet index, Telegram and e-commerce channels accessible to our protocol found no evidence of an illicit market in environmental training data.",
  "Fourth, searches of accessible darknet, Telegram and e-commerce channels found no evidence of an illicit market in environmental training data."),
 ("and three managers received sentences of between two years three months and one year six months.",
  "and three managers received sentences of two years three months to one year six months."),
 ("Fourteen of the 18 compliance cases centre on a third-party technical-service firm and four on an insider inside the regulated firm or bureau.",
  "Fourteen of the 18 compliance cases centre on a third-party firm and four on an insider in the regulated firm or bureau."),
 ("the threshold arm relabels over-threshold vulnerable cells to the city's 75th-percentile temperature;", "the threshold arm relabels over-threshold vulnerable cells to the 75th percentile;"),
 ("Sweeping shift from 0.5 to 3 °C and rate from 1% to 20% (EXP-7; 216 paired contrasts at 150 trees) gave a positive contrast in {{exp7_npos}} of {{exp7_ntests}} city–model–δ–rate configurations and an exact tie in {{exp7_nonpos}}; none reversed the sign, and {{exp7_nsig}} remained significant after Benjamini–Hochberg correction.",
  "Sweeping shift 0.5–3 °C and rate 1–20% (EXP-7; 216 paired contrasts at 150 trees) gave {{exp7_npos}} positive contrasts of {{exp7_ntests}}, {{exp7_nonpos}} exact ties, none reversed; {{exp7_nsig}} remained significant after Benjamini–Hochberg correction."),
 (" At ¥50 the net benefit rises to ¥830 at 30% coverage; at ¥500 it is near zero (¥8 at 10%).", ""),
 ("Darknet-intelligence reports contained two unverified listings—a claimed \"Chinese satellite database\" and a Korean national geospatial building dataset, price unknown {{zerozone2025,dwcon2026}}.",
  "Darknet-intelligence reports contained two unverified listings, price unknown: a claimed \"Chinese satellite database\" and a Korean building dataset {{zerozone2025,dwcon2026}}."),
 ("We report a bounded negative result from two snapshots (not a trend): in the channels accessible to our protocol on 24 December 2026, we found no evidence of an illicit market in environmental training data.",
  "We report a bounded negative result from two snapshots (not a trend): in channels accessible to our protocol on 24 December 2026, we found no evidence of an illicit environmental training-data market."),
 ("(4) Data consumers should require provenance for third-party certification used in adaptation models.", "(4) Data consumers should require provenance for third-party certification."),
 ("at ¥200 per re-measured record, residual-score audit nets about ¥308 per ¥10,000 of programme budget at 10% coverage, while random audit nets −¥68; at ¥500 per record the net benefit is near zero (Fig. 7).",
  "at ¥200 per re-measured record, residual-score audit nets about ¥308 per ¥10,000 of programme budget at 10% coverage and random audit −¥68; at ¥500 the net benefit is near zero (Fig. 7)."),
 ("a 10,000-RMB budget normalisation and linearity of misallocation in contamination rate.", "a ¥10,000-per-cell budget normalisation and linearity in contamination rate."),
]
for old, new in R:
    n = txt.count(old); assert n == 1, (n, old[:80]); txt = txt.replace(old, new)
if "--apply" in sys.argv:
    io.open(p, "w", encoding="utf-8", newline="\n").write(txt); print("applied", len(R))
body = txt.split("## Introduction")[1].split("## References")[0]
body = re.sub(r"</?sup>", "", body)
print("main words now:", len(body.split()))
