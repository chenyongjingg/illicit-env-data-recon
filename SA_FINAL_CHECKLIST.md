# SA FINAL CHECKLIST — Science Advances submission, final-fix + submission-ready round (updated after the DOI/AI-statement close-out)

Date: 25 December 2026. Branch `sa-revision`. Guardrail tag `pre-sa-final-fix` = `73898f9`; freeze tag `sa-submission-v1` at the final commit of this round; GitHub tag `v1.0` = release snapshot = Zenodo record 25629276 (v1.0.2). Science content frozen: no experiment added or removed; no price, sample size, effect size, CI, p value, city count, case count, figure/table datum or citation changed.

## 1. Funding and competing interests — PASS
- Grant record: 30 files of the earlier builds list **National Social Science Fund of China, Youth Program (25CSH113)**; the Round-8 SA "no specific grant" sentence was that build's error. SA Acknowledgments: "**Funding.** This research was supported by the National Social Science Fund of China, Youth Program (25CSH113)." (present once in md/docx/pdf). Cover letter, HUMAN_TASKS, submission checklist consistent. Competing interests: none declared.

## 2. AI use and ethics statements — PASS (zero [TODO])
- Both statements sit in the **Acknowledgments block** (thanks → Funding → Author contributions → Competing interests → Data and materials availability → Ethics → AI use → Figure captions). The Methods subsection is renamed "Compliance and reproducibility" and points to them.
- **AI use**: AI assistants accessed through the Claude Code command-line interface (Anthropic), used for retrieval/screening support, first-pass coding of interpretive fields (two passes and arbitration by separate model contexts), drafting and editing of parts of the text, writing and executing analysis scripts, and recomputation of values. **Model named: "The model used was `deepseek-v4-flash` (DeepSeek), accessed through the Claude Code command-line interface (Anthropic); the model identifier is recorded in the project session transcripts."** The earlier `[TODO: model version]` placeholder was removed (no guessed version string). LLMs are not authors; all outputs reviewed by the authors, who take full responsibility; figures code-generated.
- **Ethics**: institutional review not required (institutional self-determination); publicly available documents and publicly available environmental data only; no human participants; no personal data; no account created, no seller contacted, no .onion host visited; darknet/Telegram limited to public indexes and previews; falsified only where a regulator, procuratorate or court made a finding; no exemption/approval number claimed. Author confirmation: HUMAN_TASKS item 1.
- **Cover letter consistency**: §Declarations carries the same funding sentence, the same ethics sentence, the AI sentence pointing to "(see Acknowledgments, \"AI use\")", and the Zenodo concept DOI. `submission_checklist_sa.md` updated.

## 3. Terminology consistency (price layers) — PASS
- Introduction and Results/Methods/Fig. 2 caption: "recorded illegal gains attributed in the enforcement documents"; layers not pooled.
- Abstract last sentence: "Detection and repair depend on independent data streams for effective governance." (abstract 142 words ≤150). "(Table S37)" pointer added. Closing lines untouched.

## 4. Data availability, GitHub tag v1.0 and Zenodo DOI — PASS (publicly resolvable)
- **Zenodo**: latest version record **25629276** (v1.0.2, published 25 December 2026), version DOI **10.5281/zenodo.25629276**; **concept DOI 10.5281/zenodo.25627890** resolves to the latest version (Zenodo API `/api/records/25627890` returns record 25629276). Earlier versions: v1.0 = 25627891; v1.0.1 = 25629176. File `illicit-env-data-recon_v1.0_zenodo.zip`: publicly downloadable without login, content-md5 = local zip md5 (see `manuscript_sa/zenodo_deposition.json`); licence CC BY 4.0 / MIT for code.
- **DOI in the manuscript**: Data and materials availability reads "A DOI-bearing Zenodo archive of this release is available at https://doi.org/10.5281/zenodo.25627890." — 1 occurrence in md/docx/pdf, after the GitHub address; `[TODO: DOI]` count 0. Cover letter same DOI. README.md, CITATION.cff (v1.0.2), data/derived_data_README.md §5 and the Supplementary Materials carry the DOI; no "reserved" wording remains.
- **GitHub** `chenyongjingg/illicit-env-data-recon` public; annotated tag **`v1.0`** = release snapshot = Zenodo archive: 1001 zip entries (1000 files + `MANIFEST_SHA256.json`) = git tree minus `.gitattributes`; content sha equal for all 1001 entries; manifest 1000/1000. Zenodo working files (deposition/digest) are kept outside the archive.
- **ScienceDB** `10.57760/sciencedb.01dcm` stated only as restricted supplementary deposit; public access via GitHub + Zenodo. Details: `manuscript_sa/ZENODO_backfill_checklist.md`, `manuscript_sa/zenodo_deposition.json`.

