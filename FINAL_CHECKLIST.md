# FINAL CHECKLIST — NC submission package (Round 5, branch `round3`)

Date: 2026-12-24. Manuscript: `submission_package_nc/manuscript_NC.docx` + `manuscript_NC.pdf` (+ `.md`). Baseline tag `pre-round5` = `43e91a8`.

## 1. Pipeline

| Check | Result |
|---|---|
| `python pipeline/reproduce_check.py` | **170 PASS / 0 FAIL of 170** |
| `python pipeline/traceability.py` | **58 / 58 PASS (100%)** — 50 verbatim-anchored + 4 derived + 4 count rows |
| `python pipeline/citation_audit.py` | 72 references; 0 out-of-range, 0 uncited, main first-appearance 1..72, Methods continues at 71–72, 0 duplicate DOIs, 0 abstract citations; 33 lexical flags reviewed (33/33 OK, `validation/citation_manual_review.json`) |
| `python pipeline/numbering_audit.py` | ED Tables 1–27 exist and all 27 cited; ED Figs 1–4 exist and are cited in ascending first-appearance order; main Fig. 1–5 + Table 1; **PASS** |
| `python run_all.py --jobs 8` | one-command rebuild includes EXP-19, 24, 25, 26, 27, citation/numbering audits, traceability, package build (docx + pdf) |
| Word-count audit | abstract 142 (≤150), main text 3,495 (≤3,500), Methods 4,403 |

## 2. Fixes and results in this round

- **Citation numbering bug fixed**: `render()` had given the Methods template its own numbering sequence, so its two citations read 1–2 instead of 71–72 (Gilardi et al. 2023; Ziems et al. 2024). Shared sequence now; `reference_keys.json` dumped for audit. Discussion citation placement corrected (legal-category group no longer attached to the interpretive-fields sentence).
- **Record-count wording unified**: 53 = 40 base records (27 Chinese enforcement or judicial cases + 2 Chinese press investigations + 11 market-index/Telegram/academic/non-China records) + 13 new expansion cases (14 de-duplicated expansion entries incl. one duplicate refinement); Chinese cases total 40. Applied to Abstract, Introduction, Table 1 notes, Methods corpus sentence, EXP-17 sentence, Data availability, cover letter, presubmission enquiry, reporting summary draft.
- **EXP-25** (large blocks + buffers; 3 cities × 3 models × 30 draws; 3,240 rows): 5-km arm reproduces EXP-6 exactly (0.0 diff); directional–random contrast positive in 9/9 configurations in all six variants; contrast 23.0–39.7 pp; lowest for 20-km blocks + 5-km buffer (38.8% vs 15.9%, 23.0 pp, CI 14.4–31.2) vs 5-km no buffer (45.4% vs 11.3%, 34.1 pp); attenuation with buffers disclosed in Limitations (e); ED Table 26.
- **EXP-26** (out-of-fold dose-matched controls; 200 trees; 5-fold random CV; same folds/keys as EXP-21/22): directional 55.5%, non-vulnerable 3.9%, random-sign 20.0% (random 12.4%); directional − random-sign 35.5 pp (95% CI 23.9–46.9; 9/9); budget contrast +¥2,082 (891–3,402; 9/9). Replaces the in-sample EXP-22 statement in the main text; in-sample counterparts kept as secondary in the same sentence; ED Table 25.
- **EXP-27** (exploratory validation-fold contamination): apparent validation RMSE rises by 0.150 °C; validation-selected model changes in 6% of city–draw units; refit on corrupted labels removes 65.1% (directional) vs 13.5% (random) of vulnerable cells from the top decile; ED Table 27; Limitations (d).
- **Abstract rewritten (142 words)**: meaning first; no I², no prediction interval, no cost-tier amounts, no same-day snapshot detail, no Shenzhen detail, no single-point 55.5% claim; one heterogeneity hint ("magnitudes vary by setting").
- **Main text compressed**: sensitivity paragraph 195 → ~125 words (details in ED 9, 11, 16, 22, 23, 26); audit paragraph trimmed (paired-test detail to ED Table 19); Limitations merged from eight to six items; policy item (2) duplicate numbers removed.
- **Data availability**: the public GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0) is the primary route and includes the three-city 1-km cell tables, build code and `data/derived_data_README.md`; Science Data Bank `10.57760/sciencedb.01dcm` is cited as a supplementary deposit recorded there as restricted; no sentence says public access depends on another party opening access.
- **Display items**: 5 main figures + Table 1 = 6; ED Figs 1–4 renumbered by first citation (1 supply network, 2 targeting/geometry, 3 allocation, 4 PRISMA; legends added for 1 and 4); ED Tables 1–27.

## 3. Human items

None blocking (`HUMAN_TASKS.md`). The two former placeholders are resolved: data/code availability cites the public GitHub repository (tag `v1.0`) and the Methods Ethics statement says institutional review was not required (publicly available documents and data; no human participants; no personal data reported). Optional follow-ups only: a Zenodo DOI copy, a formal ethics letter reference, and pasting the drafted Reporting Summary into the online form at submission.

## 4. Deliverables

- `submission_package_nc/`: `manuscript_NC.docx`, `manuscript_NC.pdf`, `manuscript_NC.md`, `figures/` (Fig. 1–5 + ED Fig. 1–4), `extended_data/` (ED Tables 1–27 + CSVs), `statements/`, `cover_letter_nc.md/.docx`, `presubmission_enquiry_nc.md`, `suggested_reviewers_nc.md` (8 + alternates + exclusion list), `submission_checklist_nc.md`, `highlights_nc.md`, `title_options.md`, `references_verified.csv`, `pre_response_to_reviewers.md`, `redteam_review.md`, `ROUND3/4/5_SUMMARY.md`, `FINAL_CHECKLIST.md`, `data_repository.zip`, `MANIFEST_SHA256.json`.
- `ROUND5_SUMMARY.md`: fix list, experiment results, remaining human items.
