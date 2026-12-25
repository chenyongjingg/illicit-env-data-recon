# Submission checklist — Science Advances (Research Article)

| Item | Requirement | Status in this package |
|---|---|---|
| Manuscript | single editable file + PDF; main text continuous; Materials and Methods; References; captions | `manuscript_sa.docx` + `manuscript_sa.pdf` + `manuscript_sa.md` (main text 4,660 words; Methods 1,980 words) |
| Abstract | ≤150 words, no citations | 147 words; no citations |
| Title | ≤135 characters; short title ≤50 | title 105 characters (≤135); short title "Illicit compliance markets and public allocation" (48 characters) |
| Figures/tables | ≤10 combined; captions ~≤300 words | 6 figures + Table 1 = 7 combined; captions ≤~250 words |
| References | numbered by first citation (text → captions → SM); ≤80 guideline | 74 references (72 verified + 2 Crossref-verified additions); numbered 1..74 by first appearance; single list; 74/74 cited |
| Materials and Methods | after main text | present (sections: records & evidence audit; prices & comparator; city grids; contamination protocol; mapping; multi-objective/scale/equity; detection/repair/budget; robustness & software; compliance/ethics/AI) |
| Supplementary Materials | single PDF ≤25 MB; Supplementary Text, Figs. S1–S8, Tables S1–S38, Data list | `supplementary_materials.pdf` (2.6 MB), `.docx`, `.md`; no "Extended Data" wording; Table S1–S38 headings complete |
| Data availability | statement with repository + reserved DOI | in Acknowledgments block; GitHub tag v1.0 + `[TODO: DOI]`; ScienceDB restricted stated as secondary |
| Acknowledgments / funding / author contributions / competing interests | present | present |
| Plain-language summary | included for broad readership | `plain_language_summary.md` (+ .docx in package) |
| Cover letter | one page | `cover_letter_sa.md` (+ .docx) |
| Suggested reviewers | fields: environmental criminology, public governance, urban/environmental ML, data science | `suggested_reviewers_sa.md` (11 + alternates) |
| Pre-response | six items | `pre_response_sa.md` |
| AI use disclosure | model name/version where AI drafting/coding/experiments | Methods "Compliance, ethics and AI use": AI assistants via Claude Code CLI, session-recorded model identifier deepseek-v4-flash; figures are code-generated |
| Checks | reproduction, claims, citation | `pipeline/sa_check.py` 57/57 PASS; frozen-track `reproduce_check.py` 170/170, `traceability.py` 58/58, `ncities_check.py` 47/47 |
| Known deviations | listed | reference author lists keep "et al." (verified strings) where full lists were not stored; SA full-author formatting flagged for production; SM tables not strictly in first-citation order (numbering follows the inherited Table S1–S33 order) |
