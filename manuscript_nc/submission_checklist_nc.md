# Submission checklist — Nature Communications (Article) — Round 6 (2026-12-24)

| Item | Requirement | Status in this package |
|---|---|---|
| Manuscript file | editable text (docx + md) with title, authors, abstract, main text, references, figure legends, tables | `submission_package_nc/manuscript_NC.docx` + `.md` (also copied to `manuscript_nc/`) |
| Abstract | ≤150 words, no references | 147 words (whitespace count; `validation/wordcount_report.md`; limit 150) |
| Main text | ≤3,500 words (Introduction–Limitations; Methods not counted) | 3,118 words Introduction to end of Limitations (2,692 for Introduction + Results + Discussion; −10.0% vs `pre-round6-edit`; `validation/wordcount_report.md`); Methods 4,438 words separately |
| Methods | separate section after References | present; retrieval, screening, traceability, coding (interpretive only), price layering, EXP-1 to EXP-27, derived-data chain, compliance/ethics/AI/data |
| Display items | ≤8 main display items | Fig. 1–5 + Table 1 = 6 |
| Audits | citation + numbering | `validation/citation_audit.md` (72 refs; 0 uncited; Methods 71–72), `validation/numbering_audit.md` (ED Tables 1–27, ED Figs 1–4), citation/numbering scripts in `run_all.py` |
| Figures | vector PDF + 600 dpi PNG, colour-blind safe | `figures/Fig1–5.pdf/.png`; Extended Data: `ED_Fig1_supply_network`, `ED_Fig2_targeting_geometry`, `ED_Fig3_allocation_misallocation`, `ED_Fig4_PRISMA` |
| Figure legends | present with data provenance | in manuscript (Figs. 1–5; Extended Data Figs. 3–4 legends included) |
| Extended Data | referenced items attached | ED Figs. 1–4; ED Tables 1–27 in `extended_data/` (incl. ED 15C three-tier cost sensitivity, ED 21 interpretive labels, ED 22 archived acquisition-date check, ED 23 EXP-24 Landsat 9 cross-check, ED 24 EXP-19 majority-vote ensemble, ED 25 EXP-26 out-of-fold dose-matched controls, ED 26 EXP-25 large blocks and buffers, ED 27 EXP-27 validation-fold contamination) |
| References | numbered (Nature style) | 72 cited references; 38 DOI-bearing references verified via Crossref (`references_verified.csv`, 48 rows); remaining citations are primary legal, regulatory, statistical or institutional documents; `validation/reference_verification_round4.md` records one corrected attribution (Chichifoi et al. = arXiv:2512.13207 preprint, not a Scientific Reports article) |
| Claim traceability | every case number anchored | `validation/claim_traceability.csv` (58 rows: 50 verbatim, 4 derived, 4 count) → `validation/traceability_report.md` 58/58 PASS (100%); `data/field_tiers.md` defines source-verbatim vs interpretive tiers |
| Title | single title; 3 candidates + 2 Round-6 subtitle candidates listed separately (not applied) | `title_options.md` |
| Cover letter | fit, contributions ↔ literature gaps, declarations | `cover_letter_nc.md` (+ `.docx` in package) |
| Pre-response to reviewers | point-by-point + four pre-responses | `pre_response_to_reviewers.md`; `redteam_review.md`; `validation/citation_audit.md` (72 refs; 0 uncited; Methods citations now 71–72); `validation/numbering_audit.md` (ED Tables 1–27, ED Figs 1–4, Fig. 1–5 + Table 1) |
| Presubmission enquiry | optional | `presubmission_enquiry_nc.md` |
| Human items | only two remaining | `HUMAN_TASKS.md`: publish Zenodo archive and backfill DOI; confirm institutional ethics self-determination |
| Suggested reviewers | 5–8 with reasons, email clues, exclusion list | `suggested_reviewers_nc.md` (8 + alternates) |
| Data availability | open repository cited | GitHub `https://github.com/chenyongjingg/illicit-env-data-recon` (tag `v1.0`, includes records, code, three-city 1-km tables, derived-data README, validation); DOI-bearing Zenodo archive of the same release reserved as `[TODO: DOI]` immediately after the GitHub address (`ZENODO_GITHUB_RELEASE_STEPS.md`, `zenodo_metadata.json`, `illicit-env-data-recon_v1.0_zenodo.zip`); supplementary: Science Data Bank `10.57760/sciencedb.01dcm` (recorded there as restricted) |
| Code availability | repository + rebuild script | GitHub `https://github.com/chenyongjingg/illicit-env-data-recon` (tag `v1.0`); `run_all.py`, `requirements.txt` |
| Pre-registration | protocol dated | scoping protocol dated 2026-12-24 (`00_protocol/protocol.md`); no third-party timestamp claimed |
| Ethics | statement | statement present; institutional review not required (publicly available documents and data; no human participants; no personal data reported) |
| AI use statement | Nature Portfolio policy | in Methods + `statements/ai_use_statement.md` |
| Competing interests | statement | none declared |
| Author contributions | CRediT | present |
| Reporting summary | NC reporting summary form | draft mapped in `statements/reporting_summary_draft.md`; corresponding author completes the online form at submission |
| Frozen-facts guardrail | no numeric fact changed in Round 6 | `validation/frozen_facts_diff.md`: PASS (0 added/removed/changed; 14 de-duplication decreases only) |
| Human-coding status | declared | coding of interpretive fields only; they are exploratory and not used in the main results (stated in Methods and Limitations only); main numbers are source-verbatim and traceable (58/58) |

## Numbers traced to files

- Prices / counts: Table 1; `data/records_final.jsonl`, `data/expansion_records.csv`, `data/price_layers*.csv`, `experiments/EXP-4/results/unit_price_points_expanded.csv`, `analysis/price_layer_sensitivity.json`; `validation/claim_traceability.csv`.
- EXP-1/2/6/7/8/9/10/12: `experiments/EXP-*/results/`.
- EXP-14/15/16/18/19/21/22/23/24/25/26/27: `experiments/EXP-*/results/` (each with `headline.json` and run metadata where applicable); archived acquisition-date check: `experiments/_archive_sciencedb/nanjing/results/date_summary.csv`.
- Reproduce audit: `reproduce_report.md` (generated by `pipeline/reproduce_check.py`; 170 checks, all PASS).
- One-command rebuild: `python run_all.py --jobs 8`.
