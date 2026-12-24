# HUMAN_TASKS — two items that require a human

Date: 2026-12-24 (Round 5). Everything else that previously needed a human is resolved or no longer blocks the submission: the de-identified data, code, three-city derived tables and derivation notes are in the Zenodo-ready package (`submission_package_nc/data_repository.zip`, `submission_package_nc/MANIFEST_SHA256.json`), so public access no longer depends on opening the Science Data Bank record (it is cited as a supplementary deposit recorded as restricted); the Reporting Summary is drafted in `manuscript_ns/statements/reporting_summary_draft.md`; interpretive-field coding is exploratory and not needed for the main results.

## 1. Publish the Zenodo deposit and backfill the DOI

1. Create a Zenodo access token with scopes `deposit:write` and `deposit:actions` (zenodo.org → Account → Applications).
2. From the workspace root run (this creates the deposition, uploads the zip, sets the metadata and publishes):
   `ZENODO_TOKEN=<token> python pipeline/zenodo_upload.py --publish`
   (Without `--publish` it creates a draft and prints the record URL; review it, then publish on the Zenodo page.)
3. The script prints the DOI and writes `submission_package_nc/zenodo_deposition.json`. Replace `[TODO: DOI]` in `manuscript_ns/methods_template.md` (Data and Code availability), `data/derived_data_README.md` (§5), and `manuscript_ns/statements/data_code_availability.md`; then rerun `python pipeline/manuscript_ns_build.py`, `python pipeline/reproduce_check.py`, `python pipeline/make_submission_package_nc.py` (the DOCX/PDF must carry the DOI).

## 2. Institutional ethics confirmation number

1. Submit the ethics exemption/approval request to the institutional committee: the study analyses public documents and public satellite/population data; no human participants; no hidden-service host visited; no seller contacted (`manuscript_ns/statements/ethics_statement.md`).
2. Replace `[TODO: IRB exemption number / institutional approval]` in `manuscript_ns/methods_template.md` (Ethics) with the number, then rerun `python pipeline/manuscript_ns_build.py`, `python pipeline/reproduce_check.py` and `python pipeline/make_submission_package_nc.py`.
