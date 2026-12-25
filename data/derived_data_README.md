# Derived data README — three-city 1-km cell tables (Landsat 8 + GHSL R2023A)

Date: 2026-12-24 (Round 4). This file documents the derivation of the cell-level tables used by EXP-1, EXP-2 and all simulation experiments (EXP-6 … EXP-23): `experiments/_archive_sciencedb/nanjing/results/cities/<city>/cells.csv` for Nanjing, Beijing and Shanghai (727, 1,379 and 1,596 cells). The tables were produced by the archived reproducibility package of the Science Data Bank record `10.57760/sciencedb.01dcm` (DataCite: registered 9 December 2026; access currently recorded as **restricted**); the archive's build code is `experiments/_archive_sciencedb/nanjing/build_grid.py` and its per-city metadata are `…/cities/<city>/city.json` and `grid_metadata.json`.

## 1. Landsat 8 scenes (Landsat 8 Collection 2 Level-2)

| City | Scene ID | Acquisition (UTC) | WRS-2 path/row | Scene cloud cover (%) | Bands used |
|---|---|---|---|---|---|
| Nanjing | `LC08_L2SP_120038_20210801_02_T1` | 2021-08-01 02:37:25 | 120 / 038 | 12.86 | ST_B10, SR_B4, SR_B5, QA_PIXEL |
| Beijing | `LC08_L2SP_123032_20210502_02_T1` | 2021-05-02 02:53:03 | 123 / 032 | 0.04 | ST_B10, SR_B4, SR_B5, QA_PIXEL |
| Shanghai | `LC08_L2SP_118038_20210429_02_T1` | 2021-04-29 02:24:34 | 118 / 038 | 0.28 | ST_B10, SR_B4, SR_B5, QA_PIXEL |

Scene IDs, dates and cloud cover are read from `city.json`; they were recovered from the public STAC endpoint (`earth-search.aws.element84.com/v1`, collection `landsat-c2-l2`) and recorded in `nanjing/scene_metadata.json`. Raw rasters are not redistributed; `nanjing/fetch_inputs.py` slices the study-area window from the Microsoft Planetary Computer STAC endpoint.

## 2. GHSL R2023A layers, version and epoch

| Layer | Product | Release | Epoch | Mosaic tile | Used |
|---|---|---|---|---|---|
| Population | GHS-POP | R2023A, 30 arc-seconds, V1.0 | **2020** (`GHS_POP_E2020_GLOBE_R2023A_4326_30ss_V1_0`) | R6_C30 (Nanjing), R5_C30 (Beijing), R6_C31 (Shanghai) | yes |
| Built-up surface | GHS-BUILT-S | R2023A, 30 arc-seconds, V1.0 | **2020** (`GHS_BUILT_S_E2020_GLOBE_R2023A_4326_30ss_V1_0`) | same tiles | yes |

R2023A also distributes 2025 and 2030 epochs; those values are **projections** and were **not** used. GHS-POP is a model-based estimate that disaggregates census population counts onto grid cells; it is not a direct enumeration. No 2025 epoch is used anywhere in the analysis.

## 3. Processing chain (to 1-km cells)

1. **Grid.** Target grid within each city bounding box, 1,000 m pixels in UTM — zone 50N (EPSG:32650) for Nanjing (118.70–119.20° E, 31.92–32.22° N) and Beijing (116.20–116.70° E, 39.75–40.05° N); zone 51N (EPSG:32651) for Shanghai (121.25–121.75° E, 31.05–31.35° N).
2. **Radiometry.** LST = DN × 0.00341802 + 149.0 (K) − 273.15 → °C; reflectance = DN × 2.75 × 10⁻⁵ − 0.2 for SR_B4 and SR_B5; NDVI = (NIR − RED)/(NIR + RED).
3. **Aggregation to 1 km.** LST, NDVI, population density (persons per m² = population / pixel area), built-up fraction (built area / pixel area) and the QA_PIXEL cloud/shadow flag (bits 0–4) were each reprojected to the 1-km UTM grid by **average resampling**; cell population = mean density × 1,000² m², built-up fraction = mean fraction, cloud fraction = mean flagged share.
4. **Retention.** A cell is kept when LST, NDVI and population are present, cloud fraction ≤ 0.10 and built-up fraction ≥ 0.05. Retained: 727 cells (Nanjing; 1,680 in grid, 521 dropped for cloud, 432 below the built-up floor), 1,379 (Beijing) and 1,596 (Shanghai).
5. **Vulnerability definition.** Within each city, a cell is vulnerable when population ≥ the city's 70th percentile **and** NDVI ≤ the city's median: 162 (Nanjing), 288 (Beijing) and 304 (Shanghai) vulnerable cells. The continuous vulnerability score is z(population) − z(NDVI).
6. **Priority.** Planting priority is the model-predicted LST; the reference list is the clean-label top decile (10% of cells).

