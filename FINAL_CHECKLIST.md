# FINAL CHECKLIST — NC submission package (Round 6, branch `round3`)

Date: 2026-12-24. Manuscript: `submission_package_nc/manuscript_NC.docx` + `manuscript_NC.pdf` (+ `.md`). Baseline tag `pre-round6-edit` = `93176b5`; previous round baseline tag `pre-round5` = `43e91a8`.

## 1. Pipeline

| Check | Result |
|---|---|
| `python pipeline/frozen_facts.py diff` | **PASS** — distinct numeric tokens 468 = 468, IDs 19 = 19, citation sup groups 45 = 45, superscripts 92 = 92, DOIs 17 = 17, URLs 48 = 48, references 72 = 72; 0 added/removed/changed; 14 occurrence decreases are de-duplication only (`validation/frozen_facts_diff.md`) |
| `python pipeline/reproduce_check.py` | **170 PASS / 0 FAIL of 170** |
| `python pipeline/traceability.py` | **58 / 58 PASS (100%)** — 50 verbatim-anchored + 4 derived + 4 count rows |
| `python pipeline/citation_audit.py` | 72 references; 0 out-of-range, 0 uncited, main first-appearance 1..72, Methods continues at 71–72, 0 duplicate DOIs, 0 abstract citations; 33 lexical flags reviewed (33/33 OK, `validation/citation_manual_review.json`, new entry `main:64` `spc2026interp`) |
| `python pipeline/numbering_audit.py` | ED Tables 1–27 exist and all 27 cited; ED Figs 1–4 exist and are cited in ascending first-appearance order; main Fig. 1–5 + Table 1; **PASS** |
| Word-count audit (`validation/wordcount_report.md`) | abstract **147** (≤150); Introduction + Results + Discussion **2,692** vs 2,992 before (**−10.0%**); Intro to end of Limitations 3,118 vs 3,489 (**−10.6%**); Methods 4,438 (+1.0%; two reserved-DOI clauses + moved sentence) |
| Placeholders | `[TODO: DOI]` exactly 1, after the GitHub URL; `[UNVERIFIED]` 0; `{{` 0 |
| `python run_all.py --jobs 8` | one-command rebuild includes EXP-19, 24, 25, 26, 27, citation/numbering audits, traceability, package build (docx + pdf) |

## 2. Round-6 changes (language and structure only; science frozen)

- **De-AI-templating**: Introduction "Four results follow. First… Fourth…" → two connected narrative paragraphs; Discussion "Three gaps… First/Second/Third" → one paragraph pairing each gap with its contribution; international "Three qualifications…" → two narrative paragraphs; policy items (1)–(4) kept numbered, 1–2 sentences each, numbers duplicated from Results removed; em-dash insertions reduced; "the signature of" and "credible by construction" once each.
- **Qualifier de-duplication**: "not an estimated illicit premium" once (Results); layer-pooling statement once; "exploratory… not used as evidence" only in Methods and Limitations; "channels accessible to our protocol / bounded negative result / not a trend" once in Abstract and once in Results; Discussion price ranges and four scope conditions compressed (four conditions kept, one sentence each, no repeated prices).
- **Structural moves**: EXP-27 validation-fold result moved from Limitations (d) to two sentences at the end of the Results contamination subsection (Limitations keeps a one-sentence `(EXP-27)` pointer); Results price-paragraph expansion cases compressed to one sentence + ED pointer; supply-chain subsection trimmed to the "division of labour — external detection — repeat offending" thread, with the adjacent-configurations sentence moved to Methods (not deleted); Limitations six merged items kept, restatements of Results removed.
- **Closing paragraph** at the end of Discussion (57 words): compliance records are the supply chain of adaptation investment; environmental data integrity is part of adaptation infrastructure; transferability to carbon accounting, other environmental allowances and cross-border supply-chain verification. No new facts or numbers.
- **Abstract**: 147 words; first two sentences more direct (problem → falsifiable and priceable); same numbers; keeps 9/9, pooled 40.6 pp, four-times audit detection, bounded negative. **Title unchanged**; two subtitle candidates recorded for the authors' decision in `manuscript_ns/title_options.md` and not applied.
- **Earlier Round-5 fix retained**: Methods citations continue the main sequence at 71–72 (Gilardi et al. 2023; Ziems et al. 2024).

## 3. Data availability, Zenodo / GitHub release, human items

- Data availability (Methods): public GitHub repository `https://github.com/chenyongjingg/illicit-env-data-recon` (tag `v1.0`) is the primary route and includes the three-city 1-km cell tables, build code and `data/derived_data_README.md`; one reserved `[TODO: DOI]` follows the GitHub address. Science Data Bank `10.57760/sciencedb.01dcm` remains supplementary (restricted).
- `manuscript_ns/ZENODO_GITHUB_RELEASE_STEPS.md` + `manuscript_ns/zenodo_metadata.json`; archive bundle `submission_package_nc/illicit-env-data-recon_v1.0_zenodo.zip` (= `data_repository.zip`, byte-identical).
- `HUMAN_TASKS.md` (exactly two): (1) publish the Zenodo archive and backfill the DOI; (2) confirm the institutional ethics self-determination is valid.
- The two former placeholders remain resolved: GitHub repository public at tag `v1.0`; Methods Ethics "Institutional review was not required".
- Display items: 5 main figures + Table 1 = 6; ED Figs 1–4; ED Tables 1–27.

## 4. Deliverables

- `submission_package_nc/`: `manuscript_NC.docx`, `manuscript_NC.pdf`, `manuscript_NC.md`, `figures/` (Fig. 1–5 + ED Fig. 1–4), `extended_data/` (ED Tables 1–27 + CSVs), `statements/`, `cover_letter_nc.md/.docx`, `presubmission_enquiry_nc.md`, `suggested_reviewers_nc.md`, `submission_checklist_nc.md`, `title_options.md`, `pre_response_to_reviewers.md`, `redteam_review.md`, `ROUND3-6_SUMMARY.md`, `FINAL_CHECKLIST.md`, `HUMAN_TASKS.md`, `MANIFEST_SHA256.json`, `data_repository.zip`, `illicit-env-data-recon_v1.0_zenodo.zip`, `zenodo_metadata.json`, `ZENODO_GITHUB_RELEASE_STEPS.md`.
- `ROUND6_SUMMARY.md`: guardrail, edit list, word counts, checks, remaining human items.
