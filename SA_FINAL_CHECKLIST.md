# SA FINAL CHECKLIST — Science Advances submission, final-fix + submission-ready round

Date: 25 December 2026. Branch `sa-revision`. Guardrail tag `pre-sa-final-fix` = `73898f9`; submission snapshot commit `d1ace13` (= GitHub tag `v1.0` = Zenodo record 25627891); freeze tag `sa-submission-v1` at the final commit of this round. Science content frozen: no experiment added or removed; no price, sample size, effect size, CI, p value, city count, case count, figure/table datum or citation fact changed. Numeric/citation diff `validation/sa_final_diff.md` = PASS (1,270 numeric tokens = 1,270; 40 citation groups = 40; 19 DOIs = 19; 49 URLs = 49; reference order identical after removing the authorised changes: funding/attribution/abstract sentence/(Table S37)/DOI backfill and the move of the Ethics and AI statements).

## 1. Funding and competing interests — PASS
- Grant record: 30 files of the earlier builds list **National Social Science Fund of China, Youth Program (25CSH113)**; the Round-8 SA "no specific grant" sentence was that build's error. SA Acknowledgments: "**Funding.** This research was supported by the National Social Science Fund of China, Youth Program (25CSH113)." (present once in md/docx/pdf). Cover letter, HUMAN_TASKS, submission checklist, SA_SUMMARY aligned. Competing interests: none declared.

## 2. AI use and ethics statements — PASS
- Both statements now sit in the **Acknowledgments block** of the back matter (after Competing interests, before Data and materials availability? order rendered: thanks → Funding → Author contributions → Competing interests → Data and materials availability → Ethics → AI use → Figure captions). The Methods subsection is renamed "Compliance and reproducibility" and points to them.
- **AI use**: AI assistants accessed through the Claude Code command-line interface (Anthropic), used for retrieval/screening support, first-pass coding of interpretive fields (two passes and arbitration by separate model contexts), drafting and editing of parts of the text, writing and executing analysis scripts, and recomputation of values; model identifier recorded in session transcripts `deepseek-v4-flash`; exact version **`[TODO: model version]`** (not confirmed, not invented; HUMAN_TASKS item 1); LLMs not authors; all outputs reviewed by the authors, who take full responsibility for accuracy, completeness and compliance; figures code-generated (matplotlib; Fig. 1 schematic is not generative-AI imagery). Language editing and literature search not separately declared.
- **Ethics**: institutional review not required (institutional self-determination); publicly available documents and publicly available environmental data only; no human participants; no personal data; no account created, no seller contacted, no hidden-service (.onion) host visited; darknet/Telegram limited to public indexes and previews; falsified only where a regulator, procuratorate or court made a finding; administrative findings distinguished from criminal convictions; no exemption/approval number claimed.
- **Cover letter consistency**: §Declarations carries the same funding sentence, the same ethics sentence, the AI sentence pointing to "(see Acknowledgments, \"AI use\")", and the Zenodo DOI. `submission_checklist_sa.md` updated to the Acknowledgments positions.

## 3. Terminology consistency (price layers) — PASS
- Introduction: "the fee a supplier charges; **recorded illegal gains attributed in the enforcement documents**"; Results/Methods/Fig. 2 caption: "recorded illegal gains attributed in the enforcement documents"; no "beneficiary earns / accruing to the beneficiary" left; layers not pooled.
- Abstract last sentence: "Detection and repair depend on independent data streams for effective governance." (abstract 142 words ≤150). "(Table S37)" pointer added. Closing lines untouched.

