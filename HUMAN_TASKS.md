# HUMAN_TASKS — one item (final, 25 December 2026)

The Science Advances submission package (`submission_package_sa/`) is complete: funding statement restored (National Social Science Fund of China, Youth Program, 25CSH113); Ethics and AI-use statements in the Acknowledgments block; the AI-use statement names the model actually used (`deepseek-v4-flash`, DeepSeek, accessed through the Claude Code command-line interface, Anthropic); Zenodo archive published and the concept DOI backfilled (10.5281/zenodo.25627890; latest version record 25629276, GitHub tag `v1.0`); 74/74 references verified one by one; no `[TODO]` marker remains in the manuscript. One author confirmation remains.

## 1. Confirm the institutional ethics self-determination is valid

The Acknowledgments "Ethics" statement reads: "Institutional review was not required (institutional self-determination): the study analyses only publicly available documents and publicly available environmental data, involves no human participants and reports no personal data." Confirm with your institution that this self-determination is consistent with its rules. No exemption or approval number is claimed; if the institution issues a written reference, add it; do not invent one.

## Already done (for the record — no action needed)

- **AI model statement:** the AI-use paragraph now reads "The model used was `deepseek-v4-flash` (DeepSeek), accessed through the Claude Code command-line interface (Anthropic); the model identifier is recorded in the project session transcripts." The earlier `[TODO: model version]` placeholder was removed; `[TODO]` count in the built manuscript is 0.
- **Zenodo DOI (public resolution):** record 25629276 (version v1.0.2) published 25 December 2026; version DOI 10.5281/zenodo.25629276; concept DOI 10.5281/zenodo.25627890 resolves to the latest version. Earlier versions: v1.0 = 25627891, v1.0.1 = 25629176. The file `illicit-env-data-recon_v1.0_zenodo.zip` is publicly downloadable without login; licence CC BY 4.0. DOI wording was completed in `README.md`, `CITATION.cff`, `data/derived_data_README.md` and the Supplementary Materials (no "reserved" wording left). Details: `manuscript_sa/ZENODO_backfill_checklist.md`, `manuscript_sa/zenodo_deposition.json`.
- **Reference verification:** 74/74 references verified one by one (40 Crossref, 26 stored snapshot, 6 arXiv, 1 publisher PDF, 1 live URL) — `validation/reference_verification_sa.md`, `.csv`.
- (The frozen Nature Communications and Nature Cities builds in this working tree are not the submission; their own templates are unchanged.)
