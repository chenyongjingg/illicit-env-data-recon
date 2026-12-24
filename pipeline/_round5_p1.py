# -*- coding: utf-8 -*-
"""Round 5 Phase 1 text edits: record-count wording unified; Discussion citation placement fixed; policy duplicate trimmed."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"

# ---- main template ----
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 ("We code 53 public records: 40 documented Chinese cases, two Chinese press investigations, and 11 market-index, Telegram, academic or non-China enforcement records (coded years 2011–2026).",
  "We code 53 records: 40 base records (27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records) and 13 new expansion cases; Chinese cases total 40 (coded years 2011–2026)."),
 ("Interpretive fields (transaction role, chain tier, actor type and four mechanism scores) are exploratory and are not used as evidence in the main results {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}.",
  "Interpretive fields (transaction role, chain tier, actor type and four mechanism scores) are exploratory and are not used as evidence in the main results; the legal categories behind the institutional-lag reading were extended in 2017, 2021, 2023 and 2026 {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}."),
 (" At 10% coverage, residual-risk targeting yields {{exp8_resid_tpr10}}% (PPV {{exp8_resid_ppv10}}%) against {{exp8_rand_tpr10}}% for random audit, cutting audits per caught record from {{exp8_rand_audits}} to {{exp8_resid_audits}}.", ""),
 ("Notes: denominators are as reported (Shenzhen “nearly 2,000”",
  "Notes: record partition — 53 records = 40 base records (27 Chinese enforcement or judicial cases, two Chinese press investigations, 11 market-index, Telegram, academic or non-China records) + 13 new expansion cases; Chinese cases total 40. The 14 expansion entries include one duplicate refinement (Xi'an Kena, EXP-R09). Denominators are as reported (Shenzhen “nearly 2,000”"),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---- methods template ----
p = ROOT + r"\manuscript_ns\methods_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 ("The total corpus is 53 records: 40 documented Chinese cases (27 base plus 13 expansion), two Chinese press investigations of adjacent certification products, and 11 market-index, Telegram, academic or non-China enforcement records.",
  "The corpus is 53 records: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations of adjacent certification products, and 11 market-index, Telegram, academic or non-China enforcement records — plus 13 new expansion cases from official releases; Chinese cases therefore total 40."),
 ("the corpus stands at 53 records (40 Chinese cases).", "the corpus stands at 53 records (40 Chinese cases: 27 base plus 13 expansion)."),
 ("The de-identified record-level dataset (53 records: 40 base records and 14 de-duplicated expansion entries), codebooks",
  "The de-identified record-level dataset (53 records: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records — and 13 new expansion cases; the 14 de-duplicated expansion entries include one duplicate refinement), codebooks"),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---- other documents ----
p = ROOT + r"\manuscript_ns\cover_letter_nc.md"
s = io.open(p, encoding="utf-8").read()
a = "From 53 coded public records (coded years 2011–2026: 40 documented Chinese cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records; every reported case number is anchored"
b = "From 53 coded public records (coded years 2011–2026: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records — plus 13 new expansion cases, so 40 Chinese cases in total; every reported case number is anchored"
assert s.count(a) == 1; s = s.replace(a, b); io.open(p, "w", encoding="utf-8", newline="\n").write(s)

p = ROOT + r"\manuscript_ns\presubmission_enquiry_nc.md"
s = io.open(p, encoding="utf-8").read()
a = "From 53 coded public records (40 documented Chinese cases, two press investigations and 11 market-index, Telegram, academic or non-China records; coded years 2011–2026)"
b = "From 53 coded public records (40 base records — 27 Chinese enforcement or judicial cases, two press investigations and 11 market-index, Telegram, academic or non-China records — plus 13 new expansion cases; coded years 2011–2026)"
assert s.count(a) == 1; s = s.replace(a, b); io.open(p, "w", encoding="utf-8", newline="\n").write(s)

p = ROOT + r"\manuscript_ns\statements\reporting_summary_draft.md"
s = io.open(p, encoding="utf-8").read()
a = "(i) 53 coded public records: 40 base records, 2 Chinese press investigations, 11 market-index/Telegram/academic/non-China records (coded years 2011–2026; 13 expansion cases from 7 official documents; 14/14 quotes verified verbatim)."
b = "(i) 53 coded public records: 40 base records (27 Chinese enforcement or judicial cases, 2 Chinese press investigations, 11 market-index/Telegram/academic/non-China records) plus 13 new expansion cases from 7 official documents (14 de-duplicated expansion entries; 14/14 quotes verified verbatim; coded years 2011–2026)."
assert s.count(a) == 1; s = s.replace(a, b); io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("p1 text edits applied")
