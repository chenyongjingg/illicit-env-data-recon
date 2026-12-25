# Reporting Summary — DRAFT for the Nature Communications online form

Date: 2026-12-24 (Round 4). This is a working draft that maps the manuscript's content to the standard Nature Portfolio Reporting Summary fields, to speed up the online entry. It is **not** a submitted form; the corresponding author completes and submits the online Reporting Summary at submission (see `HUMAN_TASKS.md`, item 4). Numbers below are taken from `manuscript_ns/manuscript_ns.md` and its result files.

## Corresponding author
Songze Zhu, People's Public Security University of China, Beijing 100038, China; 20196846@ppsuc.edu.cn.

## Study design and data

- **Study type.** Observational document study (coded public legal, regulatory and news records) plus simulation-based experiments on public Earth-observation and population grids. No human participants, no animals, no clinical trial, no intervention.
- **Data sources.** (i) 53 coded public records: 40 base records (27 Chinese enforcement or judicial cases, 2 Chinese press investigations, 11 market-index/Telegram/academic/non-China records) plus 13 new expansion cases from 7 official documents (14 de-duplicated expansion entries; 14/14 quotes verified verbatim; coded years 2011–2026). (ii) Archived 1-km cell tables for Nanjing, Beijing and Shanghai (727 / 1,379 / 1,596 cells; 162 / 288 / 304 vulnerable) derived from three Landsat 8 Collection 2 Level-2 scenes (1 Aug 2021; 2 May 2021; 29 Apr 2021) and GHSL R2023A GHS-POP / GHS-BUILT-S (epoch 2020) — `data/derived_data_README.md`. (iii) Landsat 9 cross-check for Nanjing (`EXP-24`). (iv) Public darknet index and Telegram previews for the negative-result search (two same-day snapshots; no hidden-service host visited, no seller contacted).
- **Inclusion/exclusion.** Documents retained if HTTP 200 and ≥ 300 characters; screening classifier with stratified 5-fold CV (AUC 0.864 character TF-IDF; 0.860 word TF-IDF). Simulation cells retained if LST, NDVI and population present, cloud fraction ≤ 0.10 and built-up fraction ≥ 0.05. Data exclusions and their counts are reported in Methods ("Data", "EXP-24", "EXP-17").
- **Replication.** Each simulation condition uses 30 independent draws with deterministic seeds (`zlib.crc32` of a canonical key); all experiments are reproducible from the deposited code and data (`run_all.py`).

## Statistics and reproducibility

- **Sample sizes.** Simulation: 3 cities × 3 model classes × 4 contamination rates × 3 arms × 30 draws (EXP-1); primary out-of-fold analysis 3 cities × 3 models × 4 rates × 3 arms × 30 draws (EXP-21; 3,240 rows, 200 trees); sensitivity sweep 6 δ × 4 rates × 3 cities × 3 models × 30 draws × 2 arms (EXP-7; 216 paired contrasts). No a priori power calculation applies to simulation experiments; samples are described per experiment.
- **Uncertainty and hypothesis tests.** Paired contrasts are reported with percentile bootstrap 95% CIs (2,000 resamples; cluster bootstrap over the nine city–model configurations for EXP-21); Wilcoxon signed-rank tests and Kruskal–Wallis tests are descriptive only; Benjamini–Hochberg q-values for multiple contrasts (EXPs 7, 8, 22, 23); DerSimonian–Laird random-effects pooling with τ², I² and 95% prediction interval (EXP-16). No P value is used to claim a main result; the main result is stated as direction consistency (9 of 9 configurations) plus the pooled estimate and its prediction interval.
- **Blinding / randomisation.** Simulation draws use seeded pseudo-random selection; document coding used blind arbitration for interpretive fields only; no human participants were randomised or blinded.
- **Software.** Python 3.14; scikit-learn, statsmodels, scipy, pandas, numpy, matplotlib, networkx, rasterio, pystac-client, planetary_computer. Versions and run metadata are in `requirements.txt` and `experiments/EXP-*/results/run_metadata.json` (or `results/run_metadata.json`).
- **Data availability.** De-identified dataset, code, traceability registry (`validation/claim_traceability.csv`, 58/58) and experiment outputs: GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0); archived cell-level inputs: Science Data Bank `10.57760/sciencedb.01dcm` (registered 2026-12-09, currently restricted access — opening is listed in `HUMAN_TASKS.md`).
- **Code availability.** `run_all.py` rebuilds every table and figure; `pipeline/reproduce_check.py` (170/170) and `pipeline/traceability.py` (58/58) re-check reported numbers against result files and snapshot quotes.
- **Pre-registration.** The scoping protocol is recorded in `00_protocol/protocol.md` (2026-12-24); no third-party timestamp is claimed.

## Use of AI

Claude Code (Anthropic) was used as an automated research assistant for retrieval, screening, first-pass coding of interpretive fields, script writing, experiment execution and drafting; two coding passes and blind arbitration used separate model contexts. AI is not an author; all outputs were reviewed by the authors. See `statements/ai_use_statement.md` and Methods ("AI use").

## Items to confirm at submission (human)

- Institutional review: not required — the study analyses publicly available documents and publicly available environmental data; no human participants; no personal data are reported.
- Funding: National Social Science Fund of China, Youth Program (25CSH113).
- Competing interests: none declared.
