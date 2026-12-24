# -*- coding: utf-8 -*-
"""Round-3 main-text trim, pass 5."""
import io, os, re, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = os.path.join(ROOT, "manuscript_ns", "manuscript_ns_template.md")
txt = io.open(p, encoding="utf-8").read()
R = [
 (" The integrity threat sits at the compliance layer, which adaptation models inherit.", ""),
 ("(US$47,600 at ¥7.1429 per US$, the 2025 annual average {{nbs2025}})", "(US$47,600 at ¥7.1429 per US$ {{nbs2025}})"),
 ("and a survey of more than 700 administrative penalty documents found that more than one quarter of over 100 technical-service firms had previously been penalised for data falsification",
  "and a survey of more than 700 penalty documents found over a quarter of 100+ technical-service firms previously penalised for data falsification"),
 ("bracketing the rate by the shares in the records (Xi'an: 222 of 3,076 reports, 7.2%; Guangdong Guohuan: 80 of more than 300 reviewed)",
  "bracketing the rate by the shares in the records (Xi'an 222 of 3,076 reports, 7.2%; Guangdong Guohuan more than a quarter)"),
 ("Direction matters at matched vulnerable-cell dose; targeting the vulnerable set accounts for most of the gap between the directional and the all-cell random arm.",
  "Direction matters at matched dose; targeting accounts for most of the gap between the directional and the all-cell random arms."),
 (" The 15 ties arose only for ridge (Beijing, Nanjing), where the clean top decile contains very few vulnerable cells (a coarsened-denominator floor effect).",
  " All 15 ties were ridge (coarsened-denominator floor effect)."),
 ("Connecting audit to misallocation (EXP-15) with assumed costs of ¥50–¥500 per re-measured record (not observed fees) and population-weighted misallocation of ¥1,575 per ¥10,000:",
  "Connecting audit to misallocation (EXP-15; assumed costs ¥50–¥500 per record, not observed fees; misallocation ¥1,575 per ¥10,000):"),
 ("The records are enforcement-selected and no legitimate-fee counterfactual is available, so these are recorded payments, not an estimated illicit premium.",
  "These are recorded payments, not an estimated illicit premium."),
 ("rather than on monitoring reports, which map to 1-km cells only by assumption.", "rather than on monitoring reports."),
 ("(a) The absence of an observed training-data market is not evidence of absence. Our search covered 15 queries to one public darknet index in two same-day snapshots (identical match counts; mean top-10 overlap {{e18_overlap}}/10), eight additional query variants, two public Telegram channels (two further candidates empty), two darknet-intelligence reports and non-machine-readable e-commerce pages; Chinese judgment texts, indictments and systematic administrative-credit search were inaccessible.",
  "(a) The absence of an observed training-data market is not evidence of absence: our search covered 15 queries to one public darknet index in two same-day snapshots (identical match counts; mean top-10 overlap {{e18_overlap}}/10), eight additional query variants, Telegram channels, darknet-intelligence reports and non-machine-readable e-commerce pages, while Chinese judgment texts, indictments and systematic administrative-credit search were inaccessible."),
 ("(d) Derived unit prices divide reported totals by quantities that are sometimes rounded (Shenzhen \"nearly 2,000\") or lower bounds (Xiamen bank receipts; Pudong \"1,000+\"); the Xi'an amount is refined from an official news article; no legitimate-fee counterfactual is available, so the illicit premium is unobserved.",
  "(d) Derived unit prices divide reported totals by quantities that are sometimes rounded (Shenzhen \"nearly 2,000\") or lower bounds (Xiamen bank receipts); the Xi'an amount is refined from a news article; no legitimate-fee counterfactual exists, so the illicit premium is unobserved."),
 ("(h) Retrieval is a single-day snapshot (24 December 2026), the case expansion is targeted rather than exhaustive, and the longitudinal grey-market cohort has one baseline observation; no trend claim is supported.",
  "(h) Retrieval is a single-day snapshot (24 December 2026), the case expansion is targeted, and the longitudinal grey-market cohort has one baseline observation; no trend claim is supported."),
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