## 4. Files

| Path | Content |
|---|---|
| `experiments/_archive_sciencedb/nanjing/results/cities/nanjing/cells.csv` | 727 rows: cell_id, lon, lat, x_utm, y_utm, lst_c, ndvi, pop, built_frac, cloud_frac |
| `…/cities/beijing/cells.csv`, `…/cities/shanghai/cells.csv` | same schema, 1,379 and 1,596 rows |
| `…/cities/<city>/city.json`, `grid_metadata.json` | scene ID, acquisition time, cloud cover, GHSL tiles, grid geometry, retention counts |
| `…/nanjing/build_grid.py` | reference implementation of steps 1–4 |
| `…/_archive_sciencedb/nanjing/scene_metadata.json` | STAC query record for the Nanjing scene |
| `…/_archive_sciencedb/nanjing/results/CHECKSUMS.txt` | MD5 checksums of the committed archive tables (107/107 verified) |

## 5. Access route and Science Data Bank status

The three-city cell tables, the build code and this derivation note are included in the public GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0), the primary access route cited in the manuscript; a DOI-bearing Zenodo archive of the same release is available at https://doi.org/10.5281/zenodo.25627890 (concept DOI, which resolves to the latest version). The same tables are additionally deposited in Science Data Bank, DOI `10.57760/sciencedb.01dcm` (registered findable in DataCite on 9 December 2026; publisher Science Data Bank; creators Yongjin Chen, Ziying Xue and Songze Zhu; version V1, one file, 1.8 MB). DataCite records the rights of that record as restricted access and the landing page carries no licence string, so the manuscript cites it as a supplementary deposit recorded as restricted, while the GitHub repository holds an identical, openly accessible copy of the tables and this README.


## 6. Round 7/8 expansion: 13 cities at 1 km, five new cities at 500 m, and mapping inputs (25 December 2026)

- **1-km cell tables for 13 cities** (same schema as the three-city tables): `experiments/EXP-28/results/cities/<city>/cells.csv` for five new cities (Phoenix, Delhi, Singapore, Athens, Berlin) with `provenance.json` (scene id, date, cloud cover, band SHA-256, GHSL file SHA-256, grid metadata); and `experiments/_archive_sciencedb/nanjing/results/cities/<city>/cells.csv` for five archived Chinese cities (Hangzhou, Hefei, Wuhan, Xi'an, Zhengzhou) plus the original three. Inclusion rules are unchanged (1 km, UTM by box centre, cloud-fraction ceiling 0.10, built-up minimum 0.05, same LST/SR constants).
- **500-m grids** for the five new cities, same scenes and inclusion rules: `experiments/EXP-29/cities500/<city>/cells.csv`.
- **GHSL inputs**: GHSL R2023A epoch-2020 30 arc-second GHS-POP and GHS-BUILT-S were taken from the JRC mirror on AWS Open Data (`s3://jrc-ghsl`) because the JRC tile portal was unavailable on the retrieval date; the AWS global files were verified pixel-identical to ten cached JRC tiles (`experiments/EXP-28/results/ghsl_mirror_check.json`). The raw GHSL rasters and raw Landsat bands are not redistributed (`experiments/EXP-28/raw/` is excluded).
- **Facility sites for mapping scenarios**: OpenStreetMap industrial and facility sites retrieved via the Overpass API on 25 December 2026 (© OpenStreetMap contributors, ODbL): `experiments/EXP-34/results/osm_facilities.json` (points, kinds, OSM base timestamp and query per city).
- **New experiments**: EXP-28 (13-city typology; OOF 10,800 rows; sweep 21,600 rows), EXP-29 (multi-objective and 500 m scale), EXP-30 (cross-city audit budgets), EXP-34 (mapping scenarios), EXP-35 (detection and repair), EXP-36 (equity indices), EXP-38 (partial legitimate-fee comparator; the third-party fee-schedule PDF is not redistributed — URL and SHA-256 in `experiments/EXP-38/results/exp38_comparator.json`), EXP-39 (Tier-1 evidence audit and crime-script quotes), EXP-40 (disclosure comparison), and the δ* threshold inversion (`experiments/EXP-28/exp28_threshold.py`).
- **Manuscripts**: `manuscript_cities/` (Nature Cities build) and `manuscript_sa/` (Science Advances build) with `NATURE_CITIES_SUMMARY.md` and `SA_SUMMARY.md`.
