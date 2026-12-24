# ROUND 6 SUMMARY — pre-submission language and structure copy-edit

Date: 2026-12-24. Baseline tag `pre-round6-edit` = `93176b5` (branch `round3`). Science content frozen: no number, price, sample size, CI, p value, experiment design, citation number or declaration was changed; only sentences were rewritten, de-duplicated, moved or compressed.

## 0. Guardrail — numeric fingerprint built before editing

- New `pipeline/frozen_facts.py` (`before` | `after` | `diff`). It extracts from `manuscript_ns/manuscript_ns.md`: numeric tokens (after removing `<sup>` citation tags; superscript groups are counted separately), record/expansion IDs (`RED-*`, `EXP-R*`, `CASE-*`), citation superscript groups and numbers, DOIs, URLs, reference-list count and contiguity, and section word counts.
- `validation/frozen_facts_before.json` (taken at `pre-round6-edit`) — 1,481 numeric tokens (468 distinct), 28 IDs, 45 sup groups, 92 superscripts, 17 DOIs, 48 URLs, 72 references.
- `validation/frozen_facts_after.json` — 1,463 numeric tokens (468 distinct), 28 IDs, 45 sup groups, 92 superscripts, 17 DOIs, 48 URLs, 72 references.
- `validation/frozen_facts_diff.md`: **RESULT: PASS** — the set of distinct facts is identical; no token, ID, citation number/group, DOI or URL was added, removed or changed. The only token-count decreases (14 tokens) are de-duplication: each token is still present elsewhere in the manuscript. Any added or removed token was fixed by rewording (e.g. `EXP-1 (a sensitivity)` instead of `EXP-1, a sensitivity`, one `Extended Data Table 27` mention only) rather than by relaxing the check.

## 1. De-AI-templating (structure and connectives)

- **Introduction**: the "Four results follow. First… Fourth…" list is gone; the results are carried by two connected paragraphs (a "Here we quantify…" paragraph followed by "A multi-city, multi-model simulation then shows… Finally, we evaluate…"), with at most one explicit "Finally" enumeration.
- **Discussion**: "Three gaps… First/Second/Third" replaced by one paragraph (4–6 sentences) in which each of the three gaps is paired with its contribution ("Our contribution answers three gaps. …").
- **International paragraph**: "Three qualifications follow… First/Second/Third" removed; rewritten as two narrative paragraphs without numbering.
- **Policy implications**: items (1)–(4) stay numbered; each is one to two sentences; numbers already given in Results (23.6%, recovery amounts) are no longer repeated there.
- Em-dash insertions reduced throughout (parentheses, colons, commas); "the signature of" once, "credible by construction" once.

## 2. De-duplication of qualifiers

- "not an estimated illicit premium" — once, in Results.
- "never pool the layers" / "layers are not pooled" — one place only.
- "interpretive fields are exploratory and not used as evidence in the main results" — Methods and Limitations only; removed from Discussion and from the Results supply-chain subsection.
- "channels accessible to our protocol / bounded negative result / not a trend" — once in Abstract and once in Results; Limitations gives no detail (the subsection is retitled "No evidence of a training-data market in accessible channels").
- Discussion price ranges and the four-conditions paragraph compressed: the four conditions remain, one sentence each, with no repeated price numbers.

## 3. Structural moves

