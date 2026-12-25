# HUMAN_TASKS — two items

Date: 2026-12-24 (Round 6). The manuscript is submission-ready apart from two confirmations that only a human can make. No other tasks are pending (the repository is public at tag `v1.0`; the reserved DOI line is the only placeholder in the manuscript).

## 1. Publish the Zenodo archive and backfill the DOI

The data and code are openly available in the GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag `v1.0`). A DOI-bearing copy is reserved in the Data availability text as `[TODO: DOI]`. Two ways to obtain the DOI (see `manuscript_ns/ZENODO_GITHUB_RELEASE_STEPS.md` for the full steps and metadata):

- **A. GitHub–Zenodo webhook (recommended).** Enable the repository at zenodo.org → GitHub; on GitHub create a Release for the existing tag `v1.0` (title "v1.0", attach `illicit-env-data-recon_v1.0_zenodo.zip` from `submission_package_nc/`); Zenodo archives the release and mints a DOI automatically.
- **B. Manual upload.** Zenodo → New upload → upload `illicit-env-data-recon_v1.0_zenodo.zip`; paste title/description/creators/keywords/licence from `zenodo_metadata.json` → Publish.

Then replace `[TODO: DOI]` (once in Methods Data availability; once each in `manuscript_ns/statements/data_code_availability.md`, `data/derived_data_README.md`, `experiments/_archive_sciencedb/DERIVED_DATA_README.md`, `submission_package_nc/statements/data_code_availability.md`, `submission_package_nc/data_repository/...`) with the DOI, and rerun:
`python pipeline/manuscript_ns_build.py && python pipeline/reproduce_check.py && python pipeline/make_repository_package.py && python pipeline/make_submission_package_nc.py`. The Science Advances build carries the same reserved placeholder (`manuscript_sa/sa_methods_template.md`, `manuscript_sa/sa_captions_template.md`); after backfilling, rerun `python pipeline/sa_build.py && python pipeline/sa_supplementary.py && python pipeline/sa_check.py && python pipeline/make_sa_package.py`.

## 2. Confirm the institutional ethics self-determination is valid

The Methods Ethics statement reads: "Institutional review was not required: the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data." Confirm with your institution that this self-determination (no formal approval number required for research on publicly available documents and data involving no human participants) is consistent with its rules. If the institution issues a written exemption reference, add it to that sentence and rebuild as above; no other change is needed.
