# Zenodo DOI and public resolution — COMPLETED (latest record 25629276, DOI 10.5281/zenodo.25629276; concept DOI 10.5281/zenodo.25627890)

Date: 25 December 2026. State: **published, backfilled and publicly resolvable.** No DOI was fabricated; every DOI is the one assigned by Zenodo to this deposition.

## Records

| version | record | version DOI | note |
|---|---|---|---|
| v1.0 | 25627891 | 10.5281/zenodo.25627891 | first release; file 33,025,900 bytes, md5 `68fa107847463d217cc4d7f85daa5e50` |
| v1.0.1 | 25629176 | 10.5281/zenodo.25629176 | AI-use statement and concept-DOI wording; file 33,035,149 bytes, md5 `ab63cef4d0d6ba5a3d5923b4cdf3aeae` |
| **v1.0.2 (latest)** | **25629276** | **10.5281/zenodo.25629276** | documentation made consistent (AI model named, no `[TODO]` anywhere in docs, concept DOI cited, README/CITATION.cff updated, Zenodo working files removed from the archive); file digest in `manuscript_sa/zenodo_deposition.json` |
| concept | — | **10.5281/zenodo.25627890** | resolves to the latest version (v1.0.2) |

- The manuscript, cover letter, README, CITATION.cff and Supplementary Materials cite the **concept DOI** `https://doi.org/10.5281/zenodo.25627890`, which always resolves to the latest version.
- Record page: https://zenodo.org/records/25629276; licence CC BY 4.0 for data/documentation, MIT for code; public download without login.
- GitHub: `chenyongjingg/illicit-env-data-recon`, annotated tag `v1.0` = release snapshot = Zenodo archive content (zip entries equal git blobs except `.gitattributes`; `MANIFEST_SHA256.json` matches all files).
- Third-party restrictions unchanged: raw third-party web pages, cleaned corpus text, raw Landsat/GHSL rasters and the third-party fee-schedule PDF are not redistributed (`NOT_REDISTRIBUTED.md`); Science Data Bank `10.57760/sciencedb.01dcm` is stated only as a restricted supplementary deposit.

## What changed in the manuscript

- `manuscript_sa/sa_captions_template.md` (Data and materials availability): the reserved `[TODO: DOI]` was backfilled on 25 Dec 2026, first with the version DOI and now with the concept DOI "A DOI-bearing Zenodo archive of this release is available at https://doi.org/10.5281/zenodo.25627890." (`[TODO: DOI]` count 0).
- `manuscript_sa/sa_captions_template.md` (AI use): model named — "The model used was `deepseek-v4-flash` (DeepSeek), accessed through the Claude Code command-line interface (Anthropic); the model identifier is recorded in the project session transcripts." (`[TODO: model version]` count 0).
- `manuscript_sa/supplementary_text_template.md` (built by `pipeline/sa_supplementary.py` from the Nature Cities supplementary template): "available at https://doi.org/10.5281/zenodo.25627890 (concept DOI, which resolves to the latest version)" instead of "reserved".
- `README.md`, `CITATION.cff` (version v1.0.2, DOI identifier 10.5281/zenodo.25627890, Science Advances title) and `data/derived_data_README.md` (§5) carry the DOI.
- `pipeline/sa_check.py` GEN-03 accepts either the reserved placeholder or a `10.5281/zenodo.*` DOI; GEN-04b requires zero `[TODO]` markers; `pipeline/sa_final_check.py` requires the concept DOI in docx/pdf and no `[TODO]` in md/docx/pdf; `pipeline/sa_final_diff.py` treats the DOI backfill and the AI-statement model sentence as authorised changes. Re-run after any rebuild:
  `python pipeline/sa_build.py && python pipeline/sa_supplementary.py && python pipeline/sa_check.py && python pipeline/sa_final_diff.py && python pipeline/make_repository_package.py && python pipeline/make_sa_package.py && python pipeline/sa_final_check.py`.
