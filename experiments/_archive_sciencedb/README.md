# Anonymous repository

**Manuscript:** *The Illicit Data Economy Meets Urban Environmental Governance: Adversarial Resilience, Data Poisoning, and the Allocation of Climate Adaptation Investment*

**Review version.** Author names, affiliations, funding and acknowledgements are withheld for double-blind review. This package contains the analysis code, the derived cell-level tables and the figure-generation scripts needed to reproduce the main-text experiment and the Supplementary Tables S1–S6.

## What is here

| Directory / file | What it is | Runnable |
|---|---|---|
| `synthetic/` | 600-cell synthetic city, 30 seeds, directional vs random label contamination. Produces **Figure S1** and **Table S1**. | Yes — bit-for-bit, verified by `synthetic/CHECKSUMS.txt` |
| `nanjing/` | The 1-km grid pipeline behind **Section 3.4 / Section 7**, **Table 2** and **Figure 3**: raster ingestion, urban mask, random-forest priority model, label contamination, metrics, figures. | Yes — after one download step; the committed tables in `nanjing/results/` are the output of this code |
| `nanjing/results/` | The committed outputs: 727-cell grid, condition tables, four-estimator, eight-city, sensitivity, uncertainty and acquisition-date results, plus Figures 3/S2. | Read-only |
| `data/README.md` | Where the public rasters come from and how the window is fetched. | — |
| `run.py` | Canonical entry point for the synthetic and Nanjing runs. | Yes |

## Quick start

```bash
pip install -r requirements.txt      # or: conda env create -f environment.yml

python run.py synthetic   # regenerates the synthetic results and verifies checksums (~3 min)
python run.py test        # end-to-end smoke test of the Nanjing pipeline on tiny rasters
python run.py checksums   # verify the synthetic CSVs and the committed Nanjing tables
python run.py nanjing     # the paper's specification; needs the six env vars below
```

`run.py` is the canonical entry point because `make` is not installed by default on Windows. The `Makefile` wraps the same commands for POSIX users.

## Reproducing the Nanjing experiment (Table 2, Figure 3)

Two public datasets, four Landsat bands, no restricted input. The window that covers the study area is about 19 MB, so it is fetched rather than downloaded as full scenes:

```bash
cd nanjing
python fetch_inputs.py --outdir ../data/raw         # ST_B10, SR_B4, SR_B5, QA_PIXEL
# GHS-POP and GHS-BUILT-S tiles from the JRC portal, see ../data/README.md
```

Then set the environment variables and run the entry point:

```bash
export LST=../data/raw/LC08_L2SP_120038_20210801_02_T1__ST_B10.tif
export RED=../data/raw/LC08_L2SP_120038_20210801_02_T1__SR_B4.tif
export NIR=../data/raw/LC08_L2SP_120038_20210801_02_T1__SR_B5.tif
export QA=../data/raw/LC08_L2SP_120038_20210801_02_T1__QA_PIXEL.tif
export POP=../data/raw/GHS_POP_E2020_GLOBE_R2023A_4326_30ss_V1_0_R6_C30.tif
export BUILT=../data/raw/GHS_BUILT_S_E2020_GLOBE_R2023A_4326_30ss_V1_0_R6_C30.tif
cd .. && python run.py nanjing
```

Or run the whole reported matrix — three urban-mask definitions and the population-weighted priority variant — with `sh nanjing/rerun_all.sh` from inside `nanjing/` (about 25 min, mostly random-forest fits).

The robustness runs are separate drivers because they change one input at a time and cost real time: `sh run_models.sh` (four estimators, ~35 min), `python run_cities.py` (eight cities), `python run_sensitivity.py` (eight grid, seed, threshold and budget configurations, ~2 h), `python run_dates.py` (three further Landsat dates for Nanjing). Each is described in `nanjing/README.md`.

## What the reported run is

| Setting | Value |
|---|---|
| Study area | Nanjing main urban area, 118.70–119.20° E, 31.92–32.22° N |
| Grid | 1 km, UTM zone 50N (EPSG:32650) |
| LST | Landsat 8 C2 L2 `LC08_L2SP_120038_20210801_02_T1`, 1 Aug 2021, cloud 12.86% |
| Urban mask | GHS-BUILT-S R2023A, built fraction ≥ 0.05 (0.02 / 0.10 as sensitivity) |
| Cloud filter | cell retained when ≤ 10% of its Landsat pixels carry a QA_PIXEL flag |
| Population | GHS-POP R2023A, 2020 epoch, 30 arc-seconds, treated as density |
| Vulnerable cell | population ≥ P70 **and** NDVI ≤ median |
| Model | random forest, 300 trees, `min_samples_leaf=2`, `n_jobs=1`, seed 7 |
| Priority | predicted LST (the `heat` variant); `heat_x_pop` reported as a sensitivity |
| Contamination | 5 / 10 / 15% of training labels, ΔT = 1 / 2 / 3 °C, 30 draws per condition |

