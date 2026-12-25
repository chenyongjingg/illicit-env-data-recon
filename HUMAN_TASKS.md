# HUMAN_TASKS — two items (final, 25 December 2026)

The Science Advances submission package (`submission_package_sa/`) is complete: funding statement restored (National Social Science Fund of China, Youth Program, 25CSH113); Ethics and AI-use statements in the Acknowledgments block; Zenodo record published and DOI backfilled (10.5281/zenodo.25627891; GitHub tag `v1.0` = `d1ace13` = archive; 74/74 references verified one by one). Two author confirmations remain. The only `[TODO]` marker left in the manuscript is `[TODO: model version]` (item 1 of this list); there is no `[TODO: DOI]` left.

## 1. Confirm the AI model name and exact version (only remaining `[TODO]` in the manuscript)

The Acknowledgments "AI use" statement discloses the AI assistants accessed through the Claude Code command-line interface (Anthropic) and the model identifier recorded in the project session transcripts (`deepseek-v4-flash`); the exact model version is marked `[TODO: model version]` because it could not be independently confirmed from the session records. Please confirm the model name and version actually used (from the service provider's logs or account settings) and replace `[TODO: model version]` in `manuscript_sa/sa_captions_template.md` with the confirmed string (or delete the bracket if the recorded identifier is confirmed as complete). Then rerun:
`python pipeline/sa_build.py && python pipeline/sa_supplementary.py && python pipeline/sa_check.py && python pipeline/sa_final_diff.py && python pipeline/make_sa_package.py && python pipeline/sa_final_check.py`.
Do not guess: without confirmation the authorised placeholder stays.

## 2. Confirm the institutional ethics self-determination is valid

The Acknowledgments "Ethics" statement reads: "Institutional review was not required (institutional self-determination): the study analyses only publicly available documents and publicly available environmental data, involves no human participants and reports no personal data." Confirm with your institution that this self-determination is consistent with its rules. No exemption or approval number is claimed; if the institution issues a written reference, add it; do not invent one.

## Already done (for the record — no action needed)

- **Zenodo DOI:** record 25627891 published 25 December 2026; DOI 10.5281/zenodo.25627891 resolves to https://zenodo.org/records/25627891; file `illicit-env-data-recon_v1.0_zenodo.zip` (33,025,900 bytes; content-md5 `68fa107847463d217cc4d7f85daa5e50`) is publicly downloadable without login; backfilled in Data and materials availability (`manuscript_sa/sa_captions_template.md`), the cover letter and the metadata; GitHub tag `v1.0` equals the archive content (1001 zip entries, content sha equal; only `.gitattributes` differs). Details: `manuscript_sa/ZENODO_backfill_checklist.md`, `manuscript_sa/zenodo_deposition.json`.
- **Reference verification:** 74/74 references verified one by one (40 Crossref, 26 stored snapshot, 6 arXiv, 1 publisher PDF, 1 live URL) — `validation/reference_verification_sa.md`, `.csv`.
- (The frozen Nature Communications and Nature Cities builds in this working tree are not the submission; their own templates are unchanged.)