- **EXP-27** validation-fold result moved out of Limitations (d) to two sentences at the end of the Results contamination subsection; Limitations (d) keeps a one-sentence pointer `(EXP-27)`.
- **Results price paragraph** expansion cases (EXP-R11/R12/R13/R14 etc.) compressed to one sentence with the Extended Data pointer.
- **Supply-chain subsection** (Shanghai, Linfen, Xi'an, Shanxi) trimmed to the thread "division of labour — external detection — repeat offending"; the sentence on adjacent configurations (location and geospatial data; unauthorised export of environmental and meteorological data; Extended Data Table 4) moved to Methods, not deleted.
- **Limitations** keeps its six merged items; restatements of Results deleted (details point back to Results).

## 4. Discussion closing paragraph and abstract

- Closing paragraph added at the end of Discussion (57 words): compliance records are the supply chain of adaptation investment; environmental data integrity is part of adaptation infrastructure; transferability to carbon accounting, other environmental allowances and cross-border supply-chain verification. No new facts or numbers.
- Abstract: 147 words (≤150); first two sentences tuned to the problem statement and to "falsifiable and priceable"; same numbers; keeps 9/9, pooled 40.6 pp, four-times audit detection and the bounded negative.
- Title unchanged. Two subtitle candidates are recorded for the authors' decision in `manuscript_ns/title_options.md` ("Subtitle candidates (Round 6)") and are not applied.

## 5. Word counts (`validation/wordcount_report.md`)

Method: whitespace tokens after stripping `<sup>` tags and heading markers, `pipeline/frozen_facts.py` counter.

| section | before | after | change |
|---|---:|---:|---:|
| Abstract (limit 150) | 142 | 147 | +3.5% |
| Introduction | 490 | 443 | −9.6% |
| Results | 1,933 | 1,744 | −9.8% |
| Discussion | 569 | 505 | −11.2% |
| Limitations | 497 | 426 | −14.3% |
| **Introduction + Results + Discussion** | **2,992** | **2,692** | **−10.0%** |
| Introduction to end of Limitations | 3,489 | 3,118 | −10.6% |
| Methods (not in the main-text limit) | 4,394 | 4,438 | +1.0% (two reserved-DOI clauses + moved sentence) |

## 6. Data availability, Zenodo / GitHub release, human tasks

- Data availability (Methods): the public GitHub repository `https://github.com/chenyongjingg/illicit-env-data-recon` (tag `v1.0`) is followed by one reserved `[TODO: DOI]` for the DOI-bearing Zenodo archive of the same release. Same reserved line appended to `manuscript_ns/statements/data_code_availability.md` and `data/derived_data_README.md`.
- `manuscript_ns/ZENODO_GITHUB_RELEASE_STEPS.md`: steps for (A) GitHub–Zenodo webhook (enable repository on Zenodo, create GitHub Release for tag `v1.0` with attachment `illicit-env-data-recon_v1.0_zenodo.zip`) and (B) manual upload; DOI backfill and rebuild commands; checks after backfill.
- `manuscript_ns/zenodo_metadata.json`: title, description, creators (Chen Yongjin; Xue Ziying; Zhu Songze), keywords, licence CC BY 4.0, version, related identifiers (Science Data Bank `10.57760/sciencedb.01dcm`; GitHub repository). `pipeline/zenodo_upload.py` now reads this file.
- `submission_package_nc/illicit-env-data-recon_v1.0_zenodo.zip` is a byte-identical copy of `data_repository.zip` built from the repository stage.
- `pipeline/reproduce_check.py` placeholder rule now requires exactly one reserved `[TODO: DOI]` after the GitHub URL, and accepts a backfilled `10.5281/zenodo.*` DOI in its place.
- `HUMAN_TASKS.md` lists exactly two items: (1) publish the Zenodo archive and backfill the DOI; (2) confirm the institutional ethics self-determination is valid (no review required; publicly available documents and data; no human participants; no personal data).
- Cover letter synced to the refined abstract wording (numbers frozen); `pre_response_to_reviewers.md` content unchanged, only paragraph pointers synced (international paragraph quote; "Limitations (f)").

## 7. Checks after editing

| check | result |
|---|---|
| `pipeline/frozen_facts.py diff` | **PASS** — 0 added/removed/changed facts; 14 de-duplication decreases only |
| `pipeline/reproduce_check.py` | **170 PASS / 0 FAIL** |
| `pipeline/traceability.py` | **58 / 58 PASS** (50 verbatim + 4 derived + 4 count) |
| `pipeline/citation_audit.py` | 72 references; 0 out-of-range; 0 uncited; first-appearance 1..72; Methods 71–72; 33/33 lexical flags reviewed OK (new entry `main:64` `spc2026interp`) |
| `pipeline/numbering_audit.py` | ED Tables 1–27 exist and cited; ED Figs 1–4 ascending; main Fig. 1–5 + Table 1; PASS |
| `[UNVERIFIED]` in manuscript | 0 |
| `[TODO: DOI]` in manuscript | 1 (after the GitHub URL) |

## 7b. Defect found and fixed at final check

`pipeline/frozen_facts.py` `diff` left an `open(wordcount_report.md, "w")` handle over from an earlier inline version, so every `diff` run truncated `validation/wordcount_report.md`; it was removed, the report was regenerated by `pipeline/wordcount_report.py` (1,639 bytes) and `diff` was rerun without touching it. The packages and the GitHub repository were rebuilt after this fix.

## 8. Deliverables and remaining human items

- `submission_package_nc/manuscript_NC.docx`, `manuscript_NC.pdf`, `manuscript_NC.md`, cover letter, checklists, `illicit-env-data-recon_v1.0_zenodo.zip`, `zenodo_metadata.json`, `ZENODO_GITHUB_RELEASE_STEPS.md`, `ROUND6_SUMMARY.md`, `MANIFEST_SHA256.json`.
- GitHub `chenyongjingg/illicit-env-data-recon` (public): updated to the Round-6 snapshot and annotated tag `v1.0` moved to the new commit (pre-submission; the tag is the release the Zenodo record will archive). Tag `v1.0` is moved to the tip commit on top of `b44974a` (the Round-6 snapshot commit) after the byte-exact storage step below. The repo now carries `.gitattributes` (`* -text`) and files stored byte-exactly, so `MANIFEST_SHA256.json` (729 entries) verifies against git blobs, the GitHub archive and the Zenodo zip in any clone (before this, CRLF→LF normalisation made 202 of 400 sampled manifest hashes mismatch the git-stored bytes). Verified: tag → tip commit; 7 sampled raw files incl. `manuscript_ns.md` match the manifest; no `01_raw`/PII paths; 822 tree entries.
- Remaining human items: exactly the two in `HUMAN_TASKS.md`.
