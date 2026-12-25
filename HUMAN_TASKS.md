# HUMAN_TASKS — three items (SA final-fix round, 25 December 2026)

The Science Advances submission package (`submission_package_sa/`) is complete apart from three confirmations that only a human can make. Everything else is done and checked: funding statement restored to the National Social Science Fund of China, Youth Program (25CSH113); ethics and AI-use statements in Methods; public GitHub repository tag `v1.0` (= commit `fb1b6fb`) updated to the release snapshot and byte-consistent with the Zenodo bundle. Two `[TODO]` markers remain in the manuscript: `[TODO: DOI]` (item 1) and `[TODO: model version]` (item 3).

## 1. Publish the Zenodo archive and backfill the DOI

The Zenodo DOI does not exist yet. The release bundle is ready: `submission_package_sa/illicit-env-data-recon_v1.0_zenodo.zip` (byte-identical to `submission_package/data_repository.zip`; 991 files + `MANIFEST_SHA256.json`; SHA-256 recorded in `submission_package_sa/MANIFEST_SHA256.json`), with metadata `submission_package_sa/zenodo_metadata_sa.json` and step-by-step instructions `submission_package_sa/ZENODO_backfill_checklist.md`. Options: (A) GitHub–Zenodo webhook — enable the repository on Zenodo, create a GitHub Release for tag `v1.0` and attach the zip; or (B) Zenodo → New upload with the same zip and metadata. Then verify the DOI resolves and the Zenodo file checksum equals the zip SHA-256.

After the DOI exists, replace `[TODO: DOI]` in `manuscript_sa/sa_methods_template.md` and `manuscript_sa/sa_captions_template.md` (it appears once in the built manuscript, immediately after the GitHub URL) and rerun:
`python pipeline/sa_build.py && python pipeline/sa_supplementary.py && python pipeline/sa_check.py && python pipeline/sa_final_diff.py && python pipeline/sa_final_check.py && python pipeline/make_sa_package.py`.
(The older Nature Communications / Nature Cities builds carry the same placeholder; their rebuild commands are in `manuscript_ns/ZENODO_GITHUB_RELEASE_STEPS.md`.)

## 2. Confirm the institutional ethics self-determination is valid

The Methods ethics statement reads: "Institutional review was not required (institutional self-determination): the study analyses only publicly available documents and publicly available environmental data, involves no human participants and reports no personal data." Confirm with your institution that this self-determination is consistent with its rules. No exemption or approval number is claimed in the manuscript; if the institution issues a written reference, add it; do not invent one.

## 3. Confirm the AI model name and exact version for the AI-use statement

The Methods "AI use" statement discloses the AI assistants accessed through the Claude Code command-line interface and the model identifier recorded in the project session transcripts (`deepseek-v4-flash`), with the exact model version marked `[TODO: model version]` because it could not be independently confirmed from the session records. Please confirm the model name and version actually used (from the service provider's logs or account settings) and replace `[TODO: model version]` in `manuscript_sa/sa_methods_template.md` with the confirmed string (or delete the bracket if the recorded identifier is confirmed as complete); then rerun the SA rebuild commands in item 1. Do not guess: without confirmation the placeholder stays.
