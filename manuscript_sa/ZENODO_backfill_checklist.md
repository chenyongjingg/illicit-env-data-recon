# Zenodo DOI backfill checklist — Science Advances release

Date: 25 December 2026. State: **the Zenodo DOI does not exist yet**; the manuscript carries the reserved placeholder `[TODO: DOI]` in `manuscript_sa/sa_methods_template.md` and `manuscript_sa/sa_captions_template.md` (Data and materials availability), which appears once in the built `manuscript_sa.md`. No DOI has been fabricated.

## What is ready (verified 25 December 2026)

- **GitHub** `chenyongjingg/illicit-env-data-recon`, public, annotated tag **`v1.0`** (annotated) (release snapshot, 25 December 2026). Tree = 998 blobs = repository manifest (996 files) + `.gitattributes` + `MANIFEST_SHA256.json`; `MANIFEST_SHA256.json` matches the git blobs 996/996 (byte-exact storage, `.gitattributes` `* -text`).
- **Zenodo bundle** `submission_package_sa/illicit-env-data-recon_v1.0_zenodo.zip` = byte-identical copy of `submission_package/data_repository.zip` (996 files + manifest; 33.0 MB; SHA-256 in `submission_package_sa/MANIFEST_SHA256.json`). Its file list equals the GitHub tag `v1.0` tree (the only difference is the repository-side `.gitattributes`).
- **Metadata** `submission_package_sa/zenodo_metadata_sa.json` (title, description, creators, keywords, licence CC BY 4.0, related identifiers: Science Data Bank `10.57760/sciencedb.01dcm`, GitHub repository; version v1.0).

## Steps for the human (one-off)

1. Zenodo → GitHub integration → enable `chenyongjingg/illicit-env-data-recon`; on GitHub create a **Release** for tag `v1.0` and attach `illicit-env-data-recon_v1.0_zenodo.zip`; publish the release (or: Zenodo → New upload → upload the zip and paste `zenodo_metadata_sa.json`). Publish; copy the **version DOI** (`10.5281/zenodo.NNNNNNN`).
2. Verify: open `https://doi.org/<DOI>` and confirm it resolves to the record whose file SHA-256 equals the zip SHA-256 (and equals `submission_package/data_repository.zip`).
3. Replace both `[TODO: DOI]` occurrences in `manuscript_sa/sa_methods_template.md` and `manuscript_sa/sa_captions_template.md` with the DOI (keep it after the GitHub URL; `pipeline/sa_check.py` accepts either the placeholder or `10.5281/zenodo.*`).
4. Rerun, in order: `python pipeline/sa_build.py` → `python pipeline/sa_supplementary.py` → `python pipeline/sa_check.py` (must be 57/57) → `python pipeline/sa_final_diff.py` (the diff whitelist may need the DOI text as an authorised change) → `python pipeline/sa_final_check.py` → `python pipeline/make_sa_package.py`.
5. Update `HUMAN_TASKS.md` (tick item 1) and archive the DOI confirmation e-mail with the submission record.

## Not yet verified because it does not exist yet

- DOI resolution (no DOI yet); the Zenodo record page; the Zenodo file checksum (to be compared with the zip SHA-256 after upload).
