# -*- coding: utf-8 -*-
import io, os, re, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = os.path.join(ROOT, "manuscript_ns", "manuscript_ns_template.md")
txt = io.open(p, encoding="utf-8").read()
R = [
 ("same contamination index sets as the in-sample EXP-1, a sensitivity); contamination acts", "same contamination index sets as the in-sample EXP-1); contamination acts"),
 ("First, the direction of falsification is the same in each documented case outside China", "First, the direction is the same in each documented case outside China"),
 ("We tested whether an illicit market exists for environmental training data that a planning model could ingest.", "We tested whether an illicit market exists for environmental training data a planning model could ingest."),
 ("raised detection to {{exp8_resid_tpr10}}% at a positive predictive value of {{exp8_resid_ppv10}}% and cut audits needed per poisoned cell caught from {{exp8_rand_audits}} to {{exp8_resid_audits}};",
  "raised detection to {{exp8_resid_tpr10}}% (positive predictive value {{exp8_resid_ppv10}}%) and cut audits per poisoned cell caught from {{exp8_rand_audits}} to {{exp8_resid_audits}};"),
 ("A second same-day snapshot of the index, taken several hours later, returned identical match counts for all 15 queries and a mean top-10 item overlap of {{e18_overlap}} of 10 (Extended Data Table 20);",
  "A second same-day snapshot, taken several hours later, returned identical match counts for all 15 queries and a mean top-10 overlap of {{e18_overlap}} of 10 (Extended Data Table 20);"),
 ("Where the records report detection, it comes from outside the record: sample-time mismatches", "Detection, where reported, comes from outside the record: sample-time mismatches"),
]
for old, new in R:
    n = txt.count(old); assert n == 1, (n, old[:80]); txt = txt.replace(old, new)
if "--apply" in sys.argv:
    io.open(p, "w", encoding="utf-8", newline="\n").write(txt); print("applied", len(R))
body = txt.split("## Introduction")[1].split("## References")[0]
body = re.sub(r"</?sup>", "", body)
print("main words now:", len(body.split()))
