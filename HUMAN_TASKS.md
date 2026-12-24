# HUMAN_TASKS — status

Date: 2026-12-24 (Round 5 follow-up). **No blocking human items remain.** Both former placeholders were resolved without fabricating anything:

- **Data and code access.** The de-identified records, codebooks, layered price tables, traceability registry, three-city 1-km derived cell tables, derivation notes, all experiment code and the one-command rebuild script are openly available in the public GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag `v1.0`), which the manuscript now cites (Methods Data and Code availability, derived_data_README, statements). The Science Data Bank record `10.57760/sciencedb.01dcm` is cited as a supplementary deposit recorded there as restricted.
- **Ethics.** The Methods Ethics statement now reads that institutional review was not required because the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data. No approval number is claimed.

## Optional follow-ups (not blocking)

1. **Zenodo DOI (optional).** If a DOI-bearing copy is wanted later: `ZENODO_TOKEN=<token> python pipeline/zenodo_upload.py --publish`, then add the DOI as an additional sentence in the Data availability text and rebuild (`python pipeline/manuscript_ns_build.py && python pipeline/reproduce_check.py && python pipeline/make_submission_package_nc.py`).
2. **Formal ethics letter (optional).** If the institution issues an exemption letter, its reference can be added to the Ethics sentence; nothing in the manuscript depends on it.
3. **Reporting Summary.** The corresponding author pastes `manuscript_ns/statements/reporting_summary_draft.md` into the online Nature Communications form at submission (no data needed).
