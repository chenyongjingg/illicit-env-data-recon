# illicit-env-data-recon

Code, de-identified data and experiment outputs for the manuscript:

> **The illicit market for environmental compliance records and its propagation into public allocation models**
>
> Yongjin Chen, Ziying Xue, and Songze Zhu, People's Public Security University of China

Submitted to *Science Advances* (Research Article). The study documents the recorded market for falsified environmental compliance records in China (53 coded public records: 40 base records plus 13 expansion cases), follows it into simulation-based allocation models (13 cities on 1-km grids, multi-objective priority rules, 500-m grids for five cities, cross-city audit budgets) and examines detection, repair and audit governance.

## Three tracks (25 December 2026)

- **Science Advances track (current):** `manuscript_sa/` holds the rebuilt manuscript (title above), its Methods and figure captions, 74 references, the Supplementary Materials (Supplementary Text, Figs. S1–S8, Tables S1–S38, Data S1–S10), the cover letter and submission checklists. New evidence: EXP-38 (legal-fee comparator, partial), EXP-39 (Tier-1 evidence audit), EXP-40 (non-China disclosure comparison). One-page summary: `SA_SUMMARY.md`; pre-submission status: `SA_SUBMISSION_READY.md`.
- **Nature Cities track (branch `nature-cities`):** `manuscript_cities/` holds the 13-city typology manuscript ("Data integrity as urban adaptation infrastructure: falsified compliance records and the allocation of cooling investment"), rebuilt in Round 7 (EXP-28 … EXP-36). One-page summary: `NATURE_CITIES_SUMMARY.md`.
- **Frozen fallback track (branch `round3`, backup branch `nc-revision`):** the Nature Communications submission — tag `pre-nature-cities` (commit `b5a7320`); `manuscript_ns/` holds the frozen manuscript. If the Nature Cities version is declined at initial screening, return to this frozen manuscript, make only small changes and submit to *npj Urban Sustainability*. Do not submit the city-rebuilt Nature Cities version directly to *npj Urban Sustainability*.

The frozen track's checks (`pipeline/reproduce_check.py` 170/170; `pipeline/traceability.py` 58/58), the Nature Cities checks (`pipeline/ncities_check.py` 47/47) and the Science Advances checks (`pipeline/sa_check.py`, `pipeline/sa_final_check.py`, `pipeline/sa_final_diff.py`) are independent; the manuscripts are built by `pipeline/manuscript_cities_build.py` and `pipeline/sa_build.py` respectively.

## Status

Public reproducibility archive cited in the Science Advances manuscript: this GitHub repository at tag `v1.0` and the Zenodo record, concept DOI https://doi.org/10.5281/zenodo.25627890 (resolves to the latest version; first version: https://doi.org/10.5281/zenodo.25627891), licence CC BY 4.0, downloadable without login. The Science Data Bank record `10.57760/sciencedb.01dcm` (registered 9 December 2026) is cited as a supplementary deposit recorded there as restricted; the three-city cell tables are included here.

## What is here