## 5. References — one-by-one verification — PASS (74/74)
`validation/reference_verification_sa.md` / `.csv`: 40 Crossref, 6 arXiv API, 1 publisher PDF (zhang2022), 26 stored snapshot, 1 live URL (xian2017); 0 unverified. References numbered 1..74 contiguously by first appearance; 74/74 cited; abstract has no citation.

## 6. PDF / docx rendering and Supplementary numbering — PASS
- `manuscript_sa.docx` + `manuscript_sa.pdf` (18 pp); `supplementary_materials.pdf` (72 pp), `.docx`, `.md`.
- `pipeline/sa_final_check.py` **46/46 PASS**: ¥ 66 = 66; °C 22 = 22; δ 14 = 14; I²; 10⁻⁴; 25CSH113; deepseek-v4-flash; concept DOI 10.5281/zenodo.25627890 render in docx and pdf; zero `[TODO]` in md/docx/pdf; no "??"/U+FFFD; docx embeds 6 figures; 14 PNG ≥300 dpi + 14 vector PDFs; zero "Extended Data" in main text and SM; κ 7× in SM; Tables S1–S38, Figs. S1–S8, Data S1–S10 complete and every Supplementary pointer resolves; references 1..74 contiguous; abstract 142 words; main text 4,666 words; Methods 1,868 words; Supplementary Text 4,473 words.

## 7. Reproduction, traceability, claims — PASS
| check | result |
|---|---|
| `pipeline/reproduce_check.py` | 170 / 170 PASS |
| `pipeline/traceability.py` | 58 / 58 PASS (50 verbatim + 4 derived + 4 count) |
| `pipeline/ncities_check.py` | 47 / 47 PASS |
| `pipeline/sa_check.py` | 58 / 58 PASS |
| `pipeline/sa_final_diff.py` | PASS |
| `pipeline/sa_final_check.py` | 46 / 46 PASS |
| `[UNVERIFIED]` in manuscript | 0 |
| `[TODO]` in manuscript (md/docx/pdf) | 0 |

## 8. Deliverables (submission_package_sa/)
`manuscript_sa.docx`, `manuscript_sa.pdf`, `manuscript_sa.md`; `supplementary_materials.pdf/.docx/.md`; `figures/`; `supplementary/` (Data S1–S10); `cover_letter_sa.md/.docx`; `plain_language_summary.md/.docx`; `suggested_reviewers_sa.md`; `pre_response_sa.md`; `submission_checklist_sa.md`; `title_options_sa.md`; `SA_SUMMARY.md`; `SA_FINAL_CHECKLIST.md`; `SA_SUBMISSION_READY.md`; `redteam_sa.md`; `HUMAN_TASKS.md`; `zenodo_metadata_sa.json`; `zenodo_deposition.json`; `ZENODO_backfill_checklist.md`; `illicit-env-data-recon_v1.0_zenodo.zip` + `data_repository.zip`; `validation/` reports; `MANIFEST_SHA256.json`.

## 9. Remaining human items (`HUMAN_TASKS.md`, one item)
1. Confirm the institutional ethics self-determination is valid (no exemption/approval number claimed).

**Freeze:** `sa-submission-v1` on the final commit of `sa-revision`; GitHub tag `v1.0` = release snapshot = Zenodo record 25629276 (concept DOI 10.5281/zenodo.25627890).
