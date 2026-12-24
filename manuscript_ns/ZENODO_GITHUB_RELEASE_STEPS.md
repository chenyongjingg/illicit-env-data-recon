# Zenodo – GitHub release archive: bundle and steps

Date: 2026-12-24 (Round 6). This note describes how the DOI-bearing Zenodo archive is bound to the public GitHub repository `chenyongjingg/illicit-env-data-recon` at tag `v1.0`, which the manuscript cites as the primary access route. The manuscript reserves the DOI in the Data availability text as `[TODO: DOI]` immediately after the GitHub address.

## Archive bundle (ready to publish)

| file | what it is |
|---|---|
| `submission_package_nc/illicit-env-data-recon_v1.0_zenodo.zip` | byte-identical copy of `data_repository.zip` (the repository snapshot at tag `v1.0`: de-identified records, codebooks, price tables, traceability registry, validation reports, three-city 1-km cell tables with derivation notes, experiments EXP-1…EXP-27, manuscript sources, figures, Extended Data Tables 1–27, `run_all.py`, `reproduce_report.md`, `README.md`, `LICENSE`, `LICENSE-CC-BY-4.0.txt`, `CITATION.cff`, `NOT_REDISTRIBUTED.md`, `MANIFEST_SHA256.json`) |
| `submission_package_nc/zenodo_metadata.json` | title, description, creators, keywords, licence, related identifier (Science Data Bank DOI), version — paste or POST to Zenodo |
| `submission_package_nc/ZENODO_GITHUB_RELEASE_STEPS.md` | this file |

SHA-256 of the bundle is recorded in `submission_package_nc/MANIFEST_SHA256.json`.

## Option A — GitHub–Zenodo webhook (recommended)

1. Sign in to Zenodo (or sandbox.zenodo.org for a test) → **GitHub** in the account menu → find `chenyongjingg/illicit-env-data-recon` → toggle **ON**.
2. On GitHub: **Releases → Draft a new release** → choose tag **`v1.0`** → title `v1.0`, notes: "Public reproducibility archive for *Pricing environmental compliance: data fraud and the integrity of climate-adaptation investment*" → attach `illicit-env-data-recon_v1.0_zenodo.zip` as a binary asset → **Publish release**.
3. Zenodo archives the release within a few minutes and mints a DOI (concept DOI + version DOI). Copy the version DOI.
4. Replace `[TODO: DOI]` in `manuscript_ns/methods_template.md` (one occurrence, immediately after the GitHub address), `manuscript_ns/statements/data_code_availability.md` and `data/derived_data_README.md`; rerun `python pipeline/manuscript_ns_build.py`, `python pipeline/reproduce_check.py`, `python pipeline/make_repository_package.py`, `python pipeline/make_submission_package_nc.py`.

## Option B — manual upload (no webhook)

1. Zenodo → **New upload** → upload `illicit-env-data-recon_v1.0_zenodo.zip`.
2. Fill the form from `zenodo_metadata.json` (title, description, creators, keywords, licence `CC BY 4.0`, related identifier `10.57760/sciencedb.01dcm`, version `v1.0`).
3. **Publish**; copy the DOI; replace `[TODO: DOI]` and rebuild as in step 4 of Option A.

## Optional: scripted deposit

`python pipeline/zenodo_upload.py --publish` (with `ZENODO_TOKEN` carrying `deposit:write` and `deposit:actions`) performs the same upload through the Zenodo REST API using the same metadata; it defaults to a draft without `--publish`.

## Checks after backfilling the DOI

- `pipeline/reproduce_check.py` must report `PASS` with 0 failures (its placeholder check accepts either the reserved `[TODO: DOI]` or a backfilled `10.5281/zenodo.*` DOI placed after the GitHub URL).
- The DOI resolves to the Zenodo record, whose files carry the same SHA-256 as `data_repository.zip`.