| path | what it is |
|---|---|
| `data/records_final.jsonl` | 40 base coded records (source-verbatim + interpretive fields; tiers in `data/field_tiers.md`) |
| `data/expansion_records.csv` | 14 de-duplicated expansion entries (13 new cases and one duplicate; quotes verified verbatim 14/14) |
| `data/records_src/RED-*.txt` | verbatim evidence packets per record (assembled from the stored snapshots) |
| `data/price_layers*.csv`, `data/analysis/` | layered price tables (price layer vs proceeds layer; never pooled), mechanism matrix, enforcement events |
| `data/cases/` | case files (timeline, roles, price points, verbatim quotes) |
| `data/derived_data_README.md` | derivation of the three-city 1-km cell tables (Landsat 8 scene IDs and dates, GHSL R2023A epoch 2020, 1-km aggregation chain, vulnerability definition) |
| `data/field_tiers.md` | source-verbatim (Tier 1) vs interpretive (Tier 2) fields |
| `data/raw_snapshot_manifest.json` | URL, retrieval time, SHA-256 of the 135 stored snapshots (raw pages are not redistributed; see `NOT_REDISTRIBUTED.md`) |
| `validation/claim_traceability.csv`, `validation/traceability_report.md` | every case number in Abstract and main text mapped to record ID, doc ID, quote span, snapshot SHA-256 and URL (58/58 PASS) |
| `validation/reference_verification_round4.md` | verification record of the Round-4 references |
| `experiments/EXP-1 … EXP-24` | experiment code, result CSVs/JSON and run metadata (EXP-19 majority-vote ensemble; EXP-21 out-of-fold primary; EXP-24 Landsat 9 cross-check; etc.) |
| `experiments/_archive_sciencedb/` | archived 1-km cell tables for Nanjing, Beijing and Shanghai, build code, checksums, `DERIVED_DATA_README.md` |
| `pipeline/` | retrieval/coding/analysis pipeline, figure builders, `reproduce_check.py`, `traceability.py`, `manuscript_ns_build.py`, package builders, `zenodo_upload.py` |
| `run_all.py` | one-command rebuild (`python run_all.py --jobs 8`; heavy experiments are reused when outputs exist) |
| `manuscript_ns/`, `manuscript_nc/` | manuscript source (markdown + docx), figures (5 main, 4 Extended Data), Extended Data Tables 1–27, statements (incl. `reporting_summary_draft.md`), cover letter, checklists |
| `reproduce_report.md` | reproduction audit generated by `pipeline/reproduce_check.py` (170 checks, all PASS) |
| `ROUND4_SUMMARY.md`, `REVISION_LOG.md`, `FINAL_CHECKLIST.md`, `HUMAN_TASKS.md` | round summary, change log, checklist, human-dependent items |

## Checks

```bash
python pipeline/reproduce_check.py   # 170 checks: manuscript numbers vs result files -> PASS 170 / 0 FAIL
python pipeline/traceability.py      # 58/58 case numbers; needs the working tree with 01_raw/ and data/corpus/ (see NOT_REDISTRIBUTED.md)
```

## What is not here

Raw third-party web pages (`01_raw/`), their cleaned text (`data/corpus/`), the PII key and the raw satellite/GHSL rasters are not redistributed — see `NOT_REDISTRIBUTED.md` for the list and for what is retained instead (URLs, hashes, quote spans, derived cell tables).

## Licence

Code: MIT License (`LICENSE`). Data, codebooks, coded tables, figures and manuscript: Creative Commons Attribution 4.0 International (`LICENSE-CC-BY-4.0.txt`; summary in `LICENSE_DATA.txt`). Public regulatory and judicial documents remain subject to their original terms.

## Citation

See `CITATION.cff`. Please cite the manuscript and this repository (tag `v1.0`).

## Contact

Songze Zhu (corresponding author), People's Public Security University of China, Beijing 100038, China — 20196846@ppsuc.edu.cn

## Three-track submission note (Round 8, branch `sa-revision`, 25 December 2026)

This repository now carries three submission tracks:

- **Science Advances (first submission; this branch `sa-revision`):** `manuscript_sa/` (main text `manuscript_sa.md` + docx/pdf, `supplementary_materials.pdf/.docx/.md`, figures, captions), `submission_package_sa/`, `SA_SUMMARY.md`. Build: `python pipeline/sa_build.py`; checks: `python pipeline/sa_check.py` (57/57).
- **Fallback A — criminology-led version:** if Science Advances declines at initial screening, the authors may choose, on the reviewers’ points, a criminology-led rebuild for *Crime Science* (not prepared here).
- **Fallback B — frozen manuscript:** tag `pre-sa` (= `a34fbdb`; branch `nature-cities` at that commit; the frozen Nature Communications manuscript is at tag `pre-nature-cities`, `nc-revision` untouched) for *npj Urban Sustainability* after small revisions.

Do not mix the three versions in one submission.
