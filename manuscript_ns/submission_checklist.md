# Submission checklist — Nature Sustainability (Article)

| Item | Requirement | Status in this package |
|---|---|---|
| Manuscript file | editable text (docx/md) with title, authors, abstract, main text, references, figure legends, tables | `manuscript_ns/manuscript_NS.docx` (+ `manuscript_ns.md`) |
| Abstract | ≤150 words, no references | 141 words (checked by `pipeline/manuscript_ns_build.py`) |
| Main text | ~≤3,500 words excluding Methods, references, legends | 2,925 words (Introduction–Limitations) |
| Methods | separate section after main text | present (1,998 words), includes all four experiments |
| Display items | ≤6 | Fig. 1–5 + Table 1 = 6 |
| Figures | vector PDF/PNG 600 dpi, 5–7 pt fonts, colour-blind safe | `manuscript_ns/figures/Fig1–5.pdf/.png` (600 dpi PNG, vector PDF) |
| Figure legends | present, with data provenance | in manuscript |
| Extended Data | referenced items attached | ED Fig. 1; ED Tables 1–8 in `manuscript_ns/extended_data/` |
| References | numbered (Nature style), verified | 63 refs; 41 peer-reviewed verified via Crossref (`references_verified.csv`); 27 grey primary-case sources; 2 secondary sources labelled in text |
| Title | single title; 3 candidates listed separately | `manuscript_ns/title_options.md` |
| Cover letter | fit, contributions, declarations | `manuscript_ns/cover_letter_ns.md` |
| Presubmission enquiry | optional short note | `manuscript_ns/presubmission_enquiry.md` |
| Suggested reviewers | 5–8 with reasons; exclusions | `manuscript_ns/suggested_reviewers_ns.md` |
| Data availability | repository + DOI | `[TODO: DOI]`; package built by `pipeline/make_repository_package.py` |
| Code availability | repository + DOI + rebuild script | `[TODO: DOI]`; `run_all.py`, `requirements.txt` |
| Pre-registration | timestamp | protocol date 2026-12-24; third-party timestamp `[TODO: OSF/Zenodo]` |
| Ethics | statement + IRB | statement present; approval `[TODO: IRB number]` |
| AI use statement | Nature Portfolio policy | present in Methods + `statements/ai_use_statement.md` |
| Competing interests | statement | none declared |
| Author contributions | CRediT | present |
| Reporting summary | Nature Portfolio reporting summary | **[TODO: complete the journal's reporting-summary form at submission]** |
| Human-coding status | declared | LLM-only coding disclosed; mechanism scores exploratory; human protocol included |

## Checks run

- Word counts: `manuscript_ns/build/build_report.json`.
- Numbers ↔ data consistency: derived price table (`experiments/EXP-4/results/unit_price_points_expanded.csv`), EXP-1/2/3 summaries; figure data sources listed in legends.
- References: `manuscript_ns/references_verified.csv` (41/41 Crossref 200).
- Placeholders remaining: 3 (`[TODO: DOI]`, `[TODO: IRB]`, `[TODO: OSF/Zenodo]`) — all require human action, listed in `HUMAN_TASKS.md`.