## Results shipped with the code

`nanjing/results/conditions_heat_m0.05_r30.csv` is the file **Table 2** is built from:

| Condition | Rate | ΔT | Dropped (%) | Jaccard | ρ | Bias (°C) |
|---|---|---|---|---|---|---|
| Clean | 0 | — | 0.0 | 1.000 | 0.64 | 0.03 |
| Directional | 10 | 2 | 35.2 | 0.686 | 0.60 | −0.82 |
| Random (control) | 10 | 2 | 9.0 | 0.850 | 0.64 | −0.17 |

727 analysis cells, 162 vulnerable, clean top decile 73 cells of which 52% are vulnerable. Under a population-weighted priority (`predicted heat × population`) the drop-out rate is 0.0% and the Jaccard overlap 1.000 at every contamination rate; that null result is reported in Section 3.4 and is in `nanjing/results/conditions_heat_x_pop_r30.csv`.

## Robustness runs

Six further sets of runs change one part of the design at a time. They are described in the Supplementary Information and are all shipped here.

| Check | What changes | Driver | Output |
|---|---|---|---|
| Estimator family | random forest → gradient boosting, ridge, k-nearest neighbours | `run_models.sh` | `model_summary.csv` (**Table S2**) |
| Cities | the same protocol in seven further Chinese cities | `run_cities.py` | `city_summary.csv`, `cities/` (**Table S3**), `Figure_S2` |
| Grid, seeds and thresholds | 500 m and 2 km grids, seeds 13 and 21, two other vulnerable-set definitions, planting budgets of the top 5% and 20% | `run_sensitivity.py` | `sensitivity_summary.csv` (**Table S4**) |
| Draw-level uncertainty | 95% t intervals per condition, Welch intervals for directional minus random | `uncertainty.py` | `uncertainty_nanjing*.csv` (**Table S5**) |
| Placebo arm | the same rate and shift aimed at the non-vulnerable complement | `model_and_poison.py --placebo-out` | `placebo_heat_m0.05_r30.csv` |
| Acquisition dates | the same city and protocol on three further Landsat dates | `run_dates.py` | `date_summary.csv` (**Table S6**), `dates/` |

## What is and is not in this repository

- **Included:** all analysis code; the synthetic results; the Nanjing cell-level grid, condition tables, run metadata and figures under `nanjing/results/`; the scene identification; and the six robustness sets with the per-city grids and scene metadata under `nanjing/results/cities/`.
- **Not included:** the raw satellite and population rasters — large, and better obtained from the providers, which keeps their provenance unambiguous. `data/raw/` is intentionally absent; `nanjing/fetch_inputs.py` and `data/README.md` explain how to reconstruct the window.
- The Nanjing tables in `nanjing/results/` were produced by `nanjing/rerun_all.sh`; `nanjing/results/CHECKSUMS.txt` records the MD5 of every shipped table.

## Mapping to the manuscript

| Paper element | File |
|---|---|
| Table 2 (experiment results) | `nanjing/results/conditions_heat_m0.05_r30.csv` |
| Figure 3 (composition and coupling at the main rate) | `nanjing/results/Figure_3.png` |
| Main-text experiment (Sections 3.4 and 7) | `nanjing/` |
| Urban-mask and priority sensitivities | `nanjing/results/conditions_heat_m0.02_r30.csv`, `conditions_heat_m0.10_r30.csv`, `conditions_heat_x_pop_r30.csv` |
| Supplementary Tables S1–S6 | `synthetic/`, `nanjing/results/` |
| Supplementary Figure S1 | `synthetic/Figure_S1.png` |
| Supplementary Figure S2 | `nanjing/results/Figure_S2.png` |

## License and citation

Code: MIT (`LICENSE`). Derived data and figures: CC BY 4.0. Citation metadata is withheld from this review version and will be restored upon acceptance.

## Derived-data documentation (Round 4)

The three-city 1-km cell tables used in the manuscript (`nanjing/results/cities/{nanjing,beijing,shanghai}/cells.csv`) are documented in `DERIVED_DATA_README.md` at the archive root: Landsat 8 scene IDs and acquisition dates, GHSL R2023A layers and epoch (2020; the 2025/2030 epochs are projections and are not used), the 1-km average-resampling chain and the vulnerability definition.
