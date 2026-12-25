# Zenodo DOI backfill — COMPLETED (record 25627891, DOI 10.5281/zenodo.25627891)

Date: 25 December 2026. State: **published and backfilled.** The Zenodo record was created from the reserved draft, the archive was uploaded, the deposition was published through the Zenodo REST API with the author's token, and the DOI was written into the manuscript. No DOI was fabricated; the DOI is the one assigned by Zenodo to this deposit.

## Record (verified 25 December 2026)

| item | value |
|---|---|
| DOI (version) | **10.5281/zenodo.25627891** — resolves (HTTP 302 → https://zenodo.org/records/25627891, final 200) |
| concept DOI | 10.5281/zenodo.25627890 |
| record | https://zenodo.org/records/25627891 (public, API 200 without token) |
| file | `illicit-env-data-recon_v1.0_zenodo.zip`, 33,025,900 bytes, md5 `68fa107847463d217cc4d7f85daa5e50` (content-md5 served by Zenodo matches), sha256 `6d4177ea985100bb…` (full value in `submission_package_sa/MANIFEST_SHA256.json`) |
| public download without login | HTTP 200 on `https://zenodo.org/api/records/25627891/files/illicit-env-data-recon_v1.0_zenodo.zip/content`, content-length 33,025,900 |
| licence | CC BY 4.0 for data/documentation; MIT for code (stated in record metadata and package LICENSE files) |
| GitHub consistency | GitHub `chenyongjingg/illicit-env-data-recon`, annotated tag **`v1.0` → commit `d1ace13`** (submission snapshot): tree = 1002 blobs = the 1001 zip entries (1000 files + `MANIFEST_SHA256.json`) + `.gitattributes`; content sha identical for all 1001 zip entries; `MANIFEST_SHA256.json` matches the git blobs 1000/1000 |
| contents check | 53 records + codebooks + price tables + 13-city 1-km cell tables with provenance + five-city 500-m grids + OSM facility inputs + analysis scripts (EXP-1 to EXP-40) + README + LICENSE + CITATION.cff + NOT_REDISTRIBUTED.md (`validation/sa_final_check_report.md`) |
| third-party restrictions | raw third-party web pages, cleaned corpus text, raw Landsat/GHSL rasters and the third-party fee-schedule PDF are not redistributed (`NOT_REDISTRIBUTED.md`); Science Data Bank `10.57760/sciencedb.01dcm` is stated only as a restricted supplementary deposit |

## What was changed in the manuscript when the DOI was backfilled

- `manuscript_sa/sa_captions_template.md` (Data and materials availability): "A DOI-bearing Zenodo archive of this release is available at https://doi.org/10.5281/zenodo.25627891." (replaces the reserved `[TODO: DOI]`); `[TODO: DOI]` occurs 0 times in the built manuscript.
- `manuscript_sa/cover_letter_sa.md`: same DOI in the Data and code paragraph.
- `pipeline/sa_check.py` GEN-03 accepts either the placeholder or the `10.5281/zenodo.*` DOI; `pipeline/sa_final_diff.py` lists the DOI backfill among the authorised changes. Re-run after any further rebuild:
  `python pipeline/sa_build.py && python pipeline/sa_supplementary.py && python pipeline/sa_check.py && python pipeline/sa_final_diff.py && python pipeline/make_sa_package.py && python pipeline/sa_final_check.py`.

## Optional follow-up for the authors

- Zenodo now also shows the concept DOI `10.5281/zenodo.25627890`. The manuscript cites the version DOI `10.5281/zenodo.25627891` of the published record; both resolve to the same record (a future new version would receive a new version DOI while the concept DOI always resolves to the latest version). If the authors prefer the concept DOI in the manuscript, replace the string and rerun the four checks; no other change is needed.
