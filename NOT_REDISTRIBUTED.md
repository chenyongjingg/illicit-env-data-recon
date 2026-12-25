# Artifacts not redistributed here

This repository (and the accompanying archive `data_repository.zip`) is the de-identified reproducibility subset of the study's working tree. The withheld items and why each is withheld:

| withheld item | size | reason |
|---|---|---|
| `01_raw/` — raw snapshots of third-party public web pages (court, regulator, news, international, Ahmia index, Telegram public previews, e-commerce, security), 135 snapshots, 297 files | ≈ 18 MB | Third-party pages are not redistributed. Every snapshot's URL, retrieval time, HTTP status and SHA-256 are in `data/raw_snapshot_manifest.json` (135 rows) and `data/corpus_index.json` (125 rows); the coded records cite the documents by doc ID. |
| `data/corpus/` — whitespace-normalised plain text of 127 stored snapshots (derived from `01_raw/`) | ≈ 2.3 MB | Derived from the third-party pages above; not redistributed for the same reason. The exact quote, character span (start–end into the normalised text), URL and SHA-256 of every reported case number are recorded in `validation/claim_traceability.csv`; `pipeline/traceability.py` re-verifies spans and snapshot hashes only in the working tree that holds `01_raw/` and `data/corpus/` (it exits with a message when these are absent). `pipeline/reproduce_check.py` (156 checks) runs without them. |
| `data/pii/` — pseudonym key (empty directory in the working tree; never populated) | 0 | PII handler; never shipped. PII audit output is in `data/audit/pii_scan.csv`. |
| Raw Landsat 8/9 and GHSL rasters | GB-scale | Not redistributed; obtainable from USGS / Microsoft Planetary Computer STAC and the JRC GHSL portal as documented in `data/derived_data_README.md`; the 1-km derived cell tables are included (`experiments/_archive_sciencedb/nanjing/results/cities/*/cells.csv`). |
| Model weights / caches | — | Not used; all models are fitted from scikit-learn within each experiment (`__pycache__`, `*.pyc`, experiment caches excluded by `.gitignore`). |

## What is here instead

- **Coded records and prices**: `data/records_final.jsonl` (40 base records), `data/expansion_records.csv` (14 entries: 13 new cases and one duplicate), `data/price_layers.csv`, `data/price_layers_unit.csv`, `data/records_meta.json`, `data/records_src/RED-*.txt` (verbatim evidence packets assembled from the stored snapshots).
- **Traceability**: `data/field_tiers.md` (source-verbatim vs interpretive fields), `validation/claim_traceability.csv` (58 rows), `validation/traceability_report.md` (58/58), `validation/reference_verification_round4.md`.
- **Experiments**: `experiments/EXP-1 … EXP-24` (code, result CSVs/JSON, `run_metadata.json` where applicable), `experiments/_archive_sciencedb/` (archived cell tables, checksums, build code), `data/derived_data_README.md`.
- **Pipeline and checks**: `pipeline/`, `run_all.py`, `reproduce_report.md` (170/170), `requirements.txt`.
- **Manuscript and submission materials**: `manuscript_ns/`, `manuscript_nc/`, `statements/` (incl. `reporting_summary_draft.md`), figures (5 main + 4 Extended Data), Extended Data Tables 1–27.

## Known provenance caveat

The 15 baseline Ahmia search snapshots (`01_raw/ahmia/ahmia_*.html`, first fetch 2026-12-24 09:26) were overwritten at 12:59 by the EXP-18 second-snapshot fetch (same file names); their `.meta.json` keeps the original SHA-256, so `data/raw_snapshot_manifest.json` marks them `raw_ok = false`. The baseline match counts were stored in `experiments/EXP-18/results/` before the overwrite and are checked by `pipeline/reproduce_check.py`; no claim row in `validation/claim_traceability.csv` relies on those bytes.


## Round 7/8 additions (25 December 2026)

The repository now also ships the Nature Cities and Science Advances builds (`manuscript_cities/`, `manuscript_sa/`), experiments EXP-28 to EXP-40 (13-city cell tables, 500-m grids, OSM facility inputs, cross-city audit simulations, detection–repair runs, evidence audits and the δ* threshold analysis) and their validation reports. Still withheld: raw Landsat/GHSL rasters under `experiments/EXP-28/raw/` and the third-party fee-schedule PDF `experiments/EXP-38/lyg_fee_schedule_2015.pdf` (a public Chinese price-bureau document; URL and SHA-256 are recorded in `experiments/EXP-38/results/exp38_comparator.json`). Raw third-party web pages, cleaned corpus text and the PII key remain withheld as above.
