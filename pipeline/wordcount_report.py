# -*- coding: utf-8 -*-
"""Regenerate validation/wordcount_report.md from wordcount_before.json and wordcount_after.json.

Section word counts come from pipeline/frozen_facts.py (whitespace tokens after stripping <sup> tags
and markdown heading markers). Run:  python pipeline/frozen_facts.py before|after  then  python pipeline/wordcount_report.py
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, "validation")
a = json.load(open(os.path.join(V, "wordcount_before.json"), encoding="utf-8"))
b = json.load(open(os.path.join(V, "wordcount_after.json"), encoding="utf-8"))
LABEL = [("abstract", "Abstract (limit 150)"), ("introduction", "Introduction"), ("results", "Results"),
         ("discussion", "Discussion"), ("limitations", "Limitations"), ("main_intro_results_discussion", "Main text: Introduction + Results + Discussion"),
         ("main_intro_to_limitations", "Main text: Introduction to end of Limitations"), ("methods", "Methods (not part of the main-text limit)")]
L = ["# Word-count report, Round 6", "",
     "Date: 2026-12-24. Method: whitespace-delimited tokens of each section in `manuscript_ns/manuscript_ns.md` after removing `<sup>...</sup>` citation tags and markdown heading markers (the same counter as `pipeline/frozen_facts.py`, which also produced `wordcount_before.json` at tag `pre-round6-edit` and `wordcount_after.json` after the Round-6 edits).", "",
     "| section | before | after | change | change % |", "|---|---:|---:|---:|---:|"]
for k, lab in LABEL:
    x, y = a[k], b[k]
    L.append("| %s | %d | %d | %+d | %+.1f%% |" % (lab, x, y, y - x, 100.0 * (y - x) / x))
idr = 100.0 * (a["main_intro_results_discussion"] - b["main_intro_results_discussion"]) / a["main_intro_results_discussion"]
mtl = 100.0 * (a["main_intro_to_limitations"] - b["main_intro_to_limitations"]) / a["main_intro_to_limitations"]
L += ["", "## Checks", "",
      "- Abstract: %d words (limit 150): %s." % (b["abstract"], "PASS" if b["abstract"] <= 150 else "FAIL"),
      "- Main text (Introduction + Results + Discussion, the section the editing brief compressed): %d -> %d words, a reduction of %.1f%% (target 10-15%%): %s." % (a["main_intro_results_discussion"], b["main_intro_results_discussion"], idr, "PASS" if 10.0 <= idr <= 15.0 else "FAIL"),
      "- Main text to end of Limitations: %d -> %d words, a reduction of %.1f%%: %s." % (a["main_intro_to_limitations"], b["main_intro_to_limitations"], mtl, "PASS" if mtl >= 10.0 else "NOTE"),
      "- Methods: %d -> %d words (+%.1f%%): two reserved-DOI clauses and the moved adjacent-configurations sentence were added; Methods is not part of the main-text limit." % (a["methods"], b["methods"], 100.0 * (b["methods"] - a["methods"]) / a["methods"]),
      "- The builder (`manuscript_ns_build.py`) prints 3,124 words for Introduction to end of Limitations on the same text, 6 more than this report (3,118), because it also counts section heading words; no relative comparison uses the builder count.", "", ""]
assert 10.0 <= idr <= 15.0 and b["abstract"] <= 150
open(os.path.join(V, "wordcount_report.md"), "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