## 4. Data availability, GitHub tag v1.0 and Zenodo DOI — PASS (DOI published and backfilled)
- **Zenodo record 25627891** published 25 December 2026: DOI **10.5281/zenodo.25627891** (concept DOI 10.5281/zenodo.25627890); `https://doi.org/10.5281/zenodo.25627891` resolves (302 → https://zenodo.org/records/25627891, 200). File `illicit-env-data-recon_v1.0_zenodo.zip`: 33,025,900 bytes, md5 `68fa107847463d217cc4d7f85daa5e50` = local zip md5 = Zenodo content-md5; public content URL returns 200 without login. Licence CC BY 4.0 (record metadata, package files); MIT for code.
- **DOI backfilled**: Data and materials availability reads "A DOI-bearing Zenodo archive of this release is available at https://doi.org/10.5281/zenodo.25627891." — 1 occurrence in md/docx/pdf, after the GitHub address; `[TODO: DOI]` count 0. Cover letter same DOI.
- **GitHub** `chenyongjingg/illicit-env-data-recon` public; annotated tag **`v1.0` → commit `d1ace13`** (submission snapshot) = Zenodo archive: zip entries 1001 = git blobs 1002 minus `.gitattributes`; content sha equal for all 1001 zip entries; `MANIFEST_SHA256.json` matches git blobs 1000/1000; includes 53 records, codebooks, price tables, 13-city 1-km tables with provenance, five-city 500-m grids, OSM facility inputs, analysis scripts EXP-1–EXP-40, README, LICENSE, CITATION.cff, NOT_REDISTRIBUTED.md. Post-release doc-only notes (HUMAN_TASKS, SA_SUBMISSION_READY, reference verification record) are on GitHub `main` after the tag; tag `v1.0` was not moved after the archive was published.
- **ScienceDB** `10.57760/sciencedb.01dcm` stated only as restricted supplementary deposit; public access via GitHub + Zenodo. Details: `manuscript_sa/ZENODO_backfill_checklist.md`, `manuscript_sa/zenodo_deposition.json`.

## 5. References — one-by-one verification — PASS (74/74)
`validation/reference_verification_sa.md` / `.csv` (generated by `pipeline/reference_check_sa.py`):
- 40 via **Crossref** works/<DOI> (title-word overlap, first-author surname, year with online-first tolerance; journal/volume/page noted);
- 6 via **arXiv API** (szegedy2014, goodfellow2015, shafahi2018, turner2019, koh2017, chichifoi2025);
- 1 via **publisher PDF** (zhang2022, 公共行政评论; PDF fetched, journal/topic keywords present);
- 26 via **stored snapshot** (`data/raw_snapshot_manifest.json` + `01_raw/` file sha256; URLs = regulatory, judicial, press and darknet items);
- 1 via **live URL** (xian2017, MEE notice; page contains the Xi'an data-falsification notice keywords).
- 0 unverified, 0 failed. References numbered 1..74 contiguously by first appearance; 74/74 cited; abstract has no citation.

## 6. PDF / docx rendering and Supplementary numbering — PASS
- `manuscript_sa.docx` + `manuscript_sa.pdf` (18 pp); `supplementary_materials.pdf` (72 pp), `.docx`, `.md`.
- `pipeline/sa_final_check.py` **47/47 PASS**: ¥ 66 = 66; °C 22 = 22; δ 14 = 14; I²; 10⁻⁴; 25CSH113; deepseek-v4-flash; 10.5281/zenodo.25627891; `[TODO: model version]` — all rendered in docx and pdf; no "??"/U+FFFD; docx embeds 6 figures; 14 PNG ≥300 dpi + 14 vector PDFs; zero "Extended Data" in main text and SM; κ 7× in SM; Tables S1–S38 (38 headings), Figs. S1–S8, Data S1–S10 (10 CSV); every Supplementary pointer outside the SM list resolves (incl. Table S37); references 1..74 contiguous.
- Abstract 142 words; main text (Introduction → Limitations) 4,666 words; Materials and Methods 1,868 words (after moving Ethics/AI statements to the Acknowledgments); Supplementary Text 4,473 words.

## 7. Reproduction, traceability, claims — PASS
| check | result |
|---|---|
| `pipeline/reproduce_check.py` | 170 / 170 PASS |
| `pipeline/traceability.py` | 58 / 58 PASS (50 verbatim + 4 derived + 4 count) |
| `pipeline/ncities_check.py` | 47 / 47 PASS |
| `pipeline/sa_check.py` | 57 / 57 PASS |
| `pipeline/sa_final_diff.py` | PASS |
| `pipeline/sa_final_check.py` | 47 / 47 PASS |
| `[UNVERIFIED]` in manuscript | 0 |
| `[TODO]` in manuscript | 1: `[TODO: model version]` (authorised; HUMAN_TASKS item 1) |

## 8. Deliverables (submission_package_sa/)
`manuscript_sa.docx`, `manuscript_sa.pdf`, `manuscript_sa.md`; `supplementary_materials.pdf/.docx/.md`; `figures/`; `supplementary/` (Data S1–S10); `cover_letter_sa.md/.docx`; `plain_language_summary.md/.docx`; `suggested_reviewers_sa.md`; `pre_response_sa.md`; `submission_checklist_sa.md`; `title_options_sa.md`; `SA_SUMMARY.md`; `SA_FINAL_CHECKLIST.md`; `SA_SUBMISSION_READY.md`; `redteam_sa.md`; `HUMAN_TASKS.md`; `zenodo_metadata_sa.json`; `zenodo_deposition.json`; `ZENODO_backfill_checklist.md`; `illicit-env-data-recon_v1.0_zenodo.zip` + `data_repository.zip`; validation reports; `MANIFEST_SHA256.json` (verified at build).

## 9. Remaining human items (`HUMAN_TASKS.md`, two items)
1. Confirm the AI model name and exact version and replace `[TODO: model version]` (only remaining `[TODO]` in the manuscript; authorised placeholder).
2. Confirm the institutional ethics self-determination is valid.

**Freeze:** `sa-submission-v1` on the final commit of `sa-revision`; GitHub tag `v1.0` = Zenodo archive at submission snapshot `d1ace13`.
