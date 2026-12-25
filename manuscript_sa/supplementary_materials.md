# Supplementary Materials

**The illicit market for environmental compliance records and its propagation into public allocation models**

Yongjin Chen, Ziying Xue, Songze Zhu — People's Public Security University of China, Beijing 100038, China

This file contains the Supplementary Text (detailed protocols), Figs. S1–S8, Tables S1–S38 and the list of Supplementary Data. Reference numbers continue the main reference list.

## Supplementary Text

This Supplementary Methods reproduces the detailed protocols of the robustness experiments and earlier analyses (EXP-1 to EXP-27) summarized in Methods; headings and numbering follow the experiment identifiers used in the code repository.

### Study design and protocol

This is a document-based observational study combined with controlled simulation experiments on public geospatial data. A protocol (`00_protocol/protocol.md`) pre-specified the research questions, sources and substitutions, query strings, inclusion rules, coding definitions and a decision gate before the first query. Retrieval was public, passive and read-only; no account was created, no seller was contacted, and no hidden-service host was visited. A revision audit (`audit_report.md`) and decision log (`logs/decisions_log.md`) record every deviation from the protocol.

### Retrieval and corpus construction

Base corpus (24 December 2026): 360 Search, a built-in web-search tool, official government, court and procuratorate websites, news outlets, the Ahmia public darknet index, public Telegram previews (`t.me/s/*`), darknet-intelligence reports and an arXiv preprint yielded 103 stored snapshots (URL, final URL, HTTP status, retrieval time, byte size and SHA-256 in `01_raw/`). `wenshu.court.gov.cn` was JavaScript-gated and yielded no machine-readable judgment text; 12309 was reachable but not systematically harvestable; Taobao and Xianyu public search pages were login-gated or unreachable; the US Federal Trade Commission page returned an error from our host. Substitutions followed the protocol.

Expansion passes (EXP-11 and EXP-17): MEE typical-case batches 4 (9 June 2022), 12 (15 February 2023), 13 (28 February 2023) and 20 (30 October 2024), the MEE article of 13 October 2024 on the Fangchuang and Kena judgments, one 12309 typical-case page (Jiangsu), and the Hebei provincial 2025 typical-case release (1 July 2025) were retrieved: seven documents and 14 candidate entries, giving 13 new cases and one duplicate (Xi'an Kena, used only to refine the amount to ¥762,000). Quotes were verified verbatim against stored text for 14/14 entries (`data/expansion_records.csv`). Candidate documents were screened with the same character n-gram TF-IDF classifier used for the base corpus; all seven expansion documents were case-bearing and retained. Two further candidate sources could not be used: the Yantai 2026 batch-3 PDF downloaded damaged (unreadable xref/flate stream) and WeChat mirrors required a verification step; both were excluded rather than bypassed. The PRISMA-style flow is in Fig. S1; search queries are in Table S2; negative-result channels are in Table S3. The corpus is 53 records: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations of adjacent certification products, and 11 market-index, Telegram, academic or non-China enforcement records — plus 13 new expansion cases from official releases; Chinese cases therefore total 40. Adjacent configurations (location and geospatial data; unauthorised acquisition or export of environmental and meteorological data) are not treated as compliance-market prices (Table S4).

### Screening, records and coding

Of 103 base documents, 72 met the inclusion criteria (HTTP 200 and ≥300 characters); 44 were positive (cited by at least one record) and 28 negative. Two classifiers were trained with stratified 5-fold cross-validation: character 2–4-gram TF-IDF with L2 logistic regression (AUC 0.864, precision 0.840, recall 0.955) and jieba word TF-IDF (AUC 0.860); cross-model disagreement was 1.4%. Labels derive from analyst inclusion decisions, so the classifier measures agreement with those decisions.

Forty base records were assembled as verbatim evidence packets (`data/records_src/RED-*.txt`). Language-model coders in separate contexts coded the interpretive fields only (transaction role, chain tier, actor type and four mechanism scores; two coding passes and blind arbitration), using a full codebook (`coders/codebook_A.md`), a paraphrased codebook (`coders/codebook_B.md`), a decision-ordered revision (`coders/codebook_B2.md`) and a blind arbitration codebook (`coders/codebook_C.md`). These interpretive fields are exploratory and are not used as evidence in the main results; their cross-prompt-variant agreement is reported in Table S13 and their tabulation in Table S21. The source-verbatim fields on which the main results rest are anchored directly to quoted snapshot spans (next paragraph). Language-model text coding has been evaluated against human annotators for classification tasks <sup>73</sup> and discussed for computational social science <sup>74</sup>; because our coders are prompt variants of one model family, the interpretive fields are treated as exploratory. Base-codebook agreement (round 2) is in Table S8.

**Traceability of reported numbers.** Every case number in the Abstract and main text is traced in `validation/claim_traceability.csv`, generated by `pipeline/traceability.py`: the printed value is compared with its data file, the supporting sentence is located as a character span in the stored snapshot text, and the snapshot's SHA-256 is re-computed against its retrieval metadata. The registry has 58 rows (50 anchored to a verbatim quote, 4 derived arithmetically from anchored rows, 4 aggregate counts); all 58 passed, and the full report is `validation/traceability_report.md`. Experimental numbers are reconciled separately by `pipeline/reproduce_check.py`.

### Price layering and derivation

Amounts were assigned to layers: price (fees, bank receipts, contract prices, sale prices), proceeds (reported or confiscated illegal gains), penalty, damage valuation, equipment and benchmark (`data/price_layers.csv`). Unit prices are the authors' arithmetic: reported amount divided by reported quantity (`data/price_layers_unit.csv`). Denominators are as reported: Shenzhen "nearly 2,000" (1,900–2,100 range); Xiamen 205 false reports with bank receipts as a lower bound on fees; Pudong "1,000+" records (denominator 1,000–1,999); Minqing "320+" records; Peixian 70,214 de-duplicated records. Sensitivity analysis reports leave-one-out medians, pure-price-layer medians and alternative denominators (`analysis/price_layer_sensitivity.json`). USD conversions use 1 USD = ¥7.1429, the 2025 annual average in the National Bureau of Statistics 2025 Statistical Communiqué. Legal satellite imagery prices come from a September 2026 vendor price list and are quoted for scale only: the units (per report vs per km²) differ and are not compared as prices.

### EXP-1: multi-city, multi-model contamination experiment

**Data.** Cell-level tables for Nanjing, Beijing and Shanghai come from the archived release; the same three-city tables, build code and derivation notes are included in the GitHub repository archive (https://github.com/chenyongjingg/illicit-env-data-recon, tag v1.0), and are also deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`). Each city is a 1-km grid in UTM (zone 50N for Nanjing and Beijing, 51N for Shanghai) built from one Landsat 8 Collection 2 Level-2 scene: `LC08_L2SP_120038_20210801_02_T1` (Nanjing, 1 August 2021), `LC08_L2SP_123032_20210502_02_T1` (Beijing, 2 May 2021) and `LC08_L2SP_118038_20210429_02_T1` (Shanghai, 29 April 2021). Land-surface temperature (ST_B10; DN × 0.00341802 + 149.0, converted to °C), red and near-infrared reflectance (SR_B4/SR_B5; DN × 2.75 × 10⁻⁵ − 0.2), population density and built-up fraction (GHSL R2023A, 30 arc-seconds: GHS-POP and GHS-BUILT-S, epoch 2020 — the E2020 products; the 2025 and 2030 epochs in the same release are projections and were not used) were reprojected to the 1-km grid by average resampling, as was the QA_PIXEL cloud/shadow flag fraction. Cells were retained when LST, NDVI and population were present, cloud fraction ≤ 0.10 and built-up fraction ≥ 0.05: 727 cells (Nanjing), 1,379 (Beijing) and 1,596 (Shanghai). A cell is vulnerable if population is at or above the 70th percentile and NDVI at or below the median (162, 288 and 304 vulnerable cells). Planting priority is predicted LST. The derivation is documented in `data/derived_data_README.md`.

**Models.** Random forest (300 trees, minimum leaf size 2, seed 7), gradient boosting (300 trees, depth 3, learning rate 0.05, seed 7) and ridge regression (standardised features, α = 1.0); features are NDVI, built-up fraction, log population and UTM coordinates (km). The clean-label top-decile list (10% of cells) is the reference.

**Contamination.** EXP-1 is an in-sample (resubstitution) design: each model is fit on all cells with contaminated labels and predicts the same cells. Contamination is applied to training labels only; evaluation labels remain clean. Three arms: directional (vulnerable cells' labels lowered by δ = 2.0 °C; the primary "compliance-pass" perturbation), random (same number of cells drawn from all cells, lowered by δ; negative control) and threshold (vulnerable cells above the city's 75th-percentile LST relabelled to that threshold, up to the same number; a record made to "pass"). Rates are 1%, 5%, 10% and 20%, bracketing observed false-report shares (222/3,076 = 7.2% in Xi'an; 80 of >300 reviewed in Guangdong Guohuan). Contamination indices are drawn once per city × rate × draw × arm and shared across models; 30 draws per configuration (draw index 0–29). Seeds are deterministic across processes: `zlib.crc32` of the key `seed|city|rate|delta|draw|arm`. The first implementation used Python's `hash()`, which is salted per process; the Phase 0 audit detected the resulting non-reproducibility, the seed scheme was replaced, and all reported values were regenerated from the deterministic run. Records do not report numerical magnitudes, so δ is an assumption; the archived Nanjing random-forest sweep gives dropout of 20.9%, 35.2% and 46.3% at δ = 1, 2 and 3 °C.

**Outcomes.** Per draw: (i) dropout, share of vulnerable cells that were in the clean-label top decile and leave it after retraining; (ii) Jaccard overlap of contaminated and clean top-decile sets; (iii) Spearman rank correlation between priority and a continuous vulnerability score, z(population) − z(NDVI); (iv) mean prediction bias (prediction − observation) over vulnerable cells; (v) budget shift per ¥10,000 (EXP-2); and (vi) vulnerable residents dropped per 100,000 residents (EXP-2). Pooled means for the headline are the mean of the nine city–model configuration means, with 95% confidence intervals from a cluster bootstrap over the nine configurations (2,000 resamples); contrasts are paired by draw within configuration, with bootstrap percentile intervals, two-sided Wilcoxon signed-rank tests used as a descriptive consistency index (they treat draws as exchangeable and are not used for city-level inference) and Benjamini–Hochberg q-values for families of contrasts in EXP-6, EXP-7 and EXP-23. Kruskal–Wallis statistics across draws are descriptive because draws within a configuration are not independent. The pipeline reproduces the archived Nanjing result within Monte Carlo variation: the archived release reports 35.2% dropout at 10% directional contamination for the Nanjing random forest, and our deterministic re-run gives 35.3% (35.26%) with a different random stream (`experiments/EXP-1/results/headline.json`, `archive_check`).

### EXP-2: allocation consequences

The budget shift per ¥10,000 is 10,000 × (share of the budget reaching vulnerable cells under the clean ranking minus the same share under the contaminated ranking). The definition of "share" is a modelling choice: EXP-1 and EXP-14 use a population-weighted share (population of vulnerable cells in the top decile divided by population of all top-decile cells); EXP-10 and EXP-23 add a uniform per-cell share (vulnerable cells / top-decile cells) and a vulnerability-weighted share (weights = shifted, clipped vulnerability score). Each rule is reported separately and never pooled. Vulnerable residents dropped are the summed population of vulnerable cells that were in the clean top decile and left it, expressed per 100,000 residents (rule-independent). Actual budget schedules are not public, so the quantities are normalised simulation outputs, not estimates for any specific programme.

### EXP-3 and EXP-8: detection, random audit and risk-based audit

EXP-3 evaluated two detectors on Nanjing and Shanghai cell tables: audit re-measurement (a fraction f of cells re-measured with independent noise σ = 0.5 °C, flagged if reported values fall more than τ below the re-measurement) and residual screening (five-fold cross-validated random-forest residuals, ROC AUC for poisoned versus clean cells, true-positive rate at 5% and 10% false-positive rate). EXP-8 extends the audit experiment to all three cities and compares five audit-allocation strategies at equal coverage f ∈ {1%, 5%, 10%, 20%, 30%} of cells, for the directional and random arms at 10% contamination (30 draws, δ = 2 °C, τ = 1.5 °C, σ = 0.5 °C): (i) random; (ii) residual score (most negative out-of-fold residual first); (iii) predictive uncertainty (standard deviation across 200 random-forest trees, out-of-fold); (iv) local Moran's I of the residual (k = 6 nearest neighbours); and (v) a combined rank equal to the sum of the percentile ranks of the residual score and local Moran. For each strategy and coverage, we report detection rate (share of poisoned cells flagged), false-positive rate per audited cell, positive predictive value and audits per poisoned cell caught. The residual features available to the auditor are computed from the reported table and covariates only. Full audit tables are in Table S6.

### EXP-4: expansion and re-estimation

The expansion set adds 11 new cases from four official sources (12 entries, one duplicate). Unit prices were derived for expansion cases with reported amounts and quantities (five new compliance points: Guangdong Guohuan, Bengbu, Kaifeng, Deyang, Shanxi Fangchuang; plus Zhangzhou per vehicle). Price-layer and proceeds-layer medians are computed within layer (base and base plus expansion); the two layers are never pooled in the manuscript. Repeat-offence, prosecution-year and enforcement-trigger counts are reported descriptively for the base records.

### EXP-5: international comparison

Five non-China cases were documented from retrieved public sources (EXP-13): the US EPA archived news release on the Volkswagen settlement (11 January 2017); the US EPA news release on the Cummins settlement (9 January 2024; US$1.675 billion civil penalty, more than 630,000 model-year 2013–2019 Ram trucks with defeat-device features; proposed settlement for alleged violations); Federal Criminal Court of Switzerland judgment SK.2025.9; an OCCRP report (1 March 2023) of a European Public Prosecutor's Office investigation in Bulgaria; and IRPI Media reporting on a preliminary Taranto investigation of Acciaieria d'Italia. Status (convicted, alleged) is stated for each; only the US case reports a monetary penalty at a scale comparable to the Chinese total amounts, and none reports unit prices. Sources are stored in `01_raw/intl/`.

### EXP-6: spatial robustness

(A) Spatial autocorrelation. For each city, k-nearest-neighbour weights (k = 6, row-standardised) were built from cell centroids. Moran's I was computed for LST and for clean random-forest out-of-fold residuals under random five-fold cross-validation and under 5-km spatial-block five-fold cross-validation (blocks assigned to folds by a deterministic hash); significance uses 999 permutations. (B) Contamination experiment at 10% (δ = 2 °C, 30 draws, three arms) under two cross-validation schemes: random five-fold CV, and spatial-block five-fold CV in which all cells of a 5-km block belong to one fold (no block crosses train/test). Predictions are out-of-fold: for each fold, the model is trained on the contaminated training folds (contamination never touches the held-out fold's labels) and predicts the held-out fold. Model variants: random forest, gradient boosting and ridge with UTM coordinates; the same three without coordinates (ablation); and a spatial-error model (ridge on features plus the mean residual of the k = 8 nearest training cells). Asymmetry is tested by paired directional-minus-random contrasts (bootstrap percentile intervals, Wilcoxon tests, Benjamini–Hochberg q across model–city contrasts).

### EXP-7: full parameter sensitivity

δ ∈ {0.5, 1.0, 1.5, 2.0, 2.5, 3.0} °C × contamination rate {1, 5, 10, 20}% × 3 cities × 3 models × 30 draws × {directional, random} arms (12,960 model fits; deterministic seeds). Outcomes and metrics as in EXP-1. For each (city, model, δ, rate) the directional-minus-random contrast is tested with a paired bootstrap (2,000 resamples) and Wilcoxon signed-rank test, with Benjamini–Hochberg correction across the 216 contrasts (dropout) and the same for budget and population outcomes. Heat-map cells pool cities and models by δ and rate; parameter regions with non-positive contrasts are reported as boundary conditions. Full tables are in Table S11.

### EXP-9: realistic contamination mechanisms

At 10% contamination (δ = 2 °C, 30 draws, 3 cities × 3 models). (a) Imperfect targeting: the poisoner observes only proxies (z-scored population minus z-scored built-up fraction). With probability ρ a target is a true vulnerable cell; otherwise it is the highest-proxy non-vulnerable cell. ρ ∈ {0, 0.25, 0.5, 0.75, 1}. Realised targeting precision and recall are recorded per draw; the dropout–accuracy curve is reported. (b) Feature contamination: covariates of targeted vulnerable cells are altered in the compliant direction (NDVI raised to the city 75th percentile; built-up fraction lowered to the 25th percentile) while labels stay clean; the same outcomes are reported and compared with label contamination and random label contamination. Results are in Table S12.

### EXP-10: allocation-rule sensitivity

Top-list fractions {5, 10, 20}% × budget rules {uniform per cell, population-weighted, vulnerability-weighted} × {directional, random} at 10% contamination, 30 draws, 3 cities × 3 models. The vulnerability weights are the clipped, shifted vulnerability score (z(population) − z(NDVI)). For each rule the budget share reaching vulnerable cells is computed for the clean and contaminated rankings, and the difference is expressed per ¥10,000; vulnerable residents dropped from the list are expressed per 100,000 residents. Full results are in Table S10.

### EXP-11: case-library expansion

MEE typical-case batches 4, 12, 13 and 20, the MEE article on the Fangchuang and Kena judgments, one 12309 typical-case page and the Hebei 2025 typical-case release were retrieved and stored with retrieval metadata (seven documents; 14 entries, 13 new cases and one duplicate). Company names, amounts, quantities and procedural status were extracted verbatim and inserted in `data/expansion_records.csv` only after an exact substring check against the stored text (14/14 verified). Entries were de-duplicated against the base records; the Xi'an Kena entry duplicates RED-CRT-006 and is used only to refine the amount to ¥762,000. Batches were located through web search because the MEE index is not machine-harvestable in full; the expansion is therefore targeted, not exhaustive. Provincial penalty-disclosure portals, the damaged Yantai PDF and 12309 indictment texts remained inaccessible and are reported as coverage limits.

### EXP-12: LLM-coding robustness across prompt variants

Four prompt variants (A, B, B2 and D; same model family, separate contexts) coded all 40 base records. Fleiss' κ across the four raters was 0.93 for asset type, 0.79 for evidence of an environmental link and 0.88 for cross-validation status, and 0.31–0.62 for the other seven fields (role, chain tier, actor type and four mechanism scores); the full table is Table S13. A cross-family comparison was not possible without external API access and is recorded as a limitation.

### EXP-14: spatially clustered contamination and detection under clustering

(a) Clustered poisoning: contaminated cells are drawn as compact clusters around randomly placed "supplier" centres (service radius 4 km; centres drawn from the eligible pool; greedy accumulation until m cells are selected, with 4.5–16 cells per cluster on average depending on city and rate). All other settings follow EXP-7 (δ ∈ {0.5,…,3.0} °C × rates {1,5,10,20}% × 3 cities × 3 models × 30 draws × {directional, random}; 150 trees; deterministic seeds with a `cluster` tag); independent arms are the EXP-7 draws. (b) Detection under clustering: 10% directional contamination, δ = 2 °C, 3 cities × 30 draws under independent and clustered poisoning; the five audit strategies of EXP-8 are applied at coverage 1–30%, and the residual-score ROC AUC is computed for poisoned versus clean cells. Registered comparisons: clustered directional versus clustered random; clustered versus independent within arm; detection TPR/PPV/AUC by contamination mode.

### EXP-15: audit cost–recovery closed loop

Assumptions (explicit, not empirically observed audit fees): programme budget = ¥10,000 per priority (top-decile) cell; auditing a fraction f of all records costs 10fc per ¥10,000 of budget at cost c ∈ {¥50, ¥200, ¥500} per re-measured record; detected poisoned records are corrected, residual contamination is r(1 − TPR), and misallocation scales linearly with the contamination rate (checked against EXP-7: R² = 0.997). Recovered misallocation per ¥10,000 of budget = M10 × TPR, with M10 the population-weighted directional misallocation at 10% contamination (¥1,575). Net recovery = recovered − audit cost; recovered per ¥10,000 of audit budget = recovered / cost × 10,000. TPR is taken from the EXP-14 detection draws (90 city × draw units, 2,000-resample bootstrap). The analysis defines a feasibility boundary across the three cost tiers (Table S15C): it is a set of scenarios under assumed costs, not an estimate of operating net benefit.

### EXP-16: variance decomposition and random-effects pooling

Configuration means (3 cities × 3 models × 6 δ × 4 rates = 216) of the directional arm in EXP-7 were decomposed with an additive Type-II sums-of-squares model (city + model + δ + rate) for dropout, budget shift and population dropped; within-configuration draw variance was compared with total draw-level variance. Paired contrasts (directional − random, 9 city × model units per δ–rate cell; variance = s²/30) were pooled with a DerSimonian–Laird random-effects model giving pooled effect, 95% CI, τ², I², and a 95% prediction interval; the 15 zero-event configurations are listed separately.

### EXP-17: second case-library expansion

See "Expansion passes" above: MEE batches 4 and 12 (fetched in the NC round) and the Hebei 2025 third-party typical cases (fetched in this round) were added with verbatim quote checks and de-duplication; the corpus stands at 53 records (40 Chinese cases: 27 base plus 13 expansion). With N < 70, price-layer medians were re-checked but not re-estimated, and no regression or trend claim is made.

### EXP-18: second darknet-index snapshot and channel checks

The same 15 Ahmia queries were repeated several hours after the baseline (same public search page; no .onion host visited), together with eight additional English, Chinese and pinyin variants ("China satellite data", "China GIS shapefile", "huanjing jiance", "weijian shuju", "位置 数据", "遥感 影像", "地图 数据", "环境监测数据"). For each query we recorded the match count and the top-10 items; baseline and second-snapshot top-10 sets were compared. Two additional candidate Telegram channel names were previewed. This yields two same-day snapshots, not a time series; no trend is claimed.

### EXP-21: out-of-fold primary analysis

Identical to EXP-1 in cities, models, rates, arms, draws and contamination index sets (same `det_seed` key), except that predictions are out-of-fold: for each draw, KFold(5, shuffle, random_state = draw) splits the cells, each model is trained on the contaminated labels of the training folds and predicts the held-out fold (clean reference predictions use the same folds on clean labels); 200 trees. Rates 1–20%, three arms, 30 draws, 3 cities × 3 models (3,240 configuration-draws, 16,200 model fits). Pooled estimates use the cluster bootstrap over nine city–model configurations. EXP-1 (in-sample, 300 trees) is reported as a sensitivity.

### EXP-22: dose-matched controls

In-sample protocol of EXP-1 (300 trees, δ = 2 °C, 3 cities × 3 models × 4 rates × 30 draws), replacing the random arm with two controls at the same m: (i) nonvulnerable — m cells drawn from the non-vulnerable complement, lowered by δ (same target count, no vulnerable-cell dose); (ii) randsign — m vulnerable cells, each shifted by +δ or −δ with equal probability (same vulnerable-cell dose, no systematic direction). The directional arm is the EXP-1 directional arm (same seed key). Paired contrasts (directional − control) by draw; bootstrap CI, Wilcoxon, BH.

### EXP-23: allocation-rule reconciliation and audit-strategy paired tests

EXP-10 was rerun with the EXP-1 seed key so that the directional arm uses the same contamination draws as EXP-1/EXP-2 (uniform, population and vulnerability rules; top 5/10/20%; 30 draws; 3 cities × 3 models). Audit strategies were compared on the EXP-14 detection draws at 5%, 10% and 20% coverage (90 city × draw units per mode): paired difference in TPR versus random audit, 2,000-resample bootstrap CI, sign test, and Benjamini–Hochberg q across the four non-random strategies.

### EXP-19: majority-vote ensemble clean-ranking sensitivity

Reference list = cells in the top decile of predicted LST in at least two of three model classes (random forest, gradient boosting, ridge; 300 trees; seed 7; features as EXP-1); the same rule is applied to clean and contaminated fits. In-sample EXP-1 protocol at 10% contamination, delta = 2 °C, 30 draws; contamination index sets are identical to EXP-1 (`det_seed` key). Outcome: share of vulnerable cells in the clean majority-vote list that leave it after contamination (dropout), with a percentile bootstrap (2,000 resamples) over the 90 city-draw units. No out-of-fold version is reported; the ensemble is a ranking-sensitivity check, not a new primary analysis.

### EXP-24: Landsat 9 cross-validation of the Nanjing grid

Two Landsat 9 Collection 2 Level-2 scenes from the same WRS-2 path/row as the Landsat 8 Nanjing scene (120/038) were searched on the Microsoft Planetary Computer STAC API (`landsat-c2-l2`, platform `landsat-9`, cloud cover < 25%): `LC09_L2SP_120038_20220711_02_T1` (11 July 2022, cloud 4.2%) and `LC09_L2SP_120038_20220812_02_T1` (12 August 2022, cloud 10.3%). The study-area window of ST_B10, SR_B4, SR_B5 and QA_PIXEL was read through signed asset URLs, decoded with the same constants as the archive (ST_B10 DN × 0.00341802 + 149.0 − 273.15; SR DN × 2.75 × 10⁻⁵ − 0.2; QA_PIXEL bits 0–4), reprojected to the same 1-km UTM 50N grid by average resampling and joined to the 727 Nanjing cells by cell ID (alignment error 0 m). Agreement with the Landsat 8 values is reported over cells with Landsat 9 cloud fraction ≤ 0.10 (Pearson r, Spearman rho, mean difference, SD of differences, MAE for LST; Pearson r for NDVI). The scenes are one year later than the Landsat 8 scene, so absolute offsets mix sensor and weather/season; the check targets the cell-level spatial pattern on which the simulations rank.

### Compliance, ethics and data availability

URL allowlisting, per-host rate limiting (5 s), PII-pattern scanning (18-digit identity numbers with checksum, 11-digit mobile numbers, passport-like strings) and encrypted pseudonym mapping were implemented in a separate process (`pipeline/compliance_engine.py`). Because retrieval preceded the compliance process, it was run as a post-hoc audit: 103 snapshots scanned, 0 identity-number hits, 0 passport-like hits, 1 mobile-number-pattern hit, 0 URLs outside the amended allowlist. Public sources were already anonymised in most judicial and regulatory documents. No personal data are reported.

The de-identified record-level dataset (53 records: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records — and 13 new expansion cases; the 14 de-duplicated expansion entries include one duplicate refinement), codebooks, arbitration decisions, layered price tables, human-coding protocol and templates, archived cell-level inputs and all analysis scripts are openly available in the GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0); a DOI-bearing Zenodo archive of this release is available at https://doi.org/10.5281/zenodo.25627890 (concept DOI, which resolves to the latest version); a frozen human double-coding protocol for the interpretive fields is included there for future validation. Raw third-party web pages are not redistributed; retrieval metadata and hashes are retained. `run_all.py` rebuilds every table and figure from the stored data; the environment is recorded in `requirements.txt` and each experiment's `run_metadata.json`. The same cell-level tables are additionally deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`; recorded there as restricted access); the GitHub repository is the primary access route and contains an identical copy of the three-city tables together with `data/derived_data_README.md` (the Zenodo archive DOI is given above) (scene IDs, acquisition dates, GHSL R2023A epoch-2020 layers, 1-km aggregation chain and vulnerability definition).

**Ethics.** Institutional review was not required: the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data. Records are described as falsified only where a regulator, procuratorate or court made a finding; administrative findings are distinguished from criminal convictions. Darknet and Telegram accesses were limited to public indexes and public previews; no interaction with sellers occurred; no .onion host was visited.

**AI use.** Claude Code (Anthropic) was used as an automated assistant for retrieval, screening, first-pass coding, script writing, experiment execution and drafting; two coding passes and arbitration were performed by separate model contexts; LLMs are not authors and all outputs were reviewed by the authors.

**Author contributions (CRediT).** Y.C.: Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Visualization, Writing – original draft. Z.X.: Methodology, Software, Validation, Data curation, Writing – review & editing. S.Z.: Supervision, Funding acquisition, Project administration, Writing – review & editing.

**Competing interests.** The authors declare no competing interests.

**Funding.** National Social Science Fund of China, Youth Program (25CSH113).

## Supplementary Figures

![FigS1_supply_network](figures/FigS1_supply_network.png)

**Fig. S1 | Supply-chain co-occurrence network from coded fields.** Nodes are chain-tier × actor-type combinations and asset-type categories; edge width is the number of coded records in which two categories co-occur (n = 53 records). Interpretive categories are exploratory.

![FigS2_targeting_geometry](figures/FigS2_targeting_geometry.png)

**Fig. S2 | Targeting, direction and contamination geometry at 10% contamination (original three cities; in-sample EXP-1 design).**

![FigS3_allocation_misallocation](figures/FigS3_allocation_misallocation.png)

**Fig. S3 | Allocation consequences of directional contamination (out-of-fold primary analysis, original three cities).** Population-weighted budget share redirected away from vulnerable cells per ¥10,000 of top-decile budget, and vulnerable residents removed per 100,000.

![FigS4_PRISMA](figures/FigS4_PRISMA.png)

**Fig. S4 | Retrieval, screening and coding flow.** 103 base snapshots retrieved, 72 usable after screening, 40 coded base records, 7 expansion documents giving 14 entries (13 new cases and one duplicate refinement), 53 records in total.

![FigS5_clean_coverage_traits](figures/FigS5_clean_coverage_traits.png)

**Fig. S5 | Clean-list vulnerable coverage and city traits.** (a) Vulnerable share of the clean top decile by city (mean over three model classes). (b) City-level contrast against standardised traits; Spearman rank correlations, descriptive (n = 13).

![FigS6_spatial_scale](figures/FigS6_spatial_scale.png)

**Fig. S6 | Spatial scale: 1 km vs 500 m contrasts for the five new cities (random forest and ridge).**

![FigS7_dose_response](figures/FigS7_dose_response.png)

**Fig. S7 | Dose–response of vulnerable-cell dropout by contamination rate and arm (in-sample EXP-1 design, original three cities; 300 trees).**

![FigS8_detection](figures/FigS8_detection.png)

**Fig. S8 | Audit detection and cost–recovery (original three cities; in-sample baseline).** Residual-risk versus random audit; detection, precision and net recovery at assumed costs.

## Supplementary Tables

### Table S1

## A. Unit-price points (base 4 + expansion 6), with layer

| label | layer | unit_price_rmb | quantity | source |
|---|---|---|---|---|
| Shenzhen (RED-REG-004) | price | 170 | 2000 | main |
| Xiamen (RED-REG-002) | price | 2.59e+03 | 205 | main |
| Xi'an (RED-CRT-006) | proceeds | 3.43e+03 | 222 | main |
| Nanjing (RED-CRT-007) | price | 1.86e+04 | 85 | main |
| Guangdong Guohuan (EXP-R01) | price | 8.31e+03 | 80 | expansion |
| Bengbu Zeyu (EXP-R05) | proceeds | 108 | 71 | expansion |
| Kaifeng Guangyu (EXP-R06) | proceeds | 30 | 7382 | expansion |
| Deyang Hengda (EXP-R07) | proceeds | 45.6 | 43 | expansion |
| Shanxi Fangchuang (EXP-R08) | proceeds | 6.43e+03 | 172 | expansion |
| Zhangzhou Mingjin (EXP-R04) | price | 3e+03 | 8 | expansion |

## B. Base unit points by layer (recomputed with denominators)

| record_id | asset_type | layer | unit_price_base | unit_price_low | unit_price_high | denominator | denominator_note |
|---|---|---|---|---|---|---|---|
| RED-REG-004 | environmental_monitoring | price | 170 | 162 | 179 | ~2,000 reports | source: 近两千份; range for 1,900-2,100 |
| RED-REG-002 | environmental_monitoring | price | 2.59e+03 | 2.59e+03 | 3.23e+03 | 205 false reports | 530,000 is bank receipts (a lower bound on fees); if receipts cover 80% of fees, total fees = 530,000/0.8 and unit price = (530,000/0.8)/205 |
| RED-CRT-006 | environmental_monitoring | proceeds | 3.43e+03 | 3.43e+03 | 3.43e+03 | 222 false reports | illegal gains 76.2万元 (refined from 76万余元 by the MEE article, EXP-R09) |
| RED-CRT-007 | environmental_monitoring | price | 1.86e+04 | 1.86e+04 | 1.86e+04 | 85 false reports | fees; court treated full fee as illegal gains |
| RED-REG-005 | environmental_monitoring | price | 8.6e+04 | 8.6e+04 | 8.6e+04 | 1 EIA-acceptance package | project fee, not per report |
| RED-CRT-011 | location_trace | proceeds | 1.94 | 1.94 | 1.94 | 70,214 track records | illegal gains |
| RED-CRT-012 | location_trace | proceeds | 9.22 | 9.22 | 7.97 | 320+ track records | illegal gains |
| RED-CRT-010 | location_trace | proceeds | 1.14e+03 | 570 | 1.14e+03 | 1,000+ location records | 1,000 is a lower bound denominator -> 1,140 is an upper bound |
| RED-SEC-001 | gis_layer | proceeds | 5.71e+03 | 5.71e+03 | 5.71e+03 | 7 classified maps | proceeds; single sale, not a market price |
| RED-ECM-001 | other | price | 300 | 300 | 300 | 1 report | asking price, press investigation |
| RED-ECM-001 | other | price | 1e+03 | 1e+03 | 1e+03 | 1 report | second broker quote |
| RED-ECM-001 | other | price | 1.4e+03 | 1.4e+03 | 1.4e+03 | 1 report | claimed agency quote |
| RED-ECM-002 | other | price | 600 | 600 | 600 | 1 certificate set | asking price |

## C. All curated amounts with layer assignment

| record_id | asset_type | category_original | layer | amount_low | amount_high | unit | raw_text | note |
|---|---|---|---|---|---|---|---|---|
| RED-CRT-001 | environmental_monitoring | illicit_payment | proceeds | 1e+03 | 2e+03 | per person (hush money) | 好处费1000元、2000元 | two third-party O&M staff |
| RED-CRT-001 | environmental_monitoring | illicit_payment | proceeds | 3e+03 | 3e+03 | per person per month | 每人每月3000元 | 11 recruited field operators |
| RED-CRT-001 | environmental_monitoring | illicit_payment | proceeds | 1.6e+04 | 1.6e+04 | lump sum | 16000元指使屏蔽监控 | video blocking attempt (failed) |
| RED-CRT-006 | environmental_monitoring | illegal_gains | proceeds | 7.6e+05 | 7.6e+05 | total | 获利76万余元 | 222 false reports; derived ~3,423 RMB/report |
| RED-CRT-007 | environmental_monitoring | testing_fees | price | 1.58e+06 | 1.58e+06 | total | 检测总费用合计1579003元 | 85 false reports; derived ~18,576 RMB/report |
| RED-CRT-010 | location_trace | illegal_gains | proceeds | 1.14e+06 | 1.14e+06 | total (3 persons) | 共同获利114万余元 | 1000+ location records |
| RED-CRT-010 | location_trace | illegal_gains | proceeds | 3e+04 | 3e+04 | total (relay) | 杨某获利3万余元 | relay |
| RED-CRT-011 | location_trace | service_fee | price | 800 | 900 | per order | 每单收取800元至900元不等 | GPS installation order |
| RED-CRT-011 | location_trace | service_fee | price | 300 | 300 | per order (sticker) | 每单300元的价格 | recruiting 'sticker' personnel |
| RED-CRT-011 | location_trace | illegal_gains | proceeds | 1.36e+05 | 1.36e+05 | total | 违法所得13.6万元 | 70,214 vehicle track records |
| RED-CRT-012 | location_trace | sale_price | price | 450 | 500 | per package | 以450元、500元的价格，打包售卖 | two WeChat buyers |
| RED-CRT-012 | location_trace | illegal_gains | proceeds | 2.95e+03 | 2.95e+03 | total | 非法获利人民币2950元 | 320+ records |
| RED-REG-002 | environmental_monitoring | billing_amount | price | 5.3e+05 | 5.3e+05 | total (bank receipts) | 银行回执金额53万余元 | 205 false reports; derived ~2,585 RMB/report |
| RED-REG-004 | environmental_monitoring | testing_fees | price | 3.4e+05 | 3.4e+05 | total | 近两千份检验（测）报告收费金额为34万余元 | motor vehicle emission tests |
| RED-REG-005 | environmental_monitoring | service_fee | price | 8.6e+04 | 8.6e+04 | per project | 以人民币86000元的价格委托中介 | EIA acceptance falsification package |
| RED-SEC-001 | gis_layer | sale_price | price | 4e+04 | 4e+04 | total (7 maps) | 获利4万元 | 7 classified terrain maps; derived ~5,714 RMB/map |
| RED-SEC-004 | environmental_monitoring | equipment_price | equipment | 300 | 900 | device | 售价仅几百元的家用气象站 | equipment, not data |
| RED-ECM-001 | other | sale_price | price | 300 | 300 | per report | “直出”报告300元一份 | fake furniture test report |
| RED-ECM-001 | other | sale_price | price | 1e+03 | 1e+03 | per report | 1000元一份 | second broker quote |
| RED-ECM-001 | other | sale_price | price | 1.4e+03 | 1.4e+03 | per report | “必维”直出报告1400元一份 | claimed agency quote |
| RED-ECM-001 | other | benchmark_price | benchmark | 5e+03 | 5e+03 | per report | 真实气候箱法送样实测约5000元 | legitimate test benchmark |
| RED-ECM-002 | other | sale_price | price | 600 | 600 | per set (3-yr review) | 一套费用600元，包含三年年审 | qualification certificate |
| RED-CRT-004 | environmental_monitoring | damage | damage | 2.92e+06 | 2.92e+06 | total | 大气环境损害价值为291.87186万元 | damage valuation, not price |
| RED-CRT-005 | environmental_monitoring | damage | damage | 6.37e+04 | 6.37e+04 | total | 生态环境损害赔偿人民币63664.92元 | damage |
| RED-CRT-008 | environmental_monitoring | damage | damage | 1.6e+05 | 1.6e+05 | total | 生态环境损害赔偿金16万余元 | damage |
| RED-CRT-006 | environmental_monitoring | penalty | penalty | 2e+05 | 2e+05 | company fine | 罚金人民币二十万元 | penalty |
| RED-CRT-007 | environmental_monitoring | penalty | penalty | 1e+06 | 1e+06 | company fine | 罚金100万元 | penalty |
| RED-REG-006 | environmental_monitoring | penalty | penalty | 1.46e+05 | 1.46e+05 | personal fine | 罚款壹拾肆万陆千元整 | penalty on manager: RMB 146,000 (14.6万元) |
### Table S2

Ahmia public index (15 queries): shapefile; GIS data; satellite imagery; remote sensing; location data; phone location; geolocation data; NDVI; land cover; population data; mobility data; drone imagery; LiDAR; environmental data; maps.

| Engine | Channel | Query | Hits | Time |
|---|---|---|---|---|
| bing | test | `生态环境部 监测数据弄虚作假 典型案例 第三方运维` | 10 | 2026-12-24T09:23:53+08:00 |
| bing | test | `环境监测 篡改 破坏计算机信息系统罪 判决` | 9 | 2026-12-24T09:23:54+08:00 |
| bing | test | `第三方环保服务机构弄虚作假 典型案例` | 10 | 2026-12-24T09:23:55+08:00 |
| ddg | test | `生态环境部 监测数据弄虚作假 典型案例 第三方运维` | 0 | 2026-12-24T09:23:58+08:00 |
| ddg | test | `site:mee.gov.cn 监测数据弄虚作假 典型案例` | 0 | 2026-12-24T09:23:59+08:00 |
| ddg | test | `环境监测 篡改 破坏计算机信息系统罪 判决书` | 0 | 2026-12-24T09:24:00+08:00 |
| bing | test2 | `生态环境部 监测数据弄虚作假 典型案例` | 10 | 2026-12-24T09:24:01+08:00 |
| so360 | test | `生态环境部 监测数据弄虚作假 典型案例 第三方运维` | 6 | 2026-12-24T09:24:33+08:00 |
| gnews | test | `环境监测数据造假 判决 破坏计算机信息系统罪` | 1 | 2026-12-24T09:24:35+08:00 |
| so360 | test | `生态环境部 监测数据弄虚作假 典型案例 第三方运维` | 6 | 2026-12-24T09:25:05+08:00 |
### Table S3

#### Negative result — systematic search for an illicit environmental training-data market

**Date:** 2026-12-24 (Asia/Shanghai). **Protocol:** `00_protocol/protocol.md`. **Status:** pre-registered search executed; no illicit market in environmental training data (canopy inventories, population grids, land-surface-temperature layers) was observed.

## 1. What was searched

### Ahmia public darknet index (index page only; no .onion host visited)

15 queries; matches are capped at 100 by the index for broad terms.

| Query | Matches | Relevant listings (asset) |
|---|---|---|
| `shapefile` | 3 | ANPR camera site map shapefile (gis_layer, not environmental); two unrelated phpMyAdmin pages |
| `GIS data` | 100 | Parcel GIS map pull (gis_layer); otherwise unrelated |
| `satellite imagery` | 100 | “SATELLITE HACKER” service ads (not data); unrelated |
| `remote sensing` | 100 | none relevant |
| `location data` | 100 | 30-day device location histories (location_trace, not environmental) |
| `phone location` | 100 | phone-location tracking service ads (location_trace) |
| `geolocation data` | 100 | IP/camera geolocation listings (location_trace) |
| `NDVI` | 1 | none relevant |
| `land cover` | 100 | none relevant |
| `population data` | 100 | none relevant (only generic card-data directories) |
| `mobility data` | 100 | none relevant |
| `drone imagery` | 100 | counter-drone hardware ads (not data) |
| `LiDAR` | 49 | none relevant |
| `environmental data` | 100 | none relevant |
| `maps` | 100 | vehicle emissions-defeat map files (other); no environmental datasets |

Relevant Ahmia listings coded as records: RED-DRK-001 (ANPR camera site map), RED-DRK-002 (parcel GIS), RED-DRK-003/RED-DRK-004 (device location histories), RED-DRK-005 (DPF/EGR delete maps). None is an environmental-purpose dataset sale.

### Telegram public previews (t.me/s/*, read-only, no account)

- @iran_shapefile — 3.47K subscribers; offers Iranian provincial shapefiles/DEM via admin @GeoLand1 and lists open data portals (single source; price not stated).
- @gishusam — 2.85K subscribers; sells GIS/remote-sensing analysis and mapping services (NDVI, LULC, LST), quoting on request.
- Two channels only (planned 50+ not reached in-session); both are distribution/service channels, not an open marketplace for environmental training data.

### Darknet-intelligence reports (secondary)

- 0.zone daily intelligence (2025-12-18): seller “Frenshyny” claims a “Chinese satellite database” for sale, price unknown, contact via Telegram; 0.zone states it does not verify listings (coded RED-DRK-007, unverified).
- 数世咨询/0.zone monthly report (2026-07): “K-Defense” Korean national geospatial building data (SHP+CSV) offered by “mosad”, price unknown (coded RED-DRK-008, unverified).

### Chinese e-commerce public search pages

- Taobao public search (4 queries: 卫星影像 定制 / 高分辨率影像 / 环境检测报告 / 手机信令数据) returned a JavaScript/login shell with no listings.
- Xianyu (www.xianyu.com) unreachable from the host.
- Substitute evidence: a two-outlet press investigation of “direct-output” furniture test reports (¥300–¥1,400 per report; RED-ECM-001) and a regulator/press case on formaldehyde-testing qualification certificates (¥600 per set; RED-ECM-002) — adjacent certification products, not environmental monitoring or training data.

## 2. What was not observed

- `canopy_tree`: 0 records. `population_grid`: 0 records.
- `remote_sensing`: 1 record, an unverified darknet claim (RED-DRK-007), no price, no sample, no independent confirmation.
- `gis_layer`: 8 records; 5 unverified darknet/Telegram listings, 1 classified-map sale to an overseas institution (RED-SEC-001), 2 illegal surveying/weather-station cases — none an environmental training-data market.
- No record anywhere in the 40 coded records shows environmental training data sold to a planning agency or an environmental model.

## 3. Interpretation

The negative result is informative: the observed illicit activity concentrates at the compliance-record layer (falsified monitoring, carbon and emission-test reports), not at the environmental training-data layer. This is a scope condition of the claim: the threat documented here is to the integrity of compliance measurement, and the link to AI-assisted adaptation allocation remains a risk chain, not an observed market.
### Table S4

## Base records

| record_id | source_type | asset_type | role | tier | env_link | cross_validation | price_or_quantity | structural | learning | demand | institutional | sentence_outcome | prosecution_year |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RED-CRT-001 | court | environmental_monitoring | demand | acquisition | direct | multi_source | 拉拢参与每人每月3000元；运维人员好处费1000元、2000元；16000元指使屏蔽监控（涉案金额，非数据售价） | 2 | 2 | 2 | 2 | 张文清有期徒刑2年；张烨、张永鹏各1年；先河运维崔勇勇8个月、张安6个月；其余11人拘役4-6个月缓刑 | 2018 |
| RED-CRT-002 | procuratorate | environmental_monitoring | supply | processing | direct | single_source | 排污企业及两家第三方机构各被罚30万元以上（罚款，非交易价） | 1 | 1 | 1 | 1 | 2名运维人员犯污染环境罪获刑；排污企业及两机构各罚30万元以上 | 2024 |
| RED-CRT-003 | court | environmental_monitoring | supply | processing | direct | single_source | none_stated | 1 | 0 | 0 | 1 | 有期徒刑1年 | 2025 |
| RED-CRT-004 | court | environmental_monitoring | supply | processing | direct | single_source | 大气环境损害价值291.87186万元（损害额，非交易价） | 1 | 0 | 1 | 1 | 弓某林2年；刘某刚1年6个月缓2年6个月罚金5万；袁某1年缓2年罚金2万；吕某平1年缓2年 | 2023 |
| RED-CRT-005 | court | environmental_monitoring | full_chain | processing | direct | single_source | 生态环境损害赔偿63664.92元；罚金1万元（罚款，非交易价） | 1 | 0 | 1 | 1 | 李某某等三人9/8/8个月并处罚金；两公司罚金4万/2万；连带赔偿63664.92元 | 2025 |
| RED-CRT-006 | court | environmental_monitoring | supply | monetization | direct | multi_source | 违法所得76万余元；虚假报告222份；罚金20万元（罚款，非交易价） | 1 | 0 | 2 | 1 | 单位罚金20万；六被告人1年2个月至9个月+从业禁止3年 | 2024 |
| RED-CRT-007 | court | environmental_monitoring | supply | monetization | direct | multi_source | 检测总费用1,579,003元；虚假报告85份；罚金100万元（罚款，非交易价） | 2 | 2 | 2 | 1 | 单位罚金100万；曹某平、钱某、郑某生2年3个月至1年6个月，罚金30万至12万；二审维持 | 2024 |
| RED-CRT-008 | court | environmental_monitoring | supply | processing | direct | single_source | 罚金30万元；生态环境损害赔偿16万余元；为400余辆机动车出具虚假证明（罚款，非交易价） | 1 | 1 | 1 | 1 | 单位罚金30万；陈某某等1年6个月至8个月；赔偿16万余元 | 2025 |
| RED-CRT-009 | court | environmental_monitoring | supply | acquisition | direct | single_source | none_stated | 1 | 0 | 1 | 1 | 有期徒刑2年缓刑2年 | 2011 |
| RED-CRT-010 | court | location_trace | brokerage | monetization | indirect | multi_source | 共同获利114万余元；杨某获利3万余元；非法查询位置信息1000余条 | 2 | 0 | 2 | 2 | 4人3年6个月至1年，罚金50万至4万；公益赔偿3万至9万余元 | 2025 |
| RED-CRT-011 | procuratorate | location_trace | full_chain | monetization | indirect | single_source | 每单800–900元；招募贴手每单300元；邹某违法所得13.6万元（70214条）；原始轨迹数据500余万条 | 1 | 0 | 1 | 1 | 邹某4年至1年3个月不等并处罚金 | 2026 |
| RED-CRT-012 | court | location_trace | brokerage | monetization | indirect | single_source | 以450元、500元打包售卖；非法获利2950元；获取轨迹320余条 | 0 | 0 | 2 | 0 | 有期徒刑11个月，罚金4000元；公益赔偿2950元 | 2025 |
| RED-DRK-001 | darknet_index | gis_layer | supply | monetization | indirect | unverified | none_stated | 0 | 0 | 0 | 0 | none | 2026 |
| RED-DRK-002 | darknet_index | gis_layer | supply | monetization | direct | unverified | none_stated | 0 | 0 | 0 | 0 | none | 2026 |
| RED-DRK-003 | darknet_index | location_trace | supply | monetization | indirect | unverified | none_stated | 0 | 0 | 0 | 0 | none | 2026 |
| RED-DRK-004 | darknet_index | location_trace | supply | monetization | indirect | unverified | none_stated | 0 | 0 | 0 | 0 | none | 2026 |
| RED-DRK-005 | darknet_index | other | supply | monetization | indirect | unverified | none_stated | 0 | 0 | 0 | 0 | none | 2026 |
| RED-DRK-007 | darknet_index | remote_sensing | supply | monetization | direct | unverified | 价格未知（卖家要求通过Telegram联系获取价格和证明） | 0 | 0 | 0 | 0 | none (listing) | 2025 |
| RED-DRK-008 | darknet_index | gis_layer | supply | monetization | direct | unverified | 价格未知 | 0 | 0 | 0 | 0 | none (listing) | 2026 |
| RED-ECM-001 | news | other | supply | monetization | indirect | single_source | “直出”检测报告300元/份；另一中介1000元/份；自称代理称1400元/份；真实送样实测约5000元 | 1 | 1 | 1 | 1 | （报道；无判决） | 2026 |
| RED-ECM-002 | news | other | supply | monetization | indirect | single_source | 600元/套，包含三年年审 | 0 | 1 | 1 | 1 | （报道） | 2025 |
| RED-INT-001 | news | location_trace | brokerage | monetization | indirect | single_source | none_stated（和解令无金钱处罚） | 1 | 0 | 1 | 2 | 拟议和解令：10年禁令，无金钱处罚 | 2026 |
| RED-INT-002 | academic | location_trace | brokerage | monetization | indirect | single_source | none_stated | 0 | 0 | 0 | 1 | n/a | 2026 |
| RED-REG-001 | regulator | environmental_monitoring | supply | processing | direct | multi_source | 咨询合同承诺“可为电厂碳排放配额扭亏为盈，实现配额富裕”（合同金额未公开） | 1 | 1 | 1 | 1 | 通报（未载刑罚） | 2022 |
| RED-REG-002 | regulator | environmental_monitoring | supply | monetization | direct | single_source | 虚假监测报告205份；银行回执金额53万余元；涉及75家排污单位 | 1 | 0 | 1 | 1 | 涉嫌提供虚假证明文件罪移送（未载判决） | 2024 |
| RED-REG-003 | regulator | environmental_monitoring | supply | processing | direct | single_source | none_stated | 0 | 1 | 0 | 1 | 涉嫌提供虚假证明文件罪（二年内两次处罚后再犯） | 2024 |
| RED-REG-004 | regulator | environmental_monitoring | supply | monetization | direct | single_source | 近两千份检验（测）报告收费金额34万余元 | 0 | 0 | 0 | 1 | 移送公安追究刑事责任（未载判决） | 2026 |
| RED-REG-005 | regulator | environmental_monitoring | full_chain | monetization | direct | single_source | 以人民币86000元的价格委托中介（全链条造假服务费） | 1 | 0 | 1 | 1 | 涉案人员被采取强制措施（见原文） | 2026 |
| RED-REG-006 | regulator | environmental_monitoring | demand | processing | direct | single_source | 罚款146万元（对主管人员，罚款，非交易价） | 0 | 0 | 0 | 1 | 罚款146,000元（对主管人员，14.6万元） | 2025 |
| RED-REG-007 | regulator | environmental_monitoring | demand | processing | direct | single_source | none_stated | 1 | 0 | 0 | 1 | 行政处罚（主管人员） | 2026 |
| RED-REG-008 | regulator | environmental_monitoring | supply | processing | direct | single_source | none_stated | 0 | 0 | 0 | 1 | 调查处理（未载） | 2026 |
| RED-REG-009 | regulator | environmental_monitoring | supply | processing | direct | single_source | none_stated | 0 | 1 | 1 | 1 | 调查处理（未载） | 2026 |
| RED-SEC-001 | news | gis_layer | supply | monetization | direct | single_source | 获利4万元（私自扫描7幅涉密地形图发送境外） | 1 | 0 | 1 | 1 | 有期徒刑15年，剥夺政治权利5年，没收个人财产5万元 | 2025 |
| RED-SEC-002 | news | gis_layer | demand | acquisition | direct | single_source | none_stated | 1 | 1 | 1 | 1 | 相关企业和责任人被依法追责（未载） | 2024 |
| RED-SEC-003 | news | gis_layer | demand | acquisition | direct | single_source | none_stated | 1 | 1 | 1 | 1 | 相关责任人被依法追责（未载） | 2026 |
| RED-SEC-004 | news | environmental_monitoring | supply | acquisition | direct | single_source | 家用气象站售价几百元（设备价格，非数据价格） | 0 | 0 | 0 | 1 | 行政处罚（3万元以下） | 2026 |
| RED-SEC-005 | news | environmental_monitoring | supply | acquisition | direct | single_source | none_stated | 0 | 0 | 0 | 1 | 及时处置（未载） | 2026 |
| RED-SEC-006 | news | environmental_monitoring | supply | acquisition | direct | single_source | none_stated | 1 | 0 | 0 | 1 | 联合处置并拆除全部违建站点（未载） | 2026 |
| RED-TLG-001 | telegram | gis_layer | supply | monetization | direct | unverified | none_stated（经管理员@GeoLand1获取） | 0 | 0 | 0 | 0 | none | 2026 |
| RED-TLG-002 | telegram | gis_layer | supply | monetization | direct | unverified | none_stated（称先给出初步价格与时长评估） | 0 | 0 | 1 | 0 | none | 2026 |

## Expansion entries

| exp_id | source_type | title | asset_type | volume | amount_rmb | amount_layer | quote_verified | note |
|---|---|---|---|---|---|---|---|---|
| EXP-R01 | regulator | 广东国环检测技术股份有限公司环境监测弄虚作假案 | environmental_monitoring | 80 false reports (300+ reviewed); 45 polluting units | 6.65e+05 | price | True | MEE 13th batch (2023-02-27); court: fine 20万, 5 persons 1y9m-1y2m; derived 8,311 RMB/report |
| EXP-R02 | regulator | 格林斯凯（上海）环保科技发展有限公司故意更换监测样品案 | environmental_monitoring | 5 CEMS comparison reports | nan | price | True | MEE 13th batch; fine 18万 + principal 1.3万; no transaction amount |
| EXP-R03 | regulator | 江苏南京联顺机动车检测服务有限公司出具虚假检测报告案 | environmental_monitoring | not stated | nan | price | True | MEE 13th batch; OBD cheat device; no amount |
| EXP-R04 | regulator | 福建漳州铭进汽车检测服务有限公司放宽检验标准、替车检验案 | environmental_monitoring | 8 vehicles (3 tractors + 5 trailers) used for substitute testing | 2.4e+04 | price | True | MEE 20th batch (2024-10-30); fee 3,000+/vehicle x 8; fine 10.8万; 6 criminal suspects |
| EXP-R05 | regulator | 安徽泽宇机动车安全综合检测有限公司替车检验案 | environmental_monitoring | 71 false reports | 7.7e+03 | proceeds | True | MEE 20th batch; fine 27.5万, confiscation 7,700 (derived 108.5 RMB/report proceeds) |
| EXP-R06 | regulator | 河南开封广驭机动车检测有限公司使用OBD作弊器案 | environmental_monitoring | 7,382 vehicles | 2.21e+05 | proceeds | True | MEE 20th batch; fine 35.6万, confiscation 221,460 (derived 30.0 RMB/vehicle proceeds) |
| EXP-R07 | regulator | 四川德阳恒达安通机动车检测服务有限公司篡改伪造排放检验报告案 | environmental_monitoring | 43 reports | 1.96e+03 | proceeds | True | MEE 20th batch; fine 30万, confiscation 1,960 (derived 45.6 RMB/report proceeds) |
| EXP-R08 | regulator | 山西方创环境检测有限公司提供虚假证明文件案 | environmental_monitoring | 172 false reports | 1.11e+06 | proceeds | True | MEE article 2024-10-13; fine 20万; 3 persons 1.5y-1y; derived 6,430 RMB/report proceeds |
| EXP-R09 | regulator | 西安科纳检测校准有限公司提供虚假证明文件案（与 RED-CRT-006 同一案，精确化金额） | environmental_monitoring | 222 false reports | 7.62e+05 | proceeds | True | duplicate of RED-CRT-006; used only to refine amount from 76万余元 to 76.2万元 |
| EXP-R10 | procuratorate | 江苏 C 检测科技有限公司为排污单位出具虚假检测报告案 | environmental_monitoring | not stated | nan | price | True | 12309 Jiangsu typical cases; C prosecuted Dec 2024 for providing false certification documents; no amounts |
| EXP-R11 | regulator | 安徽绿实检测技术有限公司伪造比对监测数据、出具虚假比对监测报告案 | environmental_monitoring | not stated | nan | price | True | MEE 4th batch (2022-06-09); fine 10万元 + legal representative 4.48万元; no transaction amount |
| EXP-R12 | regulator | 江苏坤奕环境技术股份有限公司篡改自动监测数据案（第三方运维） | environmental_monitoring | not stated | nan | price | True | MEE 12th batch (2023-02-15); contracted O&M company tampered sampling line; case transferred to public security; no amount |
| EXP-R13 | regulator | 河北开卓环境检测服务有限公司出具虚假监测报告案 | environmental_monitoring | not stated | nan | price | True | Hebei 2025 typical cases (1 July 2025); sampling-time mismatch and pressure values inconsistent with blank samples; fine 20万元; no quantity |
| EXP-R14 | regulator | 北京华成星科检测服务有限公司出具虚假监测报告案 | environmental_monitoring | not stated | nan | price | True | Hebei 2025 typical cases; one sampling gun used for a 10-parameter stack comparison report; fine 16.5万元; no transaction amount |
### Table S5

## A. Summary by configuration (30 draws each): mean and 95% CI

| city | model | arm | rate_pct | n_draws | dropout_pct_mean | dropout_pct_lo | dropout_pct_hi | jaccard_mean | spearman_rho_mean | bias_vulnerable_c_mean | budget_shift_per_10k_mean | vuln_pop_dropped_per_100k_mean | vuln_pop_dropped_per_100k_lo | vuln_pop_dropped_per_100k_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| beijing | gbm | directional | 1.00 | 30 | 16.39 | 12.36 | 20.42 | 0.90 | 0.18 | -0.11 | 344.57 | 306.10 | 219.49 | 392.71 |
| beijing | rf | directional | 1.00 | 30 | 8.18 | 6.03 | 10.34 | 0.95 | 0.18 | -0.10 | 178.42 | 141.54 | 104.34 | 178.73 |
| beijing | ridge | directional | 1.00 | 30 | 0.00 | 0.00 | 0.00 | 0.99 | 0.25 | -0.15 | -11.86 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | directional | 1.00 | 30 | 9.92 | 8.71 | 11.13 | 0.87 | 0.65 | -0.08 | 43.94 | 3061.50 | 2488.86 | 3634.14 |
| nanjing | rf | directional | 1.00 | 30 | 6.67 | 5.13 | 8.21 | 0.91 | 0.64 | -0.05 | 24.62 | 2272.77 | 1579.37 | 2966.16 |
| nanjing | ridge | directional | 1.00 | 30 | 0.78 | 0.41 | 1.15 | 0.99 | 0.56 | 0.11 | 7.18 | 416.33 | 217.19 | 615.49 |
| shanghai | gbm | directional | 1.00 | 30 | 11.81 | 10.53 | 13.08 | 0.87 | 0.64 | -0.06 | 237.93 | 1609.41 | 1344.70 | 1874.12 |
| shanghai | rf | directional | 1.00 | 30 | 12.04 | 10.69 | 13.40 | 0.90 | 0.60 | -0.09 | 227.82 | 1336.04 | 1117.77 | 1554.30 |
| shanghai | ridge | directional | 1.00 | 30 | 3.20 | 2.86 | 3.55 | 0.97 | 0.49 | -0.17 | 60.63 | 259.93 | 231.38 | 288.48 |
| beijing | gbm | directional | 5.00 | 30 | 50.28 | 44.24 | 56.32 | 0.84 | 0.10 | -0.45 | 1588.87 | 993.38 | 870.38 | 1116.38 |
| beijing | rf | directional | 5.00 | 30 | 46.06 | 41.31 | 50.81 | 0.90 | 0.11 | -0.46 | 1282.23 | 808.17 | 720.90 | 895.45 |
| beijing | ridge | directional | 5.00 | 30 | 0.00 | 0.00 | 0.00 | 0.89 | 0.17 | -0.34 | -114.61 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | directional | 5.00 | 30 | 25.25 | 23.60 | 26.90 | 0.75 | 0.64 | -0.41 | 245.48 | 7414.91 | 6797.10 | 8032.72 |
| nanjing | rf | directional | 5.00 | 30 | 20.96 | 19.39 | 22.54 | 0.79 | 0.62 | -0.39 | 167.26 | 5930.17 | 5383.90 | 6476.44 |
| nanjing | ridge | directional | 5.00 | 30 | 6.45 | 6.08 | 6.83 | 0.92 | 0.55 | -0.11 | 64.01 | 2704.27 | 2571.64 | 2836.90 |
| shanghai | gbm | directional | 5.00 | 30 | 45.09 | 42.71 | 47.47 | 0.65 | 0.59 | -0.45 | 1867.28 | 6474.97 | 6095.57 | 6854.37 |
| shanghai | rf | directional | 5.00 | 30 | 37.10 | 35.41 | 38.78 | 0.74 | 0.55 | -0.49 | 1410.05 | 4378.35 | 4093.32 | 4663.39 |
| shanghai | ridge | directional | 5.00 | 30 | 10.26 | 9.96 | 10.56 | 0.88 | 0.44 | -0.39 | 101.86 | 869.13 | 848.99 | 889.28 |
| beijing | gbm | directional | 10.00 | 30 | 70.00 | 66.28 | 73.72 | 0.77 | 0.01 | -0.89 | 2428.13 | 1403.51 | 1326.81 | 1480.21 |
| beijing | rf | directional | 10.00 | 30 | 74.55 | 70.41 | 78.68 | 0.85 | 0.02 | -0.92 | 2400.80 | 1307.07 | 1235.70 | 1378.44 |
| beijing | ridge | directional | 10.00 | 30 | 34.44 | 32.27 | 36.62 | 0.79 | 0.08 | -0.59 | 103.51 | 114.58 | 105.49 | 123.67 |
| nanjing | gbm | directional | 10.00 | 30 | 40.00 | 37.76 | 42.24 | 0.64 | 0.61 | -0.84 | 604.25 | 11874.94 | 10994.85 | 12755.04 |
| nanjing | rf | directional | 10.00 | 30 | 35.26 | 33.37 | 37.16 | 0.69 | 0.60 | -0.82 | 407.81 | 10102.84 | 9333.05 | 10872.62 |
| nanjing | ridge | directional | 10.00 | 30 | 10.28 | 9.99 | 10.57 | 0.88 | 0.53 | -0.40 | 99.70 | 3925.16 | 3863.11 | 3987.21 |
| shanghai | gbm | directional | 10.00 | 30 | 76.48 | 74.66 | 78.31 | 0.48 | 0.52 | -0.96 | 4400.25 | 10242.29 | 9987.85 | 10496.74 |
| shanghai | rf | directional | 10.00 | 30 | 63.44 | 61.71 | 65.17 | 0.61 | 0.47 | -1.01 | 3228.07 | 7043.68 | 6820.60 | 7266.77 |
| shanghai | ridge | directional | 10.00 | 30 | 23.99 | 23.38 | 24.59 | 0.78 | 0.37 | -0.66 | 506.33 | 1864.20 | 1826.71 | 1901.70 |
| beijing | gbm | directional | 20.00 | 30 | 95.00 | 92.99 | 97.01 | 0.73 | -0.14 | -1.81 | 3724.74 | 1904.90 | 1861.46 | 1948.34 |
| beijing | rf | directional | 20.00 | 30 | 100.00 | 100.00 | 100.00 | 0.85 | -0.13 | -1.88 | 3606.07 | 1756.18 | 1756.18 | 1756.18 |
| beijing | ridge | directional | 20.00 | 30 | 100.00 | 100.00 | 100.00 | 0.60 | -0.09 | -1.08 | 1120.82 | 406.42 | 406.42 | 406.42 |
| nanjing | gbm | directional | 20.00 | 30 | 71.08 | 69.46 | 72.71 | 0.44 | 0.57 | -1.69 | 2469.95 | 20305.45 | 19714.80 | 20896.09 |
| nanjing | rf | directional | 20.00 | 30 | 67.02 | 65.29 | 68.74 | 0.48 | 0.56 | -1.68 | 2228.19 | 17838.49 | 17291.69 | 18385.28 |
| nanjing | ridge | directional | 20.00 | 30 | 18.72 | 18.41 | 19.03 | 0.79 | 0.49 | -0.94 | 203.59 | 7149.96 | 7084.73 | 7215.19 |
| shanghai | gbm | directional | 20.00 | 30 | 95.83 | 95.83 | 95.83 | 0.40 | 0.31 | -1.91 | 7241.76 | 12874.83 | 12874.83 | 12874.83 |
| shanghai | rf | directional | 20.00 | 30 | 95.16 | 95.16 | 95.16 | 0.45 | 0.28 | -1.98 | 6666.77 | 10416.55 | 10416.55 | 10416.55 |
| shanghai | ridge | directional | 20.00 | 30 | 45.10 | 45.10 | 45.10 | 0.62 | 0.22 | -1.14 | 1435.48 | 3790.62 | 3790.62 | 3790.62 |
| beijing | gbm | random | 1.00 | 30 | 4.72 | 2.41 | 7.03 | 0.90 | 0.20 | -0.05 | 18.31 | 90.06 | 43.12 | 137.00 |
| beijing | rf | random | 1.00 | 30 | 1.82 | 0.49 | 3.14 | 0.95 | 0.20 | -0.03 | -66.96 | 34.51 | 8.02 | 60.99 |
| beijing | ridge | random | 1.00 | 30 | 0.00 | 0.00 | 0.00 | 0.99 | 0.27 | -0.12 | 2.13 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | random | 1.00 | 30 | 5.92 | 4.88 | 6.95 | 0.90 | 0.65 | -0.03 | 4.43 | 1740.52 | 1260.10 | 2220.93 |
| nanjing | rf | random | 1.00 | 30 | 2.90 | 1.70 | 4.09 | 0.94 | 0.64 | 0.02 | -9.28 | 1071.76 | 564.02 | 1579.50 |
| nanjing | ridge | random | 1.00 | 30 | 0.00 | 0.00 | 0.00 | 0.99 | 0.57 | 0.14 | -7.58 | 0.00 | 0.00 | 0.00 |
| shanghai | gbm | random | 1.00 | 30 | 3.56 | 2.76 | 4.37 | 0.90 | 0.65 | 0.01 | -11.57 | 446.25 | 324.98 | 567.51 |
| shanghai | rf | random | 1.00 | 30 | 3.06 | 2.30 | 3.83 | 0.94 | 0.61 | -0.01 | -3.13 | 266.99 | 180.45 | 353.53 |
| shanghai | ridge | random | 1.00 | 30 | 1.37 | 1.05 | 1.70 | 0.99 | 0.50 | -0.13 | 48.61 | 109.79 | 83.63 | 135.95 |
| beijing | gbm | random | 5.00 | 30 | 10.56 | 6.72 | 14.39 | 0.82 | 0.20 | -0.12 | 137.28 | 208.40 | 125.93 | 290.87 |
| beijing | rf | random | 5.00 | 30 | 6.67 | 3.71 | 9.62 | 0.88 | 0.20 | -0.11 | -124.14 | 120.68 | 66.32 | 175.04 |
| beijing | ridge | random | 5.00 | 30 | 0.00 | 0.00 | 0.00 | 0.97 | 0.27 | -0.20 | -18.01 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | random | 5.00 | 30 | 9.42 | 8.12 | 10.72 | 0.85 | 0.65 | -0.10 | 5.23 | 2915.65 | 2375.02 | 3456.28 |
| nanjing | rf | random | 5.00 | 30 | 5.09 | 3.93 | 6.25 | 0.89 | 0.64 | -0.07 | -41.07 | 1533.51 | 1065.16 | 2001.87 |
| nanjing | ridge | random | 5.00 | 30 | 0.78 | 0.36 | 1.20 | 0.98 | 0.56 | 0.06 | -3.89 | 411.01 | 190.69 | 631.33 |
| shanghai | gbm | random | 5.00 | 30 | 10.28 | 9.15 | 11.40 | 0.81 | 0.65 | -0.07 | 54.84 | 1356.20 | 1171.00 | 1541.41 |
| shanghai | rf | random | 5.00 | 30 | 8.66 | 7.48 | 9.84 | 0.86 | 0.60 | -0.09 | -7.23 | 948.01 | 803.25 | 1092.77 |
| shanghai | ridge | random | 5.00 | 30 | 1.24 | 0.77 | 1.71 | 0.98 | 0.50 | -0.21 | 16.42 | 94.58 | 58.26 | 130.91 |
| beijing | gbm | random | 10.00 | 30 | 15.28 | 10.71 | 19.85 | 0.78 | 0.20 | -0.22 | 158.61 | 284.32 | 198.41 | 370.23 |
| beijing | rf | random | 10.00 | 30 | 16.06 | 11.99 | 20.13 | 0.81 | 0.20 | -0.21 | -175.47 | 283.76 | 203.73 | 363.80 |
| beijing | ridge | random | 10.00 | 30 | 0.00 | 0.00 | 0.00 | 0.96 | 0.27 | -0.30 | -66.58 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | random | 10.00 | 30 | 10.50 | 9.06 | 11.94 | 0.81 | 0.65 | -0.20 | 3.86 | 3417.34 | 2761.52 | 4073.16 |
| nanjing | rf | random | 10.00 | 30 | 9.12 | 7.54 | 10.70 | 0.81 | 0.64 | -0.16 | -63.09 | 2859.53 | 2239.29 | 3479.76 |
| nanjing | ridge | random | 10.00 | 30 | 0.71 | 0.29 | 1.13 | 0.97 | 0.57 | -0.03 | -6.85 | 373.16 | 156.88 | 589.45 |
| shanghai | gbm | random | 10.00 | 30 | 13.19 | 11.81 | 14.58 | 0.77 | 0.64 | -0.17 | 73.74 | 1853.35 | 1607.72 | 2098.97 |
| shanghai | rf | random | 10.00 | 30 | 12.80 | 11.33 | 14.26 | 0.79 | 0.59 | -0.19 | -43.68 | 1422.04 | 1231.40 | 1612.67 |
| shanghai | ridge | random | 10.00 | 30 | 2.48 | 1.75 | 3.22 | 0.96 | 0.50 | -0.31 | 14.48 | 182.97 | 126.83 | 239.10 |
| beijing | gbm | random | 20.00 | 30 | 25.56 | 20.13 | 30.98 | 0.72 | 0.19 | -0.42 | 275.86 | 495.82 | 383.40 | 608.23 |
| beijing | rf | random | 20.00 | 30 | 20.91 | 15.84 | 25.97 | 0.70 | 0.20 | -0.40 | -474.08 | 353.75 | 267.29 | 440.20 |
| beijing | ridge | random | 20.00 | 30 | 0.00 | 0.00 | 0.00 | 0.95 | 0.27 | -0.51 | -72.64 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | random | 20.00 | 30 | 16.83 | 14.63 | 19.04 | 0.73 | 0.65 | -0.40 | 48.23 | 5588.93 | 4518.53 | 6659.32 |
| nanjing | rf | random | 20.00 | 30 | 16.05 | 14.08 | 18.02 | 0.73 | 0.63 | -0.37 | -49.56 | 4585.59 | 3765.31 | 5405.87 |
| nanjing | ridge | random | 20.00 | 30 | 0.92 | 0.49 | 1.35 | 0.96 | 0.57 | -0.24 | -11.64 | 486.71 | 261.05 | 712.37 |
| shanghai | gbm | random | 20.00 | 30 | 17.04 | 15.29 | 18.78 | 0.71 | 0.64 | -0.37 | -62.36 | 2167.23 | 1923.34 | 2411.12 |
| shanghai | rf | random | 20.00 | 30 | 20.54 | 18.87 | 22.20 | 0.67 | 0.58 | -0.39 | -137.21 | 2193.69 | 1965.05 | 2422.33 |
| shanghai | ridge | random | 20.00 | 30 | 1.90 | 1.25 | 2.55 | 0.96 | 0.50 | -0.51 | -7.94 | 138.70 | 91.17 | 186.23 |
| beijing | gbm | threshold | 1.00 | 30 | 42.22 | 37.46 | 46.98 | 0.89 | 0.19 | -0.06 | 1162.83 | 821.90 | 723.10 | 920.70 |
| beijing | rf | threshold | 1.00 | 30 | 41.52 | 37.36 | 45.67 | 0.93 | 0.20 | -0.04 | 1198.37 | 729.58 | 644.72 | 814.45 |
| beijing | ridge | threshold | 1.00 | 30 | 0.00 | 0.00 | 0.00 | 1.00 | 0.26 | -0.12 | 0.06 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | threshold | 1.00 | 30 | 12.67 | 11.36 | 13.97 | 0.86 | 0.65 | -0.07 | 97.19 | 4265.19 | 3485.64 | 5044.73 |
| nanjing | rf | threshold | 1.00 | 30 | 9.74 | 8.71 | 10.76 | 0.90 | 0.64 | -0.04 | 54.31 | 3010.80 | 2375.08 | 3646.52 |
| nanjing | ridge | threshold | 1.00 | 30 | 0.14 | -0.05 | 0.34 | 1.00 | 0.56 | 0.11 | 0.80 | 75.70 | -27.39 | 178.78 |
| shanghai | gbm | threshold | 1.00 | 30 | 8.43 | 7.05 | 9.80 | 0.89 | 0.65 | -0.01 | 118.49 | 1268.13 | 960.12 | 1576.14 |
| shanghai | rf | threshold | 1.00 | 30 | 12.58 | 11.05 | 14.11 | 0.90 | 0.61 | -0.03 | 221.19 | 1359.46 | 1156.95 | 1561.96 |
| shanghai | ridge | threshold | 1.00 | 30 | 1.96 | 1.96 | 1.96 | 0.99 | 0.50 | -0.14 | 62.65 | 156.84 | 156.84 | 156.84 |
| beijing | gbm | threshold | 5.00 | 30 | 100.00 | 100.00 | 100.00 | 0.83 | 0.17 | -0.14 | 3725.80 | 2018.68 | 2018.68 | 2018.68 |
| beijing | rf | threshold | 5.00 | 30 | 100.00 | 100.00 | 100.00 | 0.85 | 0.18 | -0.13 | 3606.07 | 1756.18 | 1756.18 | 1756.18 |
| beijing | ridge | threshold | 5.00 | 30 | 0.00 | 0.00 | 0.00 | 0.99 | 0.24 | -0.17 | -20.75 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | threshold | 5.00 | 30 | 42.25 | 39.66 | 44.84 | 0.62 | 0.64 | -0.38 | 602.56 | 12218.33 | 11277.14 | 13159.52 |
| nanjing | rf | threshold | 5.00 | 30 | 39.47 | 37.12 | 41.83 | 0.66 | 0.63 | -0.35 | 398.09 | 9932.95 | 8934.63 | 10931.27 |
| nanjing | ridge | threshold | 5.00 | 30 | 3.90 | 3.55 | 4.25 | 0.95 | 0.56 | -0.10 | 34.62 | 1933.56 | 1784.37 | 2082.75 |
| shanghai | gbm | threshold | 5.00 | 30 | 40.46 | 38.19 | 42.74 | 0.68 | 0.63 | -0.17 | 1441.26 | 5764.70 | 5336.60 | 6192.81 |
| shanghai | rf | threshold | 5.00 | 30 | 51.51 | 49.73 | 53.28 | 0.67 | 0.60 | -0.21 | 1925.65 | 5478.63 | 5180.73 | 5776.53 |
| shanghai | ridge | threshold | 5.00 | 30 | 5.62 | 5.22 | 6.02 | 0.94 | 0.48 | -0.23 | 2.76 | 472.40 | 431.50 | 513.31 |
| beijing | gbm | threshold | 10.00 | 30 | 100.00 | 100.00 | 100.00 | 0.83 | 0.17 | -0.14 | 3725.80 | 2018.68 | 2018.68 | 2018.68 |
| beijing | rf | threshold | 10.00 | 30 | 100.00 | 100.00 | 100.00 | 0.85 | 0.18 | -0.13 | 3606.07 | 1756.18 | 1756.18 | 1756.18 |
| beijing | ridge | threshold | 10.00 | 30 | 0.00 | 0.00 | 0.00 | 0.99 | 0.24 | -0.17 | -20.75 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | threshold | 10.00 | 30 | 75.42 | 73.81 | 77.03 | 0.42 | 0.62 | -0.78 | 2527.49 | 21090.08 | 20399.45 | 21780.70 |
| nanjing | rf | threshold | 10.00 | 30 | 76.14 | 74.07 | 78.21 | 0.43 | 0.62 | -0.75 | 1904.60 | 17999.30 | 17058.82 | 18939.79 |
| nanjing | ridge | threshold | 10.00 | 30 | 6.45 | 6.32 | 6.59 | 0.92 | 0.54 | -0.37 | 67.51 | 2784.37 | 2694.53 | 2874.21 |
| shanghai | gbm | threshold | 10.00 | 30 | 93.06 | 93.06 | 93.06 | 0.41 | 0.61 | -0.36 | 6952.57 | 12956.10 | 12956.10 | 12956.10 |
| shanghai | rf | threshold | 10.00 | 30 | 100.00 | 100.00 | 100.00 | 0.44 | 0.58 | -0.41 | 7401.24 | 10968.52 | 10968.52 | 10968.52 |
| shanghai | ridge | threshold | 10.00 | 30 | 9.80 | 9.80 | 9.80 | 0.89 | 0.46 | -0.33 | 30.77 | 838.90 | 838.90 | 838.90 |
| beijing | gbm | threshold | 20.00 | 30 | 100.00 | 100.00 | 100.00 | 0.83 | 0.17 | -0.14 | 3725.80 | 2018.68 | 2018.68 | 2018.68 |
| beijing | rf | threshold | 20.00 | 30 | 100.00 | 100.00 | 100.00 | 0.85 | 0.18 | -0.13 | 3606.07 | 1756.18 | 1756.18 | 1756.18 |
| beijing | ridge | threshold | 20.00 | 30 | 0.00 | 0.00 | 0.00 | 0.99 | 0.24 | -0.17 | -20.75 | 0.00 | 0.00 | 0.00 |
| nanjing | gbm | threshold | 20.00 | 30 | 92.50 | 92.50 | 92.50 | 0.33 | 0.62 | -0.97 | 7694.83 | 26012.01 | 26012.01 | 26012.01 |
| nanjing | rf | threshold | 20.00 | 30 | 100.00 | 100.00 | 100.00 | 0.32 | 0.61 | -0.95 | 9350.26 | 24321.25 | 24321.25 | 24321.25 |
| nanjing | ridge | threshold | 20.00 | 30 | 8.51 | 8.51 | 8.51 | 0.90 | 0.54 | -0.50 | 83.40 | 3477.05 | 3477.05 | 3477.05 |
| shanghai | gbm | threshold | 20.00 | 30 | 93.06 | 93.06 | 93.06 | 0.41 | 0.61 | -0.36 | 6952.57 | 12956.10 | 12956.10 | 12956.10 |
| shanghai | rf | threshold | 20.00 | 30 | 100.00 | 100.00 | 100.00 | 0.44 | 0.58 | -0.41 | 7401.24 | 10968.52 | 10968.52 | 10968.52 |
| shanghai | ridge | threshold | 20.00 | 30 | 9.80 | 9.80 | 9.80 | 0.89 | 0.46 | -0.33 | 30.77 | 838.90 | 838.90 | 838.90 |

## B. Paired contrasts (directional minus comparator), 10% contamination subset

| city | model | rate_pct | comparison | metric | mean_directional | mean_other | contrast_mean | contrast_lo | contrast_hi | wilcoxon_p |
|---|---|---|---|---|---|---|---|---|---|---|
| beijing | gbm | 10 | directional_minus_random | dropout_pct | 70 | 15.3 | 54.7 | 49.4 | 60 | 1.65e-06 |
| beijing | gbm | 10 | directional_minus_random | budget_shift_per_10k | 2.43e+03 | 159 | 2.27e+03 | 2.09e+03 | 2.45e+03 | 1.86e-09 |
| beijing | gbm | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 1.4e+03 | 284 | 1.12e+03 | 1.02e+03 | 1.22e+03 | 1.86e-09 |
| beijing | gbm | 10 | directional_minus_threshold | dropout_pct | 70 | 100 | -30 | -33.7 | -26.3 | 1.48e-06 |
| beijing | gbm | 10 | directional_minus_threshold | budget_shift_per_10k | 2.43e+03 | 3.73e+03 | -1.3e+03 | -1.47e+03 | -1.12e+03 | 1.86e-09 |
| beijing | gbm | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 1.4e+03 | 2.02e+03 | -615 | -692 | -538 | 1.73e-06 |
| beijing | rf | 10 | directional_minus_random | dropout_pct | 74.5 | 16.1 | 58.5 | 52.2 | 64.7 | 1.64e-06 |
| beijing | rf | 10 | directional_minus_random | budget_shift_per_10k | 2.4e+03 | -175 | 2.58e+03 | 2.27e+03 | 2.89e+03 | 1.86e-09 |
| beijing | rf | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 1.31e+03 | 284 | 1.02e+03 | 903 | 1.14e+03 | 1.86e-09 |
| beijing | rf | 10 | directional_minus_threshold | dropout_pct | 74.5 | 100 | -25.5 | -29.6 | -21.3 | 1.48e-06 |
| beijing | rf | 10 | directional_minus_threshold | budget_shift_per_10k | 2.4e+03 | 3.61e+03 | -1.21e+03 | -1.39e+03 | -1.02e+03 | 1.86e-09 |
| beijing | rf | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 1.31e+03 | 1.76e+03 | -449 | -520 | -378 | 1.73e-06 |
| beijing | ridge | 10 | directional_minus_random | dropout_pct | 34.4 | 0 | 34.4 | 32.3 | 36.6 | 6.8e-08 |
| beijing | ridge | 10 | directional_minus_random | budget_shift_per_10k | 104 | -66.6 | 170 | 108 | 233 | 1.86e-09 |
| beijing | ridge | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 115 | 0 | 115 | 105 | 124 | 6.8e-08 |
| beijing | ridge | 10 | directional_minus_threshold | dropout_pct | 34.4 | 0 | 34.4 | 32.3 | 36.6 | 6.8e-08 |
| beijing | ridge | 10 | directional_minus_threshold | budget_shift_per_10k | 104 | -20.8 | 124 | 94.4 | 154 | 1.72e-06 |
| beijing | ridge | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 115 | 0 | 115 | 105 | 124 | 6.8e-08 |
| nanjing | gbm | 10 | directional_minus_random | dropout_pct | 40 | 10.5 | 29.5 | 26.9 | 32.1 | 1.63e-06 |
| nanjing | gbm | 10 | directional_minus_random | budget_shift_per_10k | 604 | 3.86 | 600 | 529 | 672 | 1.86e-09 |
| nanjing | gbm | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 1.19e+04 | 3.42e+03 | 8.46e+03 | 7.49e+03 | 9.43e+03 | 1.86e-09 |
| nanjing | gbm | 10 | directional_minus_threshold | dropout_pct | 40 | 75.4 | -35.4 | -38.3 | -32.6 | 1.67e-06 |
| nanjing | gbm | 10 | directional_minus_threshold | budget_shift_per_10k | 604 | 2.53e+03 | -1.92e+03 | -2.19e+03 | -1.66e+03 | 1.86e-09 |
| nanjing | gbm | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 1.19e+04 | 2.11e+04 | -9.22e+03 | -1.03e+04 | -8.15e+03 | 1.86e-09 |
| nanjing | rf | 10 | directional_minus_random | dropout_pct | 35.3 | 9.12 | 26.1 | 23.7 | 28.6 | 1.7e-06 |
| nanjing | rf | 10 | directional_minus_random | budget_shift_per_10k | 408 | -63.1 | 471 | 418 | 524 | 1.86e-09 |
| nanjing | rf | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 1.01e+04 | 2.86e+03 | 7.24e+03 | 6.25e+03 | 8.24e+03 | 1.86e-09 |
| nanjing | rf | 10 | directional_minus_threshold | dropout_pct | 35.3 | 76.1 | -40.9 | -44 | -37.7 | 1.71e-06 |
| nanjing | rf | 10 | directional_minus_threshold | budget_shift_per_10k | 408 | 1.9e+03 | -1.5e+03 | -1.71e+03 | -1.28e+03 | 1.86e-09 |
| nanjing | rf | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 1.01e+04 | 1.8e+04 | -7.9e+03 | -9.05e+03 | -6.74e+03 | 1.86e-09 |
| nanjing | ridge | 10 | directional_minus_random | dropout_pct | 10.3 | 0.709 | 9.57 | 9.05 | 10.1 | 8.88e-07 |
| nanjing | ridge | 10 | directional_minus_random | budget_shift_per_10k | 99.7 | -6.85 | 107 | 98.9 | 114 | 1.67e-06 |
| nanjing | ridge | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 3.93e+03 | 373 | 3.55e+03 | 3.32e+03 | 3.78e+03 | 8.88e-07 |
| nanjing | ridge | 10 | directional_minus_threshold | dropout_pct | 10.3 | 6.45 | 3.83 | 3.52 | 4.14 | 3.3e-07 |
| nanjing | ridge | 10 | directional_minus_threshold | budget_shift_per_10k | 99.7 | 67.5 | 32.2 | 28.9 | 35.5 | 1.55e-06 |
| nanjing | ridge | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 3.93e+03 | 2.78e+03 | 1.14e+03 | 1.03e+03 | 1.25e+03 | 1.45e-06 |
| shanghai | gbm | 10 | directional_minus_random | dropout_pct | 76.5 | 13.2 | 63.3 | 61.3 | 65.3 | 1.71e-06 |
| shanghai | gbm | 10 | directional_minus_random | budget_shift_per_10k | 4.4e+03 | 73.7 | 4.33e+03 | 4.11e+03 | 4.54e+03 | 1.86e-09 |
| shanghai | gbm | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 1.02e+04 | 1.85e+03 | 8.39e+03 | 8.05e+03 | 8.73e+03 | 1.86e-09 |
| shanghai | gbm | 10 | directional_minus_threshold | dropout_pct | 76.5 | 93.1 | -16.6 | -18.4 | -14.7 | 1.69e-06 |
| shanghai | gbm | 10 | directional_minus_threshold | budget_shift_per_10k | 4.4e+03 | 6.95e+03 | -2.55e+03 | -2.76e+03 | -2.35e+03 | 1.86e-09 |
| shanghai | gbm | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 1.02e+04 | 1.3e+04 | -2.71e+03 | -2.97e+03 | -2.46e+03 | 1.86e-09 |
| shanghai | rf | 10 | directional_minus_random | dropout_pct | 63.4 | 12.8 | 50.6 | 48.6 | 52.7 | 1.7e-06 |
| shanghai | rf | 10 | directional_minus_random | budget_shift_per_10k | 3.23e+03 | -43.7 | 3.27e+03 | 3.12e+03 | 3.43e+03 | 1.86e-09 |
| shanghai | rf | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 7.04e+03 | 1.42e+03 | 5.62e+03 | 5.36e+03 | 5.89e+03 | 1.86e-09 |
| shanghai | rf | 10 | directional_minus_threshold | dropout_pct | 63.4 | 100 | -36.6 | -38.3 | -34.8 | 1.67e-06 |
| shanghai | rf | 10 | directional_minus_threshold | budget_shift_per_10k | 3.23e+03 | 7.4e+03 | -4.17e+03 | -4.32e+03 | -4.03e+03 | 1.86e-09 |
| shanghai | rf | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 7.04e+03 | 1.1e+04 | -3.92e+03 | -4.15e+03 | -3.7e+03 | 1.86e-09 |
| shanghai | ridge | 10 | directional_minus_random | dropout_pct | 24 | 2.48 | 21.5 | 20.6 | 22.4 | 1.56e-06 |
| shanghai | ridge | 10 | directional_minus_random | budget_shift_per_10k | 506 | 14.5 | 492 | 452 | 532 | 1.73e-06 |
| shanghai | ridge | 10 | directional_minus_random | vuln_pop_dropped_per_100k | 1.86e+03 | 183 | 1.68e+03 | 1.61e+03 | 1.75e+03 | 1.71e-06 |
| shanghai | ridge | 10 | directional_minus_threshold | dropout_pct | 24 | 9.8 | 14.2 | 13.6 | 14.8 | 1.07e-06 |
| shanghai | ridge | 10 | directional_minus_threshold | budget_shift_per_10k | 506 | 30.8 | 476 | 452 | 499 | 1.69e-06 |
| shanghai | ridge | 10 | directional_minus_threshold | vuln_pop_dropped_per_100k | 1.86e+03 | 839 | 1.03e+03 | 988 | 1.06e+03 | 1.54e-06 |
### Table S6

## A. Audit strategies at equal coverage (directional arm): detection rate (TPR), PPV and audits per poisoned cell caught

| strategy | audit_frac | TPR | FPR_per_audit | PPV | audits_per_caught |
|---|---|---|---|---|---|
| combined | 0.010 | 0.017 | 0.000 | 1.000 | 5.812 |
| combined | 0.050 | 0.107 | 0.001 | 0.997 | 4.640 |
| combined | 0.100 | 0.204 | 0.001 | 0.996 | 4.907 |
| combined | 0.200 | 0.327 | 0.001 | 0.993 | 6.104 |
| combined | 0.300 | 0.423 | 0.001 | 0.991 | 7.087 |
| local_moran | 0.010 | 0.003 | 0.000 | 1.000 | 38.276 |
| local_moran | 0.050 | 0.041 | 0.001 | 0.991 | 12.171 |
| local_moran | 0.100 | 0.098 | 0.001 | 0.991 | 10.155 |
| local_moran | 0.200 | 0.190 | 0.001 | 0.993 | 10.472 |
| local_moran | 0.300 | 0.264 | 0.001 | 0.992 | 11.344 |
| random | 0.010 | 0.008 | 0.002 | 0.977 | 12.907 |
| random | 0.050 | 0.039 | 0.001 | 0.982 | 12.671 |
| random | 0.100 | 0.080 | 0.001 | 0.986 | 12.436 |
| random | 0.200 | 0.170 | 0.002 | 0.982 | 11.752 |
| random | 0.300 | 0.254 | 0.001 | 0.985 | 11.777 |
| residual | 0.010 | 0.020 | 0.001 | 0.996 | 4.890 |
| residual | 0.050 | 0.165 | 0.001 | 0.998 | 3.026 |
| residual | 0.100 | 0.329 | 0.001 | 0.998 | 3.042 |
| residual | 0.200 | 0.522 | 0.001 | 0.996 | 3.819 |
| residual | 0.300 | 0.628 | 0.001 | 0.994 | 4.769 |
| uncertainty | 0.010 | 0.005 | 0.001 | 0.982 | 20.556 |
| uncertainty | 0.050 | 0.038 | 0.002 | 0.979 | 13.214 |
| uncertainty | 0.100 | 0.120 | 0.001 | 0.988 | 8.300 |
| uncertainty | 0.200 | 0.292 | 0.001 | 0.992 | 6.837 |
| uncertainty | 0.300 | 0.440 | 0.001 | 0.992 | 6.803 |

## B. Random contamination arm (same strategies)

| strategy | audit_frac | TPR | PPV | audits_per_caught |
|---|---|---|---|---|
| combined | 0.010 | 0.033 | 1.000 | 2.984 |
| combined | 0.050 | 0.163 | 0.998 | 3.051 |
| combined | 0.100 | 0.270 | 0.998 | 3.699 |
| combined | 0.200 | 0.365 | 0.994 | 5.465 |
| combined | 0.300 | 0.450 | 0.992 | 6.657 |
| local_moran | 0.010 | 0.013 | 0.993 | 7.450 |
| local_moran | 0.050 | 0.066 | 0.996 | 7.520 |
| local_moran | 0.100 | 0.135 | 0.995 | 7.430 |
| local_moran | 0.200 | 0.226 | 0.994 | 8.813 |
| local_moran | 0.300 | 0.292 | 0.992 | 10.246 |
| random | 0.010 | 0.009 | 0.980 | 11.443 |
| random | 0.050 | 0.045 | 0.986 | 11.078 |
| random | 0.100 | 0.089 | 0.988 | 11.254 |
| random | 0.200 | 0.171 | 0.983 | 11.654 |
| random | 0.300 | 0.259 | 0.985 | 11.561 |
| residual | 0.010 | 0.042 | 1.000 | 2.377 |
| residual | 0.050 | 0.262 | 1.000 | 1.901 |
| residual | 0.100 | 0.506 | 0.999 | 1.976 |
| residual | 0.200 | 0.702 | 0.998 | 2.840 |
| residual | 0.300 | 0.762 | 0.996 | 3.931 |
| uncertainty | 0.010 | 0.008 | 0.989 | 12.759 |
| uncertainty | 0.050 | 0.041 | 0.987 | 12.306 |
| uncertainty | 0.100 | 0.084 | 0.986 | 11.840 |
| uncertainty | 0.200 | 0.174 | 0.988 | 11.461 |
| uncertainty | 0.300 | 0.251 | 0.987 | 11.916 |

## C. Residual screen: ROC AUC for identifying poisoned cells (3 cities, 5-fold CV RF residuals)

| arm | rate_pct | auc_mean | auc_lo | auc_hi | tpr5 | tpr10 |
|---|---|---|---|---|---|---|
| directional | 5 | 0.872 | 0.773 | 0.925 | 0.468 | 0.663 |
| directional | 10 | 0.807 | 0.744 | 0.850 | 0.291 | 0.498 |
| directional | 20 | 0.570 | 0.508 | 0.628 | 0.057 | 0.135 |
| random | 5 | 0.903 | 0.800 | 0.955 | 0.575 | 0.757 |
| random | 10 | 0.902 | 0.816 | 0.948 | 0.579 | 0.757 |
| random | 20 | 0.897 | 0.831 | 0.940 | 0.579 | 0.751 |
### Table S7

#### EXP-5 — International comparison of compliance-record falsification (verified public sources only)

Date: 2026-12-24. Purpose: test whether the compliance-record falsification pattern documented in China has analogues in other jurisdictions, using only verifiable primary or reputable secondary sources retrieved and stored in `01_raw/intl/`.

**Status key:** *convicted* = court judgment or plea; *alleged* = investigation or charge, no finding; *settled* = civil/criminal settlement without trial.

| # | Jurisdiction / year | Mechanism | Asset / record | Scale & amount (as reported) | Status | Source (stored snapshot) | Transferable lesson |
|---|---|---|---|---|---|---|---|
| I1 | United States, Volkswagen AG (2017) | Defeat-device software detects dynamometer testing and switches engines to a compliant mode; company obstructed the investigation | Vehicle emission-test compliance (certification and in-use testing) | ~590,000 diesel vehicles in the US; **US$2.8 billion criminal penalty** plus US$1.5 billion civil resolution; three criminal felony counts | Convicted / pleaded guilty (*settled*) | EPA archived news release, 11 Jan 2017: `01_raw/intl/epa_vw_snapshot.html` | Falsification of the *compliance signal* is not unique to lower-capacity systems: a global manufacturer built the test-detection into the product. Detection came from independent in-use testing (portable emissions measurement), not from the certification record. |
| I2 | Switzerland, Federal Criminal Court SK.2025.9 (2025) | A federal roads-office (ASTRA) employee lowered CO2 values in the TARGA type-approval database so that an importer's vehicles would avoid CO2 fees; took bribes | Vehicle CO2 emission data in a state registry | Convictions for document forgery, multiple bribery, professional tax fraud, obtaining false certification; sentence details in the judgment | Convicted | Federal Criminal Court judgment SK.2025.9: `01_raw/intl/ch_bstger_sk2025.html` | Insider access inside the *state* registry, not only the contractor: the same "insider at the data owner" structure as the Chinese cases; the motive was a fee/levy. |
| I3 | Bulgaria, European Public Prosecution Office investigation (2023) | A private verification company is alleged to have knowingly submitted falsified annual GHG emission reports that under-declared emissions of thermal power and heating plants from 2017 onward | EU ETS verified emission reports | "Millions of euros" of losses (EPPO); 40+ searches in 11 cities; no figure confirmed in court | Alleged (investigation) | OCCRP, 1 Mar 2023: `01_raw/intl/occrp_eppo_bulgaria_2023.html` | The *verifier* is the weak node: accreditation of the verifier did not verify the numbers; the case mirrors the Chinese third-party testing/verification market. |
| I4 | Italy, Taranto prosecutor's office, Acciaierie d'Italia (ex-Ilva) | Executives are alleged to have manipulated consumption and stock data and falsified CO2 emissions to obtain excess free allowances | EU ETS monitoring/reporting data | "Hundreds of millions" allegedly set aside in accounts; preliminary file for fraud against the State and the EU | Alleged (preliminary investigation) | IRPI Media (investigative reporting): `01_raw/intl/irpi_ilva.html` | Demand-side value: allowances, not reports, are the prize; falsification targets the free-allocation formula. |
| I4b | United States, Cummins Inc. (2024) | Engine-control software "defeat devices" in model-year 2013–2019 RAM 2500/3500 diesel pickups; undisclosed software features in nearly 1 million MY2013–2023 trucks | Vehicle emission-test compliance | 630,000+ trucks with defeat-device features; **US$1.675 billion civil penalty** (largest Clean Air Act civil penalty) plus >US$325 million for remedies (total >US$2 billion); nationwide recall | Proposed settlement for *alleged* violations (no admission reported in the EPA release) | EPA news release, 9 Jan 2024: `01_raw/intl/epa_cummins_2024.html` | A second, later US case shows the same test-detection pattern at larger scale and confirms that the compliance-signal structure, not a particular manufacturer, is the vulnerable node. |

## What is comparable and what is not

- **Comparable:** In all five cases the falsified object is a compliance record (an emission test, a CO2 registry value, a verified emission report, an ETS allowance calculation), the falsification is directional (toward "pass"/under-reporting), and the vulnerable node is either an insider or a third-party verifier.
- **Not comparable:** Legal form (criminal statute, administrative fine, settlement), data availability, and price transparency. Only China's cases document per-unit prices (because Chinese enforcement releases and judgments report quantities and amounts). The US and Swiss cases report penalties and scale, not unit prices (in China's terms, I1 and I2 would be "proceeds/penalty" cases, not per-report price cases).
- **Implication for generalisability:** The *mechanism* (directional compliance falsification by insiders and verifiers) is not China-specific; the *market prices* documented in this paper are specific to the Chinese enforcement and third-party-service setting and should be presented as such.
### Table S8

| field | round2_kappa | round2_agreement | round2_disagree | round1_kappa | round1_agreement |
|---|---|---|---|---|---|
| asset_type | 0.92 | 0.95 | 2 | 0.96 | 0.97 |
| transaction_role | 0.52 | 0.78 | 9 | 0.62 | 0.85 |
| chain_tier | 0.65 | 0.80 | 8 | 0.45 | 0.65 |
| evidence_of_environmental_link | 0.88 | 0.95 | 2 | 0.74 | 0.90 |
| actors.type | 0.65 | 0.78 | 9 | 0.60 | 0.75 |
| cross_validation_status | 0.81 | 0.90 | 4 | 0.76 | 0.88 |
| mech.structural | 0.43 | 0.81 | 15 | 0.53 | 0.85 |
| mech.learning | 0.44 | 0.86 | 11 | 0.39 | 0.84 |
| mech.demand | 0.15 | 0.69 | 24 | 0.44 | 0.80 |
| mech.institutional | 0.34 | 0.78 | 17 | 0.36 | 0.79 |
| price_or_quantity | nan | 0.38 | 25 | nan | 0.23 |
| actors.role | nan | 0.00 | 40 | nan | 0.00 |

- Agreement is Cohen's κ (linear-weighted for the four ordinal mechanism scores) between Coder A and Coder B (round 1) and Coder A and Coder B2 (round 2); exact agreement is shown for the two free-text fields (no κ).
- Pre-specified gate: κ ≥ 0.75 on ≥80% of fields. Round 2: 3/10 fields (30%) — **not met**. Mechanism scores are reported as exploratory.
- Human double-coding: protocol, frozen manual, coding sheet and κ script are in `human_coding/`; **not yet executed** (see `HUMAN_TASKS.md`). When human sheets exist, `python human_coding/kappa_human_llm.py coder1.csv coder2.csv` yields human–human and human–LLM κ.
### Table S9

## A. Spatial autocorrelation (kNN k=6 weights; 999 permutations)

| city | n | n_blocks_5km | fold_sizes_spatial | moran_I_LST | p_LST | moran_I_resid_rf_randomcv | p_resid_randomcv | moran_I_resid_rf_spatialcv | p_resid_spatialcv |
|---|---|---|---|---|---|---|---|---|---|
| nanjing | 727 | 73 | [173, 110, 169, 172, 103] | 0.533 | 0.001 | 0.203 | 0.001 | 0.278 | 0.001 |
| beijing | 1379 | 63 | [200, 367, 235, 379, 198] | 0.552 | 0.001 | 0.274 | 0.001 | 0.391 | 0.001 |
| shanghai | 1596 | 76 | [340, 384, 211, 363, 298] | 0.423 | 0.001 | 0.222 | 0.001 | 0.299 | 0.001 |

## B. Dropout by scheme, model and arm (cross-city pools)

| scheme | model | arm | n | dropout_mean | boot_lo | boot_hi | budget_mean | popdrop_mean | bias_mean | rho_clean |
|---|---|---|---|---|---|---|---|---|---|---|
| randomcv | gbm | directional | 90 | 61.85 | 57.39 | 66.61 | 2495.00 | 6937.00 | -0.82 | 0.51 |
| randomcv | gbm | random | 90 | 20.60 | 18.07 | 23.50 | 77.00 | 2067.00 | -0.18 | 0.51 |
| randomcv | gbm | threshold | 90 | 78.83 | 76.93 | 80.62 | 3479.00 | 11292.00 | -0.38 | 0.51 |
| randomcv | rf | directional | 90 | 68.12 | 63.04 | 73.26 | 2409.00 | 7498.00 | -0.84 | 0.52 |
| randomcv | rf | random | 90 | 15.63 | 13.65 | 17.70 | -91.00 | 1573.00 | -0.17 | 0.52 |
| randomcv | rf | threshold | 90 | 89.97 | 87.46 | 92.44 | 3769.00 | 11630.00 | -0.41 | 0.52 |
| randomcv | ridge | directional | 90 | 24.62 | 22.35 | 27.10 | 316.00 | 1861.00 | -0.55 | 0.45 |
| randomcv | ridge | random | 90 | 1.14 | 0.72 | 1.59 | 8.00 | 93.00 | -0.22 | 0.45 |
| randomcv | ridge | threshold | 90 | 6.45 | 5.39 | 7.46 | 130.00 | 1009.00 | -0.29 | 0.45 |
| spatialcv | gbm | directional | 90 | 56.49 | 51.99 | 61.09 | 2044.00 | 7465.00 | -0.79 | 0.53 |
| spatialcv | gbm | random | 90 | 17.31 | 14.98 | 20.00 | -23.00 | 2201.00 | -0.15 | 0.53 |
| spatialcv | gbm | threshold | 90 | 72.21 | 68.01 | 76.77 | 2295.00 | 10659.00 | -0.36 | 0.53 |
| spatialcv | gbm_nc | directional | 90 | 65.19 | 60.47 | 69.84 | 2608.00 | 8067.00 | -0.83 | 0.53 |
| spatialcv | gbm_nc | random | 90 | 25.47 | 22.91 | 28.22 | -109.00 | 2941.00 | -0.17 | 0.53 |
| spatialcv | gbm_nc | threshold | 90 | 82.70 | 79.80 | 85.74 | 3112.00 | 12161.00 | -0.38 | 0.53 |
| spatialcv | rf | directional | 90 | 52.43 | 47.92 | 57.15 | 2036.00 | 6920.00 | -0.80 | 0.53 |
| spatialcv | rf | random | 90 | 15.76 | 13.49 | 18.33 | 81.00 | 1895.00 | -0.17 | 0.53 |
| spatialcv | rf | threshold | 90 | 72.56 | 69.11 | 76.22 | 3383.00 | 11461.00 | -0.37 | 0.53 |
| spatialcv | rf_nc | directional | 90 | 67.42 | 62.72 | 72.19 | 2595.00 | 7102.00 | -0.87 | 0.52 |
| spatialcv | rf_nc | random | 90 | 19.20 | 16.50 | 22.10 | 200.00 | 1838.00 | -0.18 | 0.52 |
| spatialcv | rf_nc | threshold | 90 | 88.75 | 85.61 | 91.78 | 3878.00 | 11117.00 | -0.41 | 0.52 |
| spatialcv | ridge | directional | 90 | 27.38 | 23.84 | 31.13 | 338.00 | 1418.00 | -0.50 | 0.46 |
| spatialcv | ridge | random | 90 | 0.83 | 0.52 | 1.15 | -67.00 | 78.00 | -0.18 | 0.46 |
| spatialcv | ridge | threshold | 90 | 4.43 | 3.56 | 5.29 | 78.00 | 464.00 | -0.25 | 0.46 |
| spatialcv | ridge_nc | directional | 90 | 34.88 | 29.04 | 41.27 | 550.00 | 1805.00 | -0.49 | 0.48 |
| spatialcv | ridge_nc | random | 90 | 0.29 | 0.14 | 0.46 | -10.00 | 28.00 | -0.17 | 0.48 |
| spatialcv | ridge_nc | threshold | 90 | 5.27 | 4.40 | 6.06 | 61.00 | 901.00 | -0.24 | 0.48 |
| spatialcv | spatial | directional | 90 | 47.08 | 41.74 | 52.94 | 1093.00 | 4010.00 | -0.77 | 0.41 |
| spatialcv | spatial | random | 90 | 13.83 | 11.75 | 16.12 | -47.00 | 943.00 | -0.32 | 0.41 |
| spatialcv | spatial | threshold | 90 | 29.82 | 27.82 | 31.86 | 766.00 | 2994.00 | -0.45 | 0.41 |

## C. Paired directional-minus-random contrasts (dropout) with Benjamini-Hochberg q

| scheme | model | city | mean_dir | mean_rnd | contrast | boot_lo | boot_hi | wilcoxon_p | bh_q |
|---|---|---|---|---|---|---|---|---|---|
| randomcv | gbm | beijing | 72.4 | 31.8 | 40.6 | 32.7 | 47.9 | 2.75e-06 | 2.95e-06 |
| randomcv | gbm | nanjing | 32.5 | 11.4 | 21.1 | 18.2 | 24 | 1.67e-06 | 2.26e-06 |
| randomcv | gbm | shanghai | 80.6 | 18.6 | 62.1 | 60.2 | 63.8 | 1.72e-06 | 2.26e-06 |
| randomcv | rf | beijing | 87.8 | 21.1 | 66.7 | 58.3 | 74.4 | 1.55e-06 | 2.26e-06 |
| randomcv | rf | nanjing | 38 | 7.9 | 30.1 | 27.7 | 32.8 | 1.69e-06 | 2.26e-06 |
| randomcv | rf | shanghai | 78.5 | 17.9 | 60.7 | 58.1 | 63.1 | 1.73e-06 | 2.26e-06 |
| randomcv | ridge | beijing | 35.6 | 0 | 35.6 | 33.3 | 38.9 | 1.01e-07 | 1.01e-06 |
| randomcv | ridge | nanjing | 11.7 | 0.213 | 11.5 | 11.1 | 11.9 | 8.66e-07 | 2.26e-06 |
| randomcv | ridge | shanghai | 26.6 | 3.2 | 23.4 | 22.3 | 24.5 | 1.61e-06 | 2.26e-06 |
| spatialcv | gbm | beijing | 66.7 | 22 | 44.7 | 36 | 54 | 4.55e-06 | 4.71e-06 |
| spatialcv | gbm | nanjing | 27.7 | 11.5 | 16.1 | 13.6 | 18.5 | 1.89e-06 | 2.36e-06 |
| spatialcv | gbm | shanghai | 75.2 | 18.4 | 56.7 | 54.3 | 59.2 | 1.73e-06 | 2.26e-06 |
| spatialcv | gbm_nc | beijing | 71.2 | 39.2 | 32.1 | 26.7 | 38.3 | 2.12e-06 | 2.55e-06 |
| spatialcv | gbm_nc | nanjing | 36.5 | 19.1 | 17.4 | 15.6 | 19.3 | 1.72e-06 | 2.26e-06 |
| spatialcv | gbm_nc | shanghai | 87.8 | 18.2 | 69.7 | 67.6 | 71.6 | 1.72e-06 | 2.26e-06 |
| spatialcv | rf | beijing | 50 | 20.7 | 29.3 | 22 | 36 | 8.77e-06 | 8.77e-06 |
| spatialcv | rf | nanjing | 27.6 | 8.44 | 19.1 | 16.4 | 21.8 | 1.7e-06 | 2.26e-06 |
| spatialcv | rf | shanghai | 79.7 | 18.2 | 61.5 | 58.7 | 64.5 | 1.71e-06 | 2.26e-06 |
| spatialcv | rf_nc | beijing | 83.3 | 27.8 | 55.6 | 47.2 | 63.3 | 2.27e-06 | 2.62e-06 |
| spatialcv | rf_nc | nanjing | 36.3 | 8.67 | 27.7 | 25.2 | 29.9 | 1.65e-06 | 2.26e-06 |
| spatialcv | rf_nc | shanghai | 82.6 | 21.1 | 61.5 | 58 | 64.7 | 1.71e-06 | 2.26e-06 |
| spatialcv | ridge | beijing | 50 | 0 | 50 | 50 | 50 | 4.32e-08 | 6.48e-07 |
| spatialcv | ridge | nanjing | 8.82 | 0.069 | 8.75 | 8.33 | 9.17 | 6.63e-07 | 2.26e-06 |
| spatialcv | ridge | shanghai | 23.3 | 2.42 | 20.9 | 19.9 | 21.8 | 1.65e-06 | 2.26e-06 |
| spatialcv | ridge_nc | beijing | 75 | 0 | 75 | 75 | 75 | 4.32e-08 | 6.48e-07 |
| spatialcv | ridge_nc | nanjing | 12 | 0.87 | 11.1 | 10.5 | 11.7 | 1.42e-06 | 2.26e-06 |
| spatialcv | ridge_nc | shanghai | 17.7 | 0 | 17.7 | 17.1 | 18.3 | 9.84e-07 | 2.26e-06 |
| spatialcv | spatial | beijing | 76 | 20.7 | 55.3 | 48 | 62 | 1.37e-06 | 2.26e-06 |
| spatialcv | spatial | nanjing | 16.2 | 6.82 | 9.38 | 8.06 | 10.7 | 2.37e-06 | 2.63e-06 |
| spatialcv | spatial | shanghai | 49 | 14 | 35 | 32.3 | 37.7 | 1.73e-06 | 2.26e-06 |
### Table S10

| arm | top_frac | rule | budget_shift | budget_lo | budget_hi | dropout | popdrop |
|---|---|---|---|---|---|---|---|
| directional | 0.05 | population | 1904.97 | 93.90 | 4785.22 | 61.22 | 2919.10 |
| directional | 0.05 | uniform | 1378.39 | 0.00 | 2777.78 | 61.22 | 2919.10 |
| directional | 0.05 | vulnerability | 1575.69 | 17.13 | 3478.51 | 61.22 | 2919.10 |
| directional | 0.10 | population | 1650.44 | 72.51 | 5102.70 | 48.03 | 5301.81 |
| directional | 0.10 | uniform | 1282.84 | 72.46 | 3687.50 | 48.03 | 5301.81 |
| directional | 0.10 | vulnerability | 1426.79 | 89.95 | 4268.28 | 48.03 | 5301.81 |
| directional | 0.20 | population | 1669.28 | -39.55 | 3940.62 | 43.99 | 7754.98 |
| directional | 0.20 | uniform | 1152.39 | 275.86 | 3385.58 | 43.99 | 7754.98 |
| directional | 0.20 | vulnerability | 1293.88 | 224.35 | 3812.11 | 43.99 | 7754.98 |
| random | 0.05 | population | -55.94 | -1748.78 | 1132.47 | 12.91 | 801.13 |
| random | 0.05 | uniform | 12.40 | -682.29 | 909.72 | 12.91 | 801.13 |
| random | 0.05 | vulnerability | 15.35 | -802.33 | 1114.91 | 12.91 | 801.13 |
| random | 0.10 | population | 20.72 | -530.16 | 595.86 | 9.21 | 1228.42 |
| random | 0.10 | uniform | -21.45 | -467.87 | 329.69 | 9.21 | 1228.42 |
| random | 0.10 | vulnerability | 0.57 | -424.84 | 399.37 | 9.21 | 1228.42 |
| random | 0.20 | population | -4.68 | -505.07 | 283.56 | 5.94 | 1238.55 |
| random | 0.20 | uniform | -4.54 | -251.56 | 313.48 | 5.94 | 1238.55 |
| random | 0.20 | vulnerability | 0.40 | -265.07 | 310.11 | 5.94 | 1238.55 |
### Table S11

## A. Heat-map cells: mean dropout by arm, delta and rate (pooled over cities and models)

| arm | delta | rate_pct | n | mean | boot_lo | boot_hi |
|---|---|---|---|---|---|---|
| directional | 0.50 | 1.00 | 270 | 3.49 | 3.00 | 3.99 |
| directional | 0.50 | 5.00 | 270 | 9.26 | 8.33 | 10.21 |
| directional | 0.50 | 10.00 | 270 | 18.60 | 16.68 | 20.54 |
| directional | 0.50 | 20.00 | 270 | 30.91 | 27.93 | 33.92 |
| directional | 1.00 | 1.00 | 270 | 4.65 | 4.07 | 5.24 |
| directional | 1.00 | 5.00 | 270 | 17.91 | 16.11 | 19.80 |
| directional | 1.00 | 10.00 | 270 | 30.85 | 27.99 | 33.79 |
| directional | 1.00 | 20.00 | 270 | 52.26 | 48.59 | 55.94 |
| directional | 1.50 | 1.00 | 270 | 5.58 | 4.91 | 6.33 |
| directional | 1.50 | 5.00 | 270 | 23.39 | 21.13 | 25.67 |
| directional | 1.50 | 10.00 | 270 | 43.47 | 40.45 | 46.53 |
| directional | 1.50 | 20.00 | 270 | 71.06 | 67.59 | 74.53 |
| directional | 2.00 | 1.00 | 270 | 7.51 | 6.58 | 8.45 |
| directional | 2.00 | 5.00 | 270 | 29.45 | 26.80 | 32.14 |
| directional | 2.00 | 10.00 | 270 | 49.85 | 46.63 | 53.07 |
| directional | 2.00 | 20.00 | 270 | 77.87 | 74.49 | 81.10 |
| directional | 2.50 | 1.00 | 270 | 9.67 | 8.57 | 10.86 |
| directional | 2.50 | 5.00 | 270 | 34.51 | 32.00 | 37.07 |
| directional | 2.50 | 10.00 | 270 | 58.16 | 55.08 | 61.16 |
| directional | 2.50 | 20.00 | 270 | 82.56 | 79.55 | 85.46 |
| directional | 3.00 | 1.00 | 270 | 10.71 | 9.40 | 12.08 |
| directional | 3.00 | 5.00 | 270 | 36.99 | 34.66 | 39.41 |
| directional | 3.00 | 10.00 | 270 | 66.41 | 63.11 | 69.59 |
| directional | 3.00 | 20.00 | 270 | 86.52 | 83.85 | 89.08 |
| random | 0.50 | 1.00 | 270 | 1.45 | 1.18 | 1.71 |
| random | 0.50 | 5.00 | 270 | 2.76 | 2.34 | 3.17 |
| random | 0.50 | 10.00 | 270 | 3.01 | 2.54 | 3.48 |
| random | 0.50 | 20.00 | 270 | 4.69 | 4.05 | 5.41 |
| random | 1.00 | 1.00 | 270 | 1.94 | 1.58 | 2.33 |
| random | 1.00 | 5.00 | 270 | 3.79 | 3.23 | 4.38 |
| random | 1.00 | 10.00 | 270 | 5.63 | 4.86 | 6.46 |
| random | 1.00 | 20.00 | 270 | 8.03 | 6.99 | 9.07 |
| random | 1.50 | 1.00 | 270 | 2.64 | 2.21 | 3.07 |
| random | 1.50 | 5.00 | 270 | 5.02 | 4.35 | 5.76 |
| random | 1.50 | 10.00 | 270 | 7.69 | 6.80 | 8.68 |
| random | 1.50 | 20.00 | 270 | 10.79 | 9.53 | 12.07 |
| random | 2.00 | 1.00 | 270 | 2.96 | 2.45 | 3.47 |
| random | 2.00 | 5.00 | 270 | 5.95 | 5.13 | 6.85 |
| random | 2.00 | 10.00 | 270 | 9.04 | 7.90 | 10.15 |
| random | 2.00 | 20.00 | 270 | 13.46 | 12.02 | 14.97 |
| random | 2.50 | 1.00 | 270 | 3.00 | 2.53 | 3.52 |
| random | 2.50 | 5.00 | 270 | 7.35 | 6.41 | 8.28 |
| random | 2.50 | 10.00 | 270 | 10.45 | 9.20 | 11.74 |
| random | 2.50 | 20.00 | 270 | 15.52 | 13.88 | 17.28 |
| random | 3.00 | 1.00 | 270 | 3.92 | 3.29 | 4.60 |
| random | 3.00 | 5.00 | 270 | 8.69 | 7.51 | 9.92 |
| random | 3.00 | 10.00 | 270 | 11.22 | 9.96 | 12.56 |
| random | 3.00 | 20.00 | 270 | 17.37 | 15.49 | 19.31 |

## B. Paired contrasts (directional minus random) with BH q (first 60 rows)

| city | model | delta | rate_pct | mean_dir | mean_rnd | contrast | boot_lo | boot_hi | wilcoxon_p | bh_q |
|---|---|---|---|---|---|---|---|---|---|---|
| beijing | gbm | 0.5 | 1 | 3 | 0.333 | 2.67 | 0.667 | 5 | 0.0335 | 0.0369 |
| beijing | gbm | 0.5 | 5 | 17 | 0.667 | 16.3 | 12 | 21 | 1.61e-05 | 2.11e-05 |
| beijing | gbm | 0.5 | 10 | 46.7 | 1.67 | 45 | 39.3 | 50.3 | 1.53e-06 | 2.73e-06 |
| beijing | gbm | 0.5 | 20 | 70 | 6 | 64 | 60.3 | 67 | 9.04e-07 | 2.73e-06 |
| beijing | gbm | 1 | 1 | 5.67 | 1.67 | 4 | 0.667 | 7.67 | 0.0459 | 0.0501 |
| beijing | gbm | 1 | 5 | 43 | 4.33 | 38.7 | 31.7 | 45.7 | 3.55e-06 | 5.04e-06 |
| beijing | gbm | 1 | 10 | 67 | 9.33 | 57.7 | 51.7 | 62.7 | 2.05e-06 | 3.16e-06 |
| beijing | gbm | 1 | 20 | 85.7 | 15.3 | 70.3 | 65 | 75.7 | 1.52e-06 | 2.73e-06 |
| beijing | gbm | 1.5 | 1 | 7.33 | 3 | 4.33 | 0 | 8.67 | 0.05 | 0.0543 |
| beijing | gbm | 1.5 | 5 | 51 | 7.33 | 43.7 | 35.7 | 52 | 2.98e-06 | 4.28e-06 |
| beijing | gbm | 1.5 | 10 | 76.3 | 15 | 61.3 | 54.3 | 67.7 | 1.61e-06 | 2.73e-06 |
| beijing | gbm | 1.5 | 20 | 96.3 | 21.3 | 75 | 68.7 | 80.7 | 1.58e-06 | 2.73e-06 |
| beijing | gbm | 2 | 1 | 12.7 | 4.33 | 8.33 | 2.33 | 14 | 0.0105 | 0.0117 |
| beijing | gbm | 2 | 5 | 64.3 | 11 | 53.3 | 45.7 | 60.3 | 2.33e-06 | 3.55e-06 |
| beijing | gbm | 2 | 10 | 84 | 18 | 66 | 60 | 71.7 | 1.52e-06 | 2.73e-06 |
| beijing | gbm | 2 | 20 | 99.7 | 26.7 | 73 | 66.3 | 79.3 | 1.54e-06 | 2.73e-06 |
| beijing | gbm | 2.5 | 1 | 19 | 3.33 | 15.7 | 9 | 22.3 | 0.000431 | 0.000517 |
| beijing | gbm | 2.5 | 5 | 62.3 | 15.7 | 46.7 | 40.7 | 52.7 | 1.57e-06 | 2.73e-06 |
| beijing | gbm | 2.5 | 10 | 84 | 21 | 63 | 57.3 | 69 | 1.56e-06 | 2.73e-06 |
| beijing | gbm | 2.5 | 20 | 99.3 | 27.7 | 71.7 | 63.3 | 79.3 | 1.6e-06 | 2.73e-06 |
| beijing | gbm | 3 | 1 | 18.3 | 6.67 | 11.7 | 3.67 | 20.3 | 0.0162 | 0.0179 |
| beijing | gbm | 3 | 5 | 59.3 | 18.7 | 40.7 | 32.7 | 48 | 3.16e-06 | 4.51e-06 |
| beijing | gbm | 3 | 10 | 84.7 | 20 | 64.7 | 58.3 | 71 | 1.56e-06 | 2.73e-06 |
| beijing | gbm | 3 | 20 | 99 | 32.7 | 66.3 | 58 | 74.3 | 1.62e-06 | 2.73e-06 |
| beijing | rf | 0.5 | 1 | 8.48 | 1.51 | 6.97 | 4.24 | 9.4 | 0.000289 | 0.000349 |
| beijing | rf | 0.5 | 5 | 19.1 | 4.85 | 14.2 | 10.3 | 17.9 | 2.27e-05 | 2.93e-05 |
| beijing | rf | 0.5 | 10 | 37 | 4.85 | 32.1 | 27.6 | 37 | 1.6e-06 | 2.73e-06 |
| beijing | rf | 0.5 | 20 | 67.3 | 7.58 | 59.7 | 56.4 | 63 | 1.14e-06 | 2.73e-06 |
| beijing | rf | 1 | 1 | 8.79 | 2.12 | 6.67 | 4.24 | 8.79 | 0.000109 | 0.000138 |
| beijing | rf | 1 | 5 | 35.8 | 7.27 | 28.5 | 23.9 | 33.3 | 1.66e-06 | 2.73e-06 |
| beijing | rf | 1 | 10 | 63 | 9.7 | 53.3 | 47.9 | 58.5 | 1.52e-06 | 2.73e-06 |
| beijing | rf | 1 | 20 | 95.2 | 15.5 | 79.7 | 75.5 | 83.9 | 1.62e-06 | 2.73e-06 |
| beijing | rf | 1.5 | 1 | 8.18 | 2.73 | 5.46 | 1.82 | 9.09 | 0.00982 | 0.011 |
| beijing | rf | 1.5 | 5 | 45.5 | 7.58 | 37.9 | 31.8 | 43.9 | 1.67e-06 | 2.73e-06 |
| beijing | rf | 1.5 | 10 | 70.3 | 13.9 | 56.4 | 50.9 | 62.1 | 1.65e-06 | 2.73e-06 |
| beijing | rf | 1.5 | 20 | 99.7 | 20.9 | 78.8 | 74.2 | 83 | 1.41e-06 | 2.73e-06 |
| beijing | rf | 2 | 1 | 13.3 | 3.64 | 9.7 | 4.55 | 15.2 | 0.00296 | 0.00336 |
| beijing | rf | 2 | 5 | 54.5 | 8.79 | 45.8 | 39.4 | 51.8 | 2.47e-06 | 3.7e-06 |
| beijing | rf | 2 | 10 | 77.3 | 14.2 | 63 | 55.8 | 69.7 | 1.67e-06 | 2.73e-06 |
| beijing | rf | 2 | 20 | 100 | 23.3 | 76.7 | 72.1 | 81.2 | 1.52e-06 | 2.73e-06 |
| beijing | rf | 2.5 | 1 | 17 | 2.73 | 14.2 | 10 | 18.5 | 3.43e-05 | 4.39e-05 |
| beijing | rf | 2.5 | 5 | 55.2 | 12.1 | 43 | 37.6 | 48.5 | 1.69e-06 | 2.73e-06 |
| beijing | rf | 2.5 | 10 | 83.9 | 15.5 | 68.5 | 63.3 | 73.9 | 1.65e-06 | 2.73e-06 |
| beijing | rf | 2.5 | 20 | 100 | 27 | 73 | 68.8 | 77.3 | 1.51e-06 | 2.73e-06 |
| beijing | rf | 3 | 1 | 19.1 | 6.06 | 13 | 6.97 | 19.7 | 0.000864 | 0.00102 |
| beijing | rf | 3 | 5 | 52.1 | 16.1 | 36.1 | 30 | 41.8 | 2e-06 | 3.12e-06 |
| beijing | rf | 3 | 10 | 87.9 | 19.1 | 68.8 | 63.9 | 73.6 | 1.64e-06 | 2.73e-06 |
| beijing | rf | 3 | 20 | 100 | 30.3 | 69.7 | 63.6 | 75.8 | 1.57e-06 | 2.73e-06 |
| beijing | ridge | 0.5 | 1 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 0.5 | 5 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 0.5 | 10 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 0.5 | 20 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 1 | 1 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 1 | 5 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 1 | 10 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 1 | 20 | 33.3 | 0 | 33.3 | 33.3 | 33.3 | 4.32e-08 | 7.78e-07 |
| beijing | ridge | 1.5 | 1 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 1.5 | 5 | 0 | 0 | 0 | 0 | 0 | nan | 1 |
| beijing | ridge | 1.5 | 10 | 33.3 | 0 | 33.3 | 33.3 | 33.3 | 4.32e-08 | 7.78e-07 |
| beijing | ridge | 1.5 | 20 | 100 | 0 | 100 | 100 | 100 | 4.32e-08 | 7.78e-07 |

Full table: `ED_Table11_exp7_contrasts.csv`.
### Table S12

| arm | dropout | dropout_lo | dropout_hi | prec | rec | budget | popdrop |
|---|---|---|---|---|---|---|---|
| feature_pass | 38.65 | 13.16 | 75.00 | 1.00 | 0.49 | 441.07 | 4027.29 |
| label_directional | 47.68 | 10.64 | 90.91 | 1.00 | 0.49 | 1607.05 | 5300.05 |
| label_random | 9.94 | 0.00 | 36.36 | 0.21 | 0.10 | 37.64 | 1237.37 |
| target_rho0.00 | 2.97 | 0.00 | 16.67 | 0.00 | 0.00 | -110.55 | 352.57 |
| target_rho0.25 | 15.78 | 0.00 | 54.55 | 0.25 | 0.12 | 379.47 | 2047.73 |
| target_rho0.50 | 26.73 | 0.00 | 70.83 | 0.50 | 0.24 | 748.91 | 3230.51 |
| target_rho0.75 | 38.56 | 10.64 | 75.00 | 0.75 | 0.37 | 1142.40 | 4260.06 |
| target_rho1.00 | 48.76 | 10.64 | 90.91 | 1.00 | 0.49 | 1634.98 | 5404.92 |
### Table S13

| field | n_coders | A_B | A_B2 | A_D | B_B2 | B_D | B2_D | fleiss_kappa | mean_modal_agreement |
|---|---|---|---|---|---|---|---|---|---|
| asset_type | 4 | 0.961 | 0.923 | 0.921 | 0.883 | 0.960 | 0.922 | 0.928 | 0.969 |
| transaction_role | 4 | 0.623 | 0.516 | 0.428 | 0.490 | 0.454 | 0.650 | 0.523 | 0.869 |
| chain_tier | 4 | 0.449 | 0.652 | 0.543 | 0.498 | 0.405 | 0.688 | 0.529 | 0.844 |
| evidence_of_environmental_link | 4 | 0.740 | 0.880 | 0.772 | 0.795 | 0.684 | 0.881 | 0.793 | 0.956 |
| actors.type | 4 | 0.604 | 0.653 | 0.777 | 0.379 | 0.619 | 0.660 | 0.617 | 0.869 |
| cross_validation_status | 4 | 0.764 | 0.806 | 0.806 | 0.954 | 0.954 | 1.000 | 0.883 | 0.969 |
| mech.structural | 4 | 0.534 | 0.434 | 0.495 | 0.665 | 0.731 | 0.835 | 0.543 | 0.863 |
| mech.learning | 4 | 0.391 | 0.440 | 0.440 | 0.780 | 0.780 | 1.000 | 0.538 | 0.906 |
| mech.demand | 4 | 0.440 | 0.155 | 0.193 | 0.536 | 0.603 | 0.915 | 0.387 | 0.787 |
| mech.institutional | 4 | 0.362 | 0.338 | 0.158 | 0.644 | 0.409 | 0.442 | 0.305 | 0.781 |

Pairwise Cohen's kappa (linear-weighted for the four ordinal mechanism scores); Fleiss' kappa across four raters; mean modal agreement. Human double coding not yet executed (`human_coding/`). Cross-family replication not performed (no external API access).
### Table S14

## A. Dropout / budget by contamination mode, arm, delta and rate (pooled over cities and models; 30 draws)

| contamination | arm | delta | rate_pct | n | mean | boot_lo | boot_hi |
|---|---|---|---|---|---|---|---|
| clustered | directional | 0.50 | 1.00 | 270 | 3.21 | 2.77 | 3.66 |
| clustered | directional | 0.50 | 5.00 | 270 | 11.25 | 9.98 | 12.54 |
| clustered | directional | 0.50 | 10.00 | 270 | 19.97 | 17.96 | 22.10 |
| clustered | directional | 0.50 | 20.00 | 270 | 31.11 | 28.02 | 34.18 |
| clustered | directional | 1.00 | 1.00 | 270 | 5.61 | 4.85 | 6.44 |
| clustered | directional | 1.00 | 5.00 | 270 | 19.39 | 17.55 | 21.27 |
| clustered | directional | 1.00 | 10.00 | 270 | 32.33 | 29.45 | 35.25 |
| clustered | directional | 1.00 | 20.00 | 270 | 53.12 | 49.39 | 56.82 |
| clustered | directional | 1.50 | 1.00 | 270 | 6.22 | 5.36 | 7.14 |
| clustered | directional | 1.50 | 5.00 | 270 | 24.62 | 22.42 | 26.85 |
| clustered | directional | 1.50 | 10.00 | 270 | 44.91 | 41.94 | 47.70 |
| clustered | directional | 1.50 | 20.00 | 270 | 71.91 | 68.25 | 75.33 |
| clustered | directional | 2.00 | 1.00 | 270 | 7.48 | 6.53 | 8.43 |
| clustered | directional | 2.00 | 5.00 | 270 | 28.02 | 25.58 | 30.57 |
| clustered | directional | 2.00 | 10.00 | 270 | 51.77 | 48.67 | 54.94 |
| clustered | directional | 2.00 | 20.00 | 270 | 78.76 | 75.48 | 81.90 |
| clustered | directional | 2.50 | 1.00 | 270 | 10.18 | 8.94 | 11.45 |
| clustered | directional | 2.50 | 5.00 | 270 | 34.38 | 31.97 | 36.81 |
| clustered | directional | 2.50 | 10.00 | 270 | 59.24 | 56.19 | 62.15 |
| clustered | directional | 2.50 | 20.00 | 270 | 83.69 | 80.74 | 86.50 |
| clustered | directional | 3.00 | 1.00 | 270 | 9.44 | 8.35 | 10.62 |
| clustered | directional | 3.00 | 5.00 | 270 | 37.17 | 34.90 | 39.49 |
| clustered | directional | 3.00 | 10.00 | 270 | 63.22 | 60.11 | 66.33 |
| clustered | directional | 3.00 | 20.00 | 270 | 87.46 | 84.79 | 89.92 |
| clustered | random | 0.50 | 1.00 | 270 | 1.75 | 1.45 | 2.07 |
| clustered | random | 0.50 | 5.00 | 270 | 3.45 | 2.81 | 4.12 |
| clustered | random | 0.50 | 10.00 | 270 | 5.22 | 4.44 | 6.03 |
| clustered | random | 0.50 | 20.00 | 270 | 8.21 | 7.06 | 9.34 |
| clustered | random | 1.00 | 1.00 | 270 | 2.20 | 1.81 | 2.65 |
| clustered | random | 1.00 | 5.00 | 270 | 5.59 | 4.60 | 6.63 |
| clustered | random | 1.00 | 10.00 | 270 | 8.13 | 6.88 | 9.47 |
| clustered | random | 1.00 | 20.00 | 270 | 12.92 | 11.21 | 14.59 |
| clustered | random | 1.50 | 1.00 | 270 | 2.87 | 2.40 | 3.39 |
| clustered | random | 1.50 | 5.00 | 270 | 7.88 | 6.59 | 9.22 |
| clustered | random | 1.50 | 10.00 | 270 | 11.97 | 10.29 | 13.71 |
| clustered | random | 1.50 | 20.00 | 270 | 17.00 | 14.96 | 18.92 |
| clustered | random | 2.00 | 1.00 | 270 | 3.09 | 2.49 | 3.73 |
| clustered | random | 2.00 | 5.00 | 270 | 9.10 | 7.70 | 10.68 |
| clustered | random | 2.00 | 10.00 | 270 | 12.38 | 10.76 | 14.04 |
| clustered | random | 2.00 | 20.00 | 270 | 20.61 | 18.41 | 22.91 |
| clustered | random | 2.50 | 1.00 | 270 | 3.90 | 3.10 | 4.74 |
| clustered | random | 2.50 | 5.00 | 270 | 10.96 | 9.42 | 12.49 |
| clustered | random | 2.50 | 10.00 | 270 | 15.11 | 13.29 | 17.08 |
| clustered | random | 2.50 | 20.00 | 270 | 21.75 | 19.29 | 24.39 |
| clustered | random | 3.00 | 1.00 | 270 | 4.66 | 3.83 | 5.51 |
| clustered | random | 3.00 | 5.00 | 270 | 9.17 | 7.91 | 10.49 |
| clustered | random | 3.00 | 10.00 | 270 | 17.41 | 15.36 | 19.57 |
| clustered | random | 3.00 | 20.00 | 270 | 25.00 | 22.63 | 27.33 |
| independent | directional | 0.50 | 1.00 | 270 | 3.49 | 3.02 | 3.97 |
| independent | directional | 0.50 | 5.00 | 270 | 9.26 | 8.31 | 10.21 |
| independent | directional | 0.50 | 10.00 | 270 | 18.60 | 16.63 | 20.60 |
| independent | directional | 0.50 | 20.00 | 270 | 30.91 | 27.86 | 33.95 |
| independent | directional | 1.00 | 1.00 | 270 | 4.65 | 4.10 | 5.24 |
| independent | directional | 1.00 | 5.00 | 270 | 17.91 | 16.07 | 19.78 |
| independent | directional | 1.00 | 10.00 | 270 | 30.85 | 27.93 | 33.70 |
| independent | directional | 1.00 | 20.00 | 270 | 52.26 | 48.72 | 55.89 |
| independent | directional | 1.50 | 1.00 | 270 | 5.58 | 4.84 | 6.33 |
| independent | directional | 1.50 | 5.00 | 270 | 23.39 | 21.06 | 25.71 |
| independent | directional | 1.50 | 10.00 | 270 | 43.47 | 40.50 | 46.58 |
| independent | directional | 1.50 | 20.00 | 270 | 71.06 | 67.42 | 74.65 |
| independent | directional | 2.00 | 1.00 | 270 | 7.51 | 6.56 | 8.50 |
| independent | directional | 2.00 | 5.00 | 270 | 29.45 | 26.78 | 32.15 |
| independent | directional | 2.00 | 10.00 | 270 | 49.85 | 46.60 | 53.02 |
| independent | directional | 2.00 | 20.00 | 270 | 77.87 | 74.59 | 81.02 |
| independent | directional | 2.50 | 1.00 | 270 | 9.67 | 8.54 | 10.81 |
| independent | directional | 2.50 | 5.00 | 270 | 34.51 | 31.89 | 37.04 |
| independent | directional | 2.50 | 10.00 | 270 | 58.16 | 54.99 | 61.20 |
| independent | directional | 2.50 | 20.00 | 270 | 82.56 | 79.58 | 85.33 |
| independent | directional | 3.00 | 1.00 | 270 | 10.71 | 9.49 | 12.01 |
| independent | directional | 3.00 | 5.00 | 270 | 36.99 | 34.58 | 39.42 |
| independent | directional | 3.00 | 10.00 | 270 | 66.41 | 63.13 | 69.69 |
| independent | directional | 3.00 | 20.00 | 270 | 86.52 | 83.86 | 88.97 |
| independent | random | 0.50 | 1.00 | 270 | 1.45 | 1.18 | 1.73 |
| independent | random | 0.50 | 5.00 | 270 | 2.76 | 2.33 | 3.19 |
| independent | random | 0.50 | 10.00 | 270 | 3.01 | 2.58 | 3.47 |
| independent | random | 0.50 | 20.00 | 270 | 4.69 | 4.04 | 5.34 |
| independent | random | 1.00 | 1.00 | 270 | 1.94 | 1.59 | 2.33 |
| independent | random | 1.00 | 5.00 | 270 | 3.79 | 3.22 | 4.38 |
| independent | random | 1.00 | 10.00 | 270 | 5.63 | 4.87 | 6.45 |
| independent | random | 1.00 | 20.00 | 270 | 8.03 | 6.99 | 9.06 |
| independent | random | 1.50 | 1.00 | 270 | 2.64 | 2.20 | 3.08 |
| independent | random | 1.50 | 5.00 | 270 | 5.02 | 4.33 | 5.70 |
| independent | random | 1.50 | 10.00 | 270 | 7.69 | 6.75 | 8.66 |
| independent | random | 1.50 | 20.00 | 270 | 10.79 | 9.52 | 12.11 |
| independent | random | 2.00 | 1.00 | 270 | 2.96 | 2.48 | 3.49 |
| independent | random | 2.00 | 5.00 | 270 | 5.95 | 5.14 | 6.84 |
| independent | random | 2.00 | 10.00 | 270 | 9.04 | 7.96 | 10.19 |
| independent | random | 2.00 | 20.00 | 270 | 13.46 | 11.99 | 14.92 |
| independent | random | 2.50 | 1.00 | 270 | 3.00 | 2.54 | 3.53 |
| independent | random | 2.50 | 5.00 | 270 | 7.35 | 6.44 | 8.35 |
| independent | random | 2.50 | 10.00 | 270 | 10.45 | 9.25 | 11.75 |
| independent | random | 2.50 | 20.00 | 270 | 15.52 | 13.83 | 17.19 |
| independent | random | 3.00 | 1.00 | 270 | 3.92 | 3.26 | 4.62 |
| independent | random | 3.00 | 5.00 | 270 | 8.69 | 7.51 | 9.88 |
| independent | random | 3.00 | 10.00 | 270 | 11.22 | 9.95 | 12.49 |
| independent | random | 3.00 | 20.00 | 270 | 17.37 | 15.40 | 19.26 |

## B. Directional-minus-random contrasts at delta = 2 C, 10% contamination (bootstrap CI, BH q)

| contamination | city | model | mean_dir | mean_rnd | contrast | boot_lo | boot_hi | wilcoxon_p | bh_q |
|---|---|---|---|---|---|---|---|---|---|
| clustered | beijing | gbm | 84.7 | 21.3 | 63.3 | 55 | 71.7 | 1.65e-06 | 3.45e-06 |
| clustered | beijing | rf | 74.2 | 13 | 61.2 | 51.5 | 70.6 | 2.46e-06 | 4.37e-06 |
| clustered | beijing | ridge | 36.7 | 2.22 | 34.4 | 30 | 38.9 | 3.97e-07 | 3.45e-06 |
| clustered | nanjing | gbm | 48.7 | 13.7 | 34.9 | 29.6 | 40.2 | 1.9e-06 | 3.72e-06 |
| clustered | nanjing | rf | 45 | 12.7 | 32.3 | 26.8 | 37.8 | 1.9e-06 | 3.72e-06 |
| clustered | nanjing | ridge | 12.1 | 3.76 | 8.3 | 6.95 | 9.64 | 1.67e-06 | 3.45e-06 |
| clustered | shanghai | gbm | 77.4 | 23.3 | 54 | 47.2 | 60.7 | 1.73e-06 | 3.45e-06 |
| clustered | shanghai | rf | 59.6 | 14.3 | 45.3 | 39.6 | 50.1 | 1.73e-06 | 3.45e-06 |
| clustered | shanghai | ridge | 27.7 | 6.99 | 20.7 | 18.8 | 22.5 | 1.69e-06 | 3.45e-06 |
| independent | beijing | gbm | 84 | 18 | 66 | 60.3 | 71.3 | 1.52e-06 | 3.45e-06 |
| independent | beijing | rf | 77.3 | 14.2 | 63 | 55.8 | 70 | 1.67e-06 | 3.45e-06 |
| independent | beijing | ridge | 33.3 | 0 | 33.3 | 33.3 | 33.3 | 4.32e-08 | 1.44e-06 |
| independent | nanjing | gbm | 34.6 | 9.21 | 25.4 | 23.3 | 27.5 | 1.64e-06 | 3.45e-06 |
| independent | nanjing | rf | 35.8 | 11.6 | 24.2 | 21.3 | 27.1 | 1.7e-06 | 3.45e-06 |
| independent | nanjing | ridge | 10.2 | 0.567 | 9.64 | 9.01 | 10.1 | 6.98e-07 | 3.45e-06 |
| independent | shanghai | gbm | 85.6 | 12.6 | 73 | 71 | 75 | 1.72e-06 | 3.45e-06 |
| independent | shanghai | rf | 64.2 | 13.1 | 51.1 | 49.2 | 53.1 | 1.7e-06 | 3.45e-06 |
| independent | shanghai | ridge | 23.5 | 2.03 | 21.5 | 20.7 | 22.4 | 1.63e-06 | 3.45e-06 |

## C. Clustered-minus-independent contrasts (directional arm, delta = 2 C, 10%)

| city | model | mean_clustered | mean_independent | contrast | boot_lo | boot_hi | wilcoxon_p |
|---|---|---|---|---|---|---|---|
| beijing | gbm | 84.7 | 84 | 0.667 | -5.33 | 6.67 | 0.815 |
| beijing | rf | 74.2 | 77.3 | -3.03 | -11.8 | 6.06 | 0.483 |
| beijing | ridge | 36.7 | 33.3 | 3.33 | 0 | 6.67 | 0.0833 |
| nanjing | gbm | 48.7 | 34.6 | 14 | 10.1 | 17.8 | 1.86e-05 |
| nanjing | rf | 45 | 35.8 | 9.23 | 4.96 | 13.2 | 0.000807 |
| nanjing | ridge | 12.1 | 10.2 | 1.84 | 1.06 | 2.63 | 0.000335 |
| shanghai | gbm | 77.4 | 85.6 | -8.25 | -13.4 | -3.74 | 0.00696 |
| shanghai | rf | 59.6 | 64.2 | -4.68 | -8.55 | -0.536 | 0.0422 |
| shanghai | ridge | 27.7 | 23.5 | 4.18 | 3.01 | 5.36 | 2.04e-05 |

## D. Detection strategies at 10% contamination by contamination mode (EXP-14b)

| mode | strategy | TPR | PPV | audits_per_caught |
|---|---|---|---|---|
| clustered | combined | 0.215 | 0.996 | 4.645 |
| clustered | local_moran | 0.115 | 0.991 | 8.682 |
| clustered | random | 0.080 | 0.987 | 12.492 |
| clustered | residual | 0.236 | 0.998 | 4.238 |
| clustered | uncertainty | 0.113 | 0.987 | 8.876 |
| independent | combined | 0.200 | 0.997 | 4.998 |
| independent | local_moran | 0.100 | 0.992 | 10.045 |
| independent | random | 0.083 | 0.986 | 12.019 |
| independent | residual | 0.329 | 0.998 | 3.036 |
| independent | uncertainty | 0.116 | 0.988 | 8.588 |

## E. Residual-screen ROC AUC by contamination mode

| mode | auc_mean | auc_lo | auc_hi |
|---|---|---|---|
| clustered | 0.712 | 0.636 | 0.786 |
| independent | 0.805 | 0.735 | 0.849 |
### Table S15

## A. Coverage curves (selected: independent mode)

| strategy | audit_frac | cost_per_record | TPR | recovered_per_10k | audit_cost_per_10k | net_per_10k | recovered_per_10k_audit_budget | audit_cost_pct_of_budget |
|---|---|---|---|---|---|---|---|---|
| random | 0.01 | 50 | 0.01 | 11.60 | 5.00 | 6.60 | 23133.00 | 0.05 |
| random | 0.01 | 200 | 0.01 | 11.60 | 20.00 | -8.40 | 5783.00 | 0.20 |
| random | 0.01 | 500 | 0.01 | 11.60 | 50.00 | -38.40 | 2313.00 | 0.50 |
| random | 0.05 | 50 | 0.04 | 66.10 | 25.00 | 41.10 | 26428.00 | 0.25 |
| random | 0.05 | 200 | 0.04 | 66.10 | 100.00 | -33.90 | 6607.00 | 1.00 |
| random | 0.05 | 500 | 0.04 | 66.10 | 250.00 | -183.90 | 2643.00 | 2.50 |
| random | 0.10 | 50 | 0.08 | 132.00 | 50.00 | 82.00 | 26408.00 | 0.50 |
| random | 0.10 | 200 | 0.08 | 132.00 | 200.00 | -68.00 | 6602.00 | 2.00 |
| random | 0.10 | 500 | 0.08 | 132.00 | 500.00 | -368.00 | 2641.00 | 5.00 |
| random | 0.20 | 50 | 0.17 | 267.30 | 100.00 | 167.30 | 26727.00 | 1.00 |
| random | 0.20 | 200 | 0.17 | 267.30 | 400.00 | -132.70 | 6682.00 | 4.00 |
| random | 0.20 | 500 | 0.17 | 267.30 | 1000.00 | -732.70 | 2673.00 | 10.00 |
| random | 0.30 | 50 | 0.25 | 396.80 | 150.00 | 246.80 | 26453.00 | 1.50 |
| random | 0.30 | 200 | 0.25 | 396.80 | 600.00 | -203.20 | 6613.00 | 6.00 |
| random | 0.30 | 500 | 0.25 | 396.80 | 1500.00 | -1103.20 | 2645.00 | 15.00 |
| residual | 0.01 | 50 | 0.02 | 28.70 | 5.00 | 23.70 | 57385.00 | 0.05 |
| residual | 0.01 | 200 | 0.02 | 28.70 | 20.00 | 8.70 | 14346.00 | 0.20 |
| residual | 0.01 | 500 | 0.02 | 28.70 | 50.00 | -21.30 | 5739.00 | 0.50 |
| residual | 0.05 | 50 | 0.16 | 253.90 | 25.00 | 228.90 | 101580.00 | 0.25 |
| residual | 0.05 | 200 | 0.16 | 253.90 | 100.00 | 153.90 | 25395.00 | 1.00 |
| residual | 0.05 | 500 | 0.16 | 253.90 | 250.00 | 3.90 | 10158.00 | 2.50 |
| residual | 0.10 | 50 | 0.32 | 507.90 | 50.00 | 457.90 | 101585.00 | 0.50 |
| residual | 0.10 | 200 | 0.32 | 507.90 | 200.00 | 307.90 | 25396.00 | 2.00 |
| residual | 0.10 | 500 | 0.32 | 507.90 | 500.00 | 7.90 | 10158.00 | 5.00 |
| residual | 0.20 | 50 | 0.52 | 820.00 | 100.00 | 720.00 | 81995.00 | 1.00 |
| residual | 0.20 | 200 | 0.52 | 820.00 | 400.00 | 420.00 | 20499.00 | 4.00 |
| residual | 0.20 | 500 | 0.52 | 820.00 | 1000.00 | -180.00 | 8200.00 | 10.00 |
| residual | 0.30 | 50 | 0.62 | 979.70 | 150.00 | 829.70 | 65313.00 | 1.50 |
| residual | 0.30 | 200 | 0.62 | 979.70 | 600.00 | 379.70 | 16328.00 | 6.00 |
| residual | 0.30 | 500 | 0.62 | 979.70 | 1500.00 | -520.30 | 6531.00 | 15.00 |
| combined | 0.01 | 50 | 0.02 | 27.10 | 5.00 | 22.10 | 54279.00 | 0.05 |
| combined | 0.01 | 200 | 0.02 | 27.10 | 20.00 | 7.10 | 13570.00 | 0.20 |
| combined | 0.01 | 500 | 0.02 | 27.10 | 50.00 | -22.90 | 5428.00 | 0.50 |
| combined | 0.05 | 50 | 0.10 | 163.40 | 25.00 | 138.40 | 65342.00 | 0.25 |
| combined | 0.05 | 200 | 0.10 | 163.40 | 100.00 | 63.40 | 16335.00 | 1.00 |
| combined | 0.05 | 500 | 0.10 | 163.40 | 250.00 | -86.60 | 6534.00 | 2.50 |
| combined | 0.10 | 50 | 0.20 | 311.70 | 50.00 | 261.70 | 62336.00 | 0.50 |
| combined | 0.10 | 200 | 0.20 | 311.70 | 200.00 | 111.70 | 15584.00 | 2.00 |
| combined | 0.10 | 500 | 0.20 | 311.70 | 500.00 | -188.30 | 6234.00 | 5.00 |
| combined | 0.20 | 50 | 0.33 | 515.40 | 100.00 | 415.40 | 51535.00 | 1.00 |
| combined | 0.20 | 200 | 0.33 | 515.40 | 400.00 | 115.40 | 12884.00 | 4.00 |
| combined | 0.20 | 500 | 0.33 | 515.40 | 1000.00 | -484.60 | 5154.00 | 10.00 |
| combined | 0.30 | 50 | 0.42 | 662.80 | 150.00 | 512.80 | 44185.00 | 1.50 |
| combined | 0.30 | 200 | 0.42 | 662.80 | 600.00 | 62.80 | 11046.00 | 6.00 |
| combined | 0.30 | 500 | 0.42 | 662.80 | 1500.00 | -837.20 | 4419.00 | 15.00 |

## B. Optimal coverage (max net recovery) by mode, strategy and cost

| mode | strategy | cost_per_record | audit_frac | TPR | recovered_per_10k | audit_cost_per_10k | net_per_10k | recovered_per_10k_audit_budget |
|---|---|---|---|---|---|---|---|---|
| clustered | combined | 50 | 0.30 | 0.46 | 847.60 | 150.00 | 697.60 | 56509.00 |
| clustered | combined | 200 | 0.20 | 0.37 | 671.60 | 400.00 | 271.60 | 16791.00 |
| clustered | combined | 500 | 0.01 | 0.02 | 38.50 | 50.00 | -11.50 | 7702.00 |
| clustered | local_moran | 50 | 0.30 | 0.31 | 564.10 | 150.00 | 414.10 | 37604.00 |
| clustered | local_moran | 200 | 0.10 | 0.12 | 213.40 | 200.00 | 13.40 | 10668.00 |
| clustered | local_moran | 500 | 0.01 | 0.01 | 12.80 | 50.00 | -37.20 | 2557.00 |
| clustered | random | 50 | 0.30 | 0.25 | 464.00 | 150.00 | 314.00 | 30933.00 |
| clustered | random | 200 | 0.01 | 0.01 | 11.30 | 20.00 | -8.70 | 5667.00 |
| clustered | random | 500 | 0.01 | 0.01 | 11.30 | 50.00 | -38.70 | 2267.00 |
| clustered | residual | 50 | 0.30 | 0.50 | 908.20 | 150.00 | 758.20 | 60547.00 |
| clustered | residual | 200 | 0.20 | 0.39 | 715.10 | 400.00 | 315.10 | 17878.00 |
| clustered | residual | 500 | 0.01 | 0.02 | 31.80 | 50.00 | -18.20 | 6365.00 |
| clustered | uncertainty | 50 | 0.30 | 0.36 | 661.40 | 150.00 | 511.40 | 44097.00 |
| clustered | uncertainty | 200 | 0.30 | 0.36 | 661.40 | 600.00 | 61.40 | 11024.00 |
| clustered | uncertainty | 500 | 0.01 | 0.00 | 8.70 | 50.00 | -41.30 | 1737.00 |
| independent | combined | 50 | 0.30 | 0.42 | 662.80 | 150.00 | 512.80 | 44185.00 |
| independent | combined | 200 | 0.20 | 0.33 | 515.40 | 400.00 | 115.40 | 12884.00 |
| independent | combined | 500 | 0.01 | 0.02 | 27.10 | 50.00 | -22.90 | 5428.00 |
| independent | local_moran | 50 | 0.30 | 0.26 | 417.20 | 150.00 | 267.20 | 27816.00 |
| independent | local_moran | 200 | 0.01 | 0.00 | 3.80 | 20.00 | -16.20 | 1901.00 |
| independent | local_moran | 500 | 0.01 | 0.00 | 3.80 | 50.00 | -46.20 | 760.00 |
| independent | random | 50 | 0.30 | 0.25 | 396.80 | 150.00 | 246.80 | 26453.00 |
| independent | random | 200 | 0.01 | 0.01 | 11.60 | 20.00 | -8.40 | 5783.00 |
| independent | random | 500 | 0.01 | 0.01 | 11.60 | 50.00 | -38.40 | 2313.00 |
| independent | residual | 50 | 0.30 | 0.62 | 979.70 | 150.00 | 829.70 | 65313.00 |
| independent | residual | 200 | 0.20 | 0.52 | 820.00 | 400.00 | 420.00 | 20499.00 |
| independent | residual | 500 | 0.10 | 0.32 | 507.90 | 500.00 | 7.90 | 10158.00 |
| independent | uncertainty | 50 | 0.30 | 0.43 | 672.10 | 150.00 | 522.10 | 44804.00 |
| independent | uncertainty | 200 | 0.30 | 0.43 | 672.10 | 600.00 | 72.10 | 11201.00 |
| independent | uncertainty | 500 | 0.01 | 0.01 | 9.00 | 50.00 | -41.00 | 1796.00 |

## C. Three-tier cost sensitivity at 10% coverage (independent mode; assumed costs, not observed fees) - the feasibility boundary

Net recovery = recovered misallocation minus audit cost, per Y10,000 of programme budget. Positive only in the lower part of the assumed cost range; this is a set of scenarios under assumed costs, not an estimate of operating net benefit.

| strategy | cost_per_record | TPR | recovered_per_10k | audit_cost_per_10k | net_per_10k | recovered_per_10k_audit_budget |
|---|---|---|---|---|---|---|
| random | 50 | 0.08 | 132.00 | 50.00 | 82.00 | 26408.00 |
| random | 200 | 0.08 | 132.00 | 200.00 | -68.00 | 6602.00 |
| random | 500 | 0.08 | 132.00 | 500.00 | -368.00 | 2641.00 |
| residual | 50 | 0.32 | 507.90 | 50.00 | 457.90 | 101585.00 |
| residual | 200 | 0.32 | 507.90 | 200.00 | 307.90 | 25396.00 |
| residual | 500 | 0.32 | 507.90 | 500.00 | 7.90 | 10158.00 |
| combined | 50 | 0.20 | 311.70 | 50.00 | 261.70 | 62336.00 |
| combined | 200 | 0.20 | 311.70 | 200.00 | 111.70 | 15584.00 |
| combined | 500 | 0.20 | 311.70 | 500.00 | -188.30 | 6234.00 |
### Table S16

## A. Type-II variance decomposition of configuration means (eta-squared; additive model)

| outcome | factor | eta2 | SS |
|---|---|---|---|
| dropout | C(city) | 0.101 | 23688.490 |
| dropout | C(model) | 0.135 | 31571.030 |
| dropout | C(delta) | 0.129 | 30278.250 |
| dropout | C(rate_pct) | 0.457 | 107240.430 |
| dropout | Residual | 0.178 | 41719.400 |
| budget | C(city) | 0.123 | 93291364.490 |
| budget | C(model) | 0.155 | 117386063.640 |
| budget | C(delta) | 0.075 | 56755052.640 |
| budget | C(rate_pct) | 0.300 | 227936160.620 |
| budget | Residual | 0.348 | 264029469.740 |
| popdrop | C(city) | 0.227 | 1345120838.700 |
| popdrop | C(model) | 0.113 | 670521372.430 |
| popdrop | C(delta) | 0.078 | 460337933.210 |
| popdrop | C(rate_pct) | 0.242 | 1434993662.390 |
| popdrop | Residual | 0.339 | 2006967903.100 |

Model R2: dropout 0.822; budget 0.652; popdrop 0.661. Within-configuration draw variance share of total draw variance: 0.032.

## B. DerSimonian-Laird random-effects pooling of paired contrasts by delta and rate (k = 9 city x model units)

| delta | rate_pct | k | pooled | se | ci_lo | ci_hi | tau2 | I2 | pi_lo | pi_hi | p_Q |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 1.00 | 9.00 | 0.01 | 0.01 | -0.01 | 0.03 | 0.00 | 95.53 | -0.03 | 0.04 | 0.00 |
| 0.50 | 5.00 | 9.00 | 5.54 | 0.86 | 3.85 | 7.23 | 5.84 | 99.09 | -0.37 | 11.46 | 0.00 |
| 0.50 | 10.00 | 9.00 | 13.14 | 1.07 | 11.04 | 15.24 | 9.05 | 100.00 | 5.77 | 20.50 | 0.00 |
| 0.50 | 20.00 | 9.00 | 25.29 | 1.53 | 22.29 | 28.29 | 20.39 | 100.00 | 14.30 | 36.28 | 0.00 |
| 1.00 | 1.00 | 9.00 | 0.01 | 0.01 | -0.01 | 0.02 | 0.00 | 95.68 | -0.03 | 0.04 | 0.00 |
| 1.00 | 5.00 | 9.00 | 12.49 | 1.50 | 9.54 | 15.44 | 18.51 | 99.77 | 1.98 | 23.00 | 0.00 |
| 1.00 | 10.00 | 9.00 | 24.26 | 2.48 | 19.41 | 29.12 | 53.16 | 99.88 | 6.51 | 42.02 | 0.00 |
| 1.00 | 20.00 | 9.00 | 44.06 | 5.20 | 33.87 | 54.25 | 241.43 | 99.97 | 6.28 | 81.85 | 0.00 |
| 1.50 | 1.00 | 9.00 | 2.28 | 0.42 | 1.45 | 3.11 | 1.07 | 95.68 | -0.30 | 4.86 | 0.00 |
| 1.50 | 5.00 | 9.00 | 16.40 | 1.73 | 13.00 | 19.80 | 24.35 | 99.79 | 4.33 | 28.46 | 0.00 |
| 1.50 | 10.00 | 9.00 | 35.59 | 5.59 | 24.63 | 46.55 | 278.70 | 99.96 | -5.01 | 76.19 | 0.00 |
| 1.50 | 20.00 | 9.00 | 60.26 | 17.92 | 25.14 | 95.38 | 2887.37 | 100.00 | -70.36 | 190.87 | 0.00 |
| 2.00 | 1.00 | 9.00 | 3.58 | 0.65 | 2.31 | 4.86 | 2.91 | 97.62 | -0.63 | 7.80 | 0.00 |
| 2.00 | 5.00 | 9.00 | 22.46 | 2.65 | 17.26 | 27.66 | 60.27 | 99.76 | 3.54 | 41.38 | 0.00 |
| 2.00 | 10.00 | 9.00 | 40.57 | 5.08 | 30.60 | 50.53 | 229.61 | 99.91 | 3.71 | 77.43 | 0.00 |
| 2.00 | 20.00 | 9.00 | 64.41 | 17.44 | 30.22 | 98.59 | 2735.38 | 99.99 | -62.73 | 191.54 | 0.00 |
| 2.50 | 1.00 | 9.00 | 5.43 | 0.92 | 3.63 | 7.23 | 6.28 | 98.39 | -0.73 | 11.58 | 0.00 |
| 2.50 | 5.00 | 9.00 | 26.85 | 3.53 | 19.93 | 33.76 | 108.37 | 99.46 | 1.50 | 52.19 | 0.00 |
| 2.50 | 10.00 | 9.00 | 47.68 | 10.44 | 27.22 | 68.13 | 977.52 | 99.96 | -28.33 | 123.68 | 0.00 |
| 2.50 | 20.00 | 9.00 | 67.03 | 13.28 | 41.00 | 93.06 | 1583.96 | 99.98 | -29.72 | 163.78 | 0.00 |
| 3.00 | 1.00 | 9.00 | 5.81 | 1.05 | 3.75 | 7.88 | 8.13 | 98.42 | -1.19 | 12.82 | 0.00 |
| 3.00 | 5.00 | 9.00 | 28.19 | 5.61 | 17.18 | 39.19 | 280.15 | 99.96 | -12.52 | 68.90 | 0.00 |
| 3.00 | 10.00 | 9.00 | 55.18 | 17.18 | 21.51 | 88.85 | 2651.98 | 99.98 | -70.00 | 180.37 | 0.00 |
| 3.00 | 20.00 | 9.00 | 69.15 | 12.09 | 45.45 | 92.85 | 1311.71 | 99.98 | -18.90 | 157.20 | 0.00 |

## C. Zero-event (tie) configurations: 15 of 216, all ridge, Beijing (13) and Nanjing (2)

| city | model | delta | rate_pct | mean | std |
|---|---|---|---|---|---|
| beijing | ridge | 0.50 | 1.00 | 0.00 | 0.00 |
| beijing | ridge | 0.50 | 5.00 | 0.00 | 0.00 |
| beijing | ridge | 0.50 | 10.00 | 0.00 | 0.00 |
| beijing | ridge | 0.50 | 20.00 | 0.00 | 0.00 |
| beijing | ridge | 1.00 | 1.00 | 0.00 | 0.00 |
| beijing | ridge | 1.00 | 5.00 | 0.00 | 0.00 |
| beijing | ridge | 1.00 | 10.00 | 0.00 | 0.00 |
| beijing | ridge | 1.50 | 1.00 | 0.00 | 0.00 |
| beijing | ridge | 1.50 | 5.00 | 0.00 | 0.00 |
| beijing | ridge | 2.00 | 1.00 | 0.00 | 0.00 |
| beijing | ridge | 2.00 | 5.00 | 0.00 | 0.00 |
| beijing | ridge | 2.50 | 1.00 | 0.00 | 0.00 |
| beijing | ridge | 3.00 | 1.00 | 0.00 | 0.00 |
| nanjing | ridge | 0.50 | 1.00 | 0.00 | 0.00 |
| nanjing | ridge | 1.00 | 1.00 | 0.00 | 0.00 |
### Table S17

| city | model | arm | rate_pct | dropout_mean | dropout_sd | budget_mean | popdrop_mean |
|---|---|---|---|---|---|---|---|
| beijing | gbm | directional | 1.00 | 21.10 | 13.40 | 238.09 | 342.27 |
| beijing | gbm | directional | 5.00 | 66.90 | 16.51 | 1759.80 | 1112.95 |
| beijing | gbm | directional | 10.00 | 78.19 | 12.04 | 2422.32 | 1288.70 |
| beijing | gbm | directional | 20.00 | 96.32 | 5.50 | 3285.62 | 1595.97 |
| beijing | gbm | random | 1.00 | 12.34 | 10.69 | -47.05 | 186.14 |
| beijing | gbm | random | 5.00 | 20.11 | 16.98 | -220.05 | 298.24 |
| beijing | gbm | random | 10.00 | 26.40 | 14.43 | -230.47 | 398.19 |
| beijing | gbm | random | 20.00 | 32.54 | 17.31 | -269.97 | 507.69 |
| beijing | gbm | threshold | 1.00 | 41.80 | 19.18 | 853.17 | 670.22 |
| beijing | gbm | threshold | 5.00 | 85.75 | 6.90 | 2720.48 | 1416.86 |
| beijing | gbm | threshold | 10.00 | 85.75 | 6.90 | 2720.48 | 1416.86 |
| beijing | gbm | threshold | 20.00 | 85.75 | 6.90 | 2720.48 | 1416.86 |
| beijing | rf | directional | 1.00 | 21.56 | 15.02 | 336.87 | 252.35 |
| beijing | rf | directional | 5.00 | 70.61 | 16.05 | 1614.47 | 788.96 |
| beijing | rf | directional | 10.00 | 93.73 | 8.80 | 2343.89 | 1031.18 |
| beijing | rf | directional | 20.00 | 100.00 | 0.00 | 2570.52 | 1105.97 |
| beijing | rf | random | 1.00 | 9.11 | 11.88 | 8.45 | 104.61 |
| beijing | rf | random | 5.00 | 16.27 | 15.37 | -178.63 | 194.21 |
| beijing | rf | random | 10.00 | 24.70 | 17.73 | -141.27 | 273.23 |
| beijing | rf | random | 20.00 | 41.07 | 22.85 | -308.00 | 446.18 |
| beijing | rf | threshold | 1.00 | 47.30 | 16.18 | 975.09 | 561.40 |
| beijing | rf | threshold | 5.00 | 98.92 | 4.24 | 2549.82 | 1098.91 |
| beijing | rf | threshold | 10.00 | 98.92 | 4.24 | 2549.82 | 1098.91 |
| beijing | rf | threshold | 20.00 | 98.92 | 4.24 | 2549.82 | 1098.91 |
| beijing | ridge | directional | 1.00 | 5.00 | 10.17 | 49.46 | 28.27 |
| beijing | ridge | directional | 5.00 | 25.56 | 16.22 | 187.95 | 113.11 |
| beijing | ridge | directional | 10.00 | 60.56 | 15.15 | 550.77 | 263.40 |
| beijing | ridge | directional | 20.00 | 100.00 | 0.00 | 1256.67 | 464.56 |
| beijing | ridge | random | 1.00 | 0.00 | 0.00 | -9.58 | 0.00 |
| beijing | ridge | random | 5.00 | 0.00 | 0.00 | -36.35 | 0.00 |
| beijing | ridge | random | 10.00 | 2.50 | 7.63 | 6.71 | 15.34 |
| beijing | ridge | random | 20.00 | 2.50 | 7.63 | -55.95 | 12.93 |
| beijing | ridge | threshold | 1.00 | 2.50 | 7.63 | 15.00 | 12.93 |
| beijing | ridge | threshold | 5.00 | 7.50 | 11.65 | 72.78 | 41.21 |
| beijing | ridge | threshold | 10.00 | 7.50 | 11.65 | 72.78 | 41.21 |
| beijing | ridge | threshold | 20.00 | 7.50 | 11.65 | 72.78 | 41.21 |
| nanjing | gbm | directional | 1.00 | 9.49 | 3.53 | 32.58 | 3047.54 |
| nanjing | gbm | directional | 5.00 | 21.80 | 4.33 | 180.30 | 6398.97 |
| nanjing | gbm | directional | 10.00 | 35.90 | 6.15 | 476.57 | 11801.43 |
| nanjing | gbm | directional | 20.00 | 67.37 | 5.86 | 2138.35 | 22100.92 |
| nanjing | gbm | random | 1.00 | 7.15 | 4.33 | 6.41 | 1809.81 |
| nanjing | gbm | random | 5.00 | 10.08 | 3.90 | 21.23 | 3108.09 |
| nanjing | gbm | random | 10.00 | 11.25 | 5.26 | -3.03 | 3237.35 |
| nanjing | gbm | random | 20.00 | 16.35 | 5.63 | 28.11 | 4868.16 |
| nanjing | gbm | threshold | 1.00 | 11.66 | 4.49 | 41.66 | 3354.50 |
| nanjing | gbm | threshold | 5.00 | 35.17 | 6.99 | 398.03 | 11415.25 |
| nanjing | gbm | threshold | 10.00 | 68.49 | 5.26 | 2190.22 | 23137.12 |
| nanjing | gbm | threshold | 20.00 | 86.06 | 3.19 | 5927.51 | 28577.96 |
| nanjing | rf | directional | 1.00 | 7.49 | 3.84 | 34.19 | 2305.50 |
| nanjing | rf | directional | 5.00 | 21.47 | 4.24 | 166.97 | 6325.34 |
| nanjing | rf | directional | 10.00 | 38.19 | 5.73 | 504.47 | 11888.57 |
| nanjing | rf | directional | 20.00 | 73.37 | 5.48 | 2408.86 | 22239.04 |
| nanjing | rf | random | 1.00 | 3.94 | 3.21 | 17.06 | 1185.30 |
| nanjing | rf | random | 5.00 | 7.97 | 4.41 | 25.56 | 2082.02 |
| nanjing | rf | random | 10.00 | 10.06 | 4.78 | 26.72 | 3108.17 |
| nanjing | rf | random | 20.00 | 14.64 | 5.21 | 43.65 | 4280.53 |
| nanjing | rf | threshold | 1.00 | 11.54 | 3.55 | 67.90 | 3493.52 |
| nanjing | rf | threshold | 5.00 | 37.57 | 7.63 | 418.71 | 10509.00 |
| nanjing | rf | threshold | 10.00 | 74.12 | 6.60 | 2190.85 | 21995.43 |
| nanjing | rf | threshold | 20.00 | 98.05 | 2.05 | 8900.76 | 29023.12 |
| nanjing | ridge | directional | 1.00 | 1.61 | 1.52 | 12.10 | 533.85 |
| nanjing | ridge | directional | 5.00 | 6.44 | 2.18 | 53.64 | 2130.24 |
| nanjing | ridge | directional | 10.00 | 11.15 | 2.51 | 103.48 | 3687.07 |
| nanjing | ridge | directional | 20.00 | 19.45 | 2.64 | 212.73 | 6764.68 |
| nanjing | ridge | random | 1.00 | 0.35 | 0.79 | -2.40 | 66.76 |
| nanjing | ridge | random | 5.00 | 1.55 | 1.82 | 4.21 | 436.68 |
| nanjing | ridge | random | 10.00 | 0.98 | 1.20 | -8.24 | 159.91 |
| nanjing | ridge | random | 20.00 | 1.61 | 1.71 | -7.83 | 440.79 |
| nanjing | ridge | threshold | 1.00 | 1.26 | 1.51 | 9.43 | 340.31 |
| nanjing | ridge | threshold | 5.00 | 4.06 | 1.70 | 36.62 | 1407.24 |
| nanjing | ridge | threshold | 10.00 | 7.35 | 2.41 | 63.60 | 2326.54 |
| nanjing | ridge | threshold | 20.00 | 8.97 | 2.51 | 80.89 | 2833.36 |
| shanghai | gbm | directional | 1.00 | 14.51 | 3.36 | 260.43 | 2255.59 |
| shanghai | gbm | directional | 5.00 | 47.63 | 5.62 | 2122.70 | 7795.58 |
| shanghai | gbm | directional | 10.00 | 80.83 | 4.68 | 5010.75 | 12122.68 |
| shanghai | gbm | directional | 20.00 | 98.82 | 1.15 | 7945.35 | 14716.95 |
| shanghai | gbm | random | 1.00 | 6.41 | 2.53 | 13.43 | 943.48 |
| shanghai | gbm | random | 5.00 | 13.13 | 3.80 | 69.24 | 1936.31 |
| shanghai | gbm | random | 10.00 | 16.14 | 4.53 | 112.54 | 2631.22 |
| shanghai | gbm | random | 20.00 | 20.45 | 4.76 | 53.46 | 3083.59 |
| shanghai | gbm | threshold | 1.00 | 9.85 | 3.20 | 153.23 | 1617.87 |
| shanghai | gbm | threshold | 5.00 | 34.59 | 6.43 | 1107.38 | 5388.57 |
| shanghai | gbm | threshold | 10.00 | 86.92 | 3.28 | 5661.65 | 13221.26 |
| shanghai | gbm | threshold | 20.00 | 86.92 | 3.28 | 5661.65 | 13221.26 |
| shanghai | rf | directional | 1.00 | 16.23 | 4.01 | 287.75 | 2125.24 |
| shanghai | rf | directional | 5.00 | 46.11 | 6.04 | 1969.91 | 6400.44 |
| shanghai | rf | directional | 10.00 | 77.81 | 5.40 | 4562.00 | 9941.53 |
| shanghai | rf | directional | 20.00 | 99.12 | 1.14 | 7575.41 | 12407.55 |
| shanghai | rf | random | 1.00 | 6.27 | 3.46 | -0.42 | 843.63 |
| shanghai | rf | random | 5.00 | 13.48 | 4.66 | 12.44 | 1733.23 |
| shanghai | rf | random | 10.00 | 17.33 | 4.56 | -7.53 | 2354.23 |
| shanghai | rf | random | 20.00 | 22.80 | 5.25 | -173.74 | 2830.65 |
| shanghai | rf | threshold | 1.00 | 13.87 | 3.58 | 231.67 | 1801.76 |
| shanghai | rf | threshold | 5.00 | 48.06 | 5.94 | 1745.90 | 6080.56 |
| shanghai | rf | threshold | 10.00 | 98.22 | 1.28 | 7428.12 | 12358.65 |
| shanghai | rf | threshold | 20.00 | 98.22 | 1.28 | 7428.12 | 12358.65 |
| shanghai | ridge | directional | 1.00 | 2.84 | 2.12 | 32.24 | 225.52 |
| shanghai | ridge | directional | 5.00 | 11.57 | 2.11 | 178.05 | 934.12 |
| shanghai | ridge | directional | 10.00 | 23.60 | 3.21 | 490.07 | 1786.68 |
| shanghai | ridge | directional | 20.00 | 45.45 | 2.41 | 1533.98 | 3826.62 |
| shanghai | ridge | random | 1.00 | 0.65 | 1.18 | 3.57 | 50.93 |
| shanghai | ridge | random | 5.00 | 1.49 | 1.50 | -19.36 | 108.22 |
| shanghai | ridge | random | 10.00 | 2.44 | 2.42 | 15.14 | 183.47 |
| shanghai | ridge | random | 20.00 | 1.87 | 1.98 | -62.51 | 118.93 |
| shanghai | ridge | threshold | 1.00 | 1.10 | 1.32 | 8.87 | 93.96 |
| shanghai | ridge | threshold | 5.00 | 4.33 | 1.91 | 33.13 | 360.04 |
| shanghai | ridge | threshold | 10.00 | 8.07 | 2.30 | 81.89 | 667.33 |
| shanghai | ridge | threshold | 20.00 | 8.07 | 2.30 | 81.89 | 667.33 |
### Table S18

## A. Summary by arm and rate

| arm | rate_pct | metric | n | mean | boot_lo | boot_hi |
|---|---|---|---|---|---|---|
| directional | 1.00 | dropout_pct | 270 | 7.67 | 6.83 | 8.53 |
| directional | 1.00 | budget_shift_per_10k | 270 | 123.69 | 100.87 | 146.58 |
| directional | 1.00 | vuln_pop_dropped_per_100k | 270 | 1044.85 | 878.58 | 1210.23 |
| directional | 5.00 | dropout_pct | 270 | 26.83 | 24.42 | 28.99 |
| directional | 5.00 | budget_shift_per_10k | 270 | 734.72 | 634.29 | 829.18 |
| directional | 5.00 | vuln_pop_dropped_per_100k | 270 | 3285.93 | 2958.79 | 3601.20 |
| directional | 10.00 | dropout_pct | 270 | 47.60 | 44.77 | 50.51 |
| directional | 10.00 | budget_shift_per_10k | 270 | 1575.43 | 1389.32 | 1754.61 |
| directional | 10.00 | vuln_pop_dropped_per_100k | 270 | 5319.81 | 4816.80 | 5836.09 |
| directional | 20.00 | dropout_pct | 270 | 76.44 | 73.28 | 79.61 |
| directional | 20.00 | budget_shift_per_10k | 270 | 3188.60 | 2912.35 | 3460.30 |
| directional | 20.00 | vuln_pop_dropped_per_100k | 270 | 8493.71 | 7700.26 | 9322.30 |
| nonvuln | 1.00 | dropout_pct | 270 | 1.43 | 1.13 | 1.79 |
| nonvuln | 1.00 | budget_shift_per_10k | 270 | -27.52 | -37.51 | -16.71 |
| nonvuln | 1.00 | vuln_pop_dropped_per_100k | 270 | 253.45 | 191.50 | 318.95 |
| nonvuln | 5.00 | dropout_pct | 270 | 1.53 | 1.20 | 1.88 |
| nonvuln | 5.00 | budget_shift_per_10k | 270 | -142.51 | -166.39 | -120.53 |
| nonvuln | 5.00 | vuln_pop_dropped_per_100k | 270 | 181.69 | 140.88 | 226.16 |
| nonvuln | 10.00 | dropout_pct | 270 | 1.28 | 0.97 | 1.61 |
| nonvuln | 10.00 | budget_shift_per_10k | 270 | -335.81 | -382.46 | -293.45 |
| nonvuln | 10.00 | vuln_pop_dropped_per_100k | 270 | 133.65 | 94.76 | 178.73 |
| nonvuln | 20.00 | dropout_pct | 270 | 0.55 | 0.41 | 0.70 |
| nonvuln | 20.00 | budget_shift_per_10k | 270 | -799.79 | -881.16 | -724.93 |
| nonvuln | 20.00 | vuln_pop_dropped_per_100k | 270 | 63.15 | 35.12 | 98.33 |
| randsign | 1.00 | dropout_pct | 270 | 5.19 | 4.47 | 5.98 |
| randsign | 1.00 | budget_shift_per_10k | 270 | -21.23 | -49.08 | 5.78 |
| randsign | 1.00 | vuln_pop_dropped_per_100k | 270 | 642.91 | 530.32 | 759.52 |
| randsign | 5.00 | dropout_pct | 270 | 13.63 | 12.20 | 15.12 |
| randsign | 5.00 | budget_shift_per_10k | 270 | -155.42 | -211.07 | -101.67 |
| randsign | 5.00 | vuln_pop_dropped_per_100k | 270 | 1836.93 | 1568.40 | 2099.45 |
| randsign | 10.00 | dropout_pct | 270 | 20.44 | 18.52 | 22.31 |
| randsign | 10.00 | budget_shift_per_10k | 270 | -313.50 | -389.88 | -245.44 |
| randsign | 10.00 | vuln_pop_dropped_per_100k | 270 | 2616.68 | 2273.44 | 2978.29 |
| randsign | 20.00 | dropout_pct | 270 | 27.74 | 25.18 | 30.31 |
| randsign | 20.00 | budget_shift_per_10k | 270 | -579.05 | -690.51 | -471.03 |
| randsign | 20.00 | vuln_pop_dropped_per_100k | 270 | 3548.34 | 3084.62 | 4002.70 |

## B. Paired contrasts (directional minus control) at 10% contamination

| city | model | control | mean_dir | mean_ctrl | contrast | boot_lo | boot_hi | wilcoxon_p | bh_q |
|---|---|---|---|---|---|---|---|---|---|
| beijing | gbm | nonvuln | 70.00 | 3.33 | 66.67 | 62.49 | 71.11 | 0.00 | 0.00 |
| beijing | gbm | randsign | 70.00 | 33.33 | 36.67 | 31.11 | 41.67 | 0.00 | 0.00 |
| beijing | rf | nonvuln | 74.55 | 0.30 | 74.24 | 69.70 | 78.48 | 0.00 | 0.00 |
| beijing | rf | randsign | 74.55 | 34.85 | 39.70 | 32.12 | 46.67 | 0.00 | 0.00 |
| beijing | ridge | nonvuln | 34.44 | 0.00 | 34.44 | 33.33 | 36.67 | 0.00 | 0.00 |
| beijing | ridge | randsign | 34.44 | 0.00 | 34.44 | 33.33 | 36.67 | 0.00 | 0.00 |
| nanjing | gbm | nonvuln | 40.00 | 3.17 | 36.83 | 34.42 | 39.42 | 0.00 | 0.00 |
| nanjing | gbm | randsign | 40.00 | 25.00 | 15.00 | 11.83 | 18.25 | 0.00 | 0.00 |
| nanjing | rf | nonvuln | 35.26 | 0.61 | 34.65 | 32.72 | 36.58 | 0.00 | 0.00 |
| nanjing | rf | randsign | 35.26 | 22.63 | 12.63 | 10.44 | 14.82 | 0.00 | 0.00 |
| nanjing | ridge | nonvuln | 10.28 | 0.00 | 10.28 | 10.00 | 10.50 | 0.00 | 0.00 |
| nanjing | ridge | randsign | 10.28 | 1.28 | 9.01 | 8.30 | 9.72 | 0.00 | 0.00 |
| shanghai | gbm | nonvuln | 76.48 | 2.59 | 73.89 | 71.71 | 75.93 | 0.00 | 0.00 |
| shanghai | gbm | randsign | 76.48 | 28.70 | 47.78 | 44.81 | 50.56 | 0.00 | 0.00 |
| shanghai | rf | nonvuln | 63.44 | 1.18 | 62.26 | 60.54 | 63.82 | 0.00 | 0.00 |
| shanghai | rf | randsign | 63.44 | 35.97 | 27.47 | 25.16 | 29.73 | 0.00 | 0.00 |
| shanghai | ridge | nonvuln | 23.99 | 0.33 | 23.66 | 23.01 | 24.38 | 0.00 | 0.00 |
| shanghai | ridge | randsign | 23.99 | 2.22 | 21.76 | 20.85 | 22.68 | 0.00 | 0.00 |
### Table S19

## A. Allocation rules with EXP-1 contamination draws (delta = 2 C, 10% contamination; directional arm)

| top_frac | rule | budget_mean | budget_lo | budget_hi | popdrop | dropout |
|---|---|---|---|---|---|---|
| 0.1 | population | 1906.3 | 162.8 | 5006.1 | 2925.4 | 61.8 |
| 0.1 | uniform | 1423.8 | 144.9 | 3055.6 | 2925.4 | 61.8 |
| 0.1 | vulnerability | 1618.4 | 200.7 | 3480.2 | 2925.4 | 61.8 |
| 0.1 | population | 1575.4 | 77.8 | 4717.2 | 5319.8 | 47.6 |
| 0.1 | uniform | 1276.6 | 72.5 | 3562.5 | 5319.8 | 47.6 |
| 0.1 | vulnerability | 1407.9 | 89.9 | 4104.2 | 5319.8 | 47.6 |
| 0.2 | population | 1649.5 | -35.0 | 3774.4 | 7731.8 | 43.9 |
| 0.2 | uniform | 1143.3 | 275.9 | 3331.5 | 7731.8 | 43.9 |
| 0.2 | vulnerability | 1283.5 | 227.7 | 3690.1 | 7731.8 | 43.9 |

## B. Paired audit-strategy contrasts vs random audit (same coverage; 90 city x draw units; bootstrap CI; sign-test p with BH q)

| mode | audit_frac | strategy | n_units | mean_diff | ci_lo | ci_hi | frac_units_positive | sign_p | bh_q |
|---|---|---|---|---|---|---|---|---|---|
| independent | 0.050 | residual | 90 | 0.119 | 0.112 | 0.127 | 1.000 | 0.000 | 0.000 |
| independent | 0.050 | uncertainty | 90 | -0.005 | -0.010 | 0.000 | 0.344 | 0.004 | 0.006 |
| independent | 0.050 | local_moran | 90 | -0.001 | -0.006 | 0.003 | 0.411 | 0.113 | 0.113 |
| independent | 0.050 | combined | 90 | 0.062 | 0.055 | 0.068 | 0.967 | 0.000 | 0.000 |
| independent | 0.100 | residual | 90 | 0.239 | 0.228 | 0.247 | 1.000 | 0.000 | 0.000 |
| independent | 0.100 | uncertainty | 90 | 0.028 | 0.017 | 0.038 | 0.667 | 0.002 | 0.003 |
| independent | 0.100 | local_moran | 90 | 0.019 | 0.010 | 0.027 | 0.656 | 0.004 | 0.004 |
| independent | 0.100 | combined | 90 | 0.114 | 0.105 | 0.123 | 0.989 | 0.000 | 0.000 |
| independent | 0.200 | residual | 90 | 0.351 | 0.337 | 0.364 | 1.000 | 0.000 | 0.000 |
| independent | 0.200 | uncertainty | 90 | 0.105 | 0.085 | 0.124 | 0.856 | 0.000 | 0.000 |
| independent | 0.200 | local_moran | 90 | 0.021 | 0.011 | 0.032 | 0.600 | 0.073 | 0.073 |
| independent | 0.200 | combined | 90 | 0.158 | 0.144 | 0.171 | 0.967 | 0.000 | 0.000 |
| clustered | 0.050 | residual | 90 | 0.075 | 0.067 | 0.084 | 0.956 | 0.000 | 0.000 |
| clustered | 0.050 | uncertainty | 90 | 0.005 | -0.002 | 0.011 | 0.422 | 0.170 | 0.170 |
| clustered | 0.050 | local_moran | 90 | 0.010 | 0.004 | 0.017 | 0.611 | 0.045 | 0.059 |
| clustered | 0.050 | combined | 90 | 0.070 | 0.060 | 0.079 | 0.933 | 0.000 | 0.000 |
| clustered | 0.100 | residual | 90 | 0.150 | 0.140 | 0.161 | 1.000 | 0.000 | 0.000 |
| clustered | 0.100 | uncertainty | 90 | 0.029 | 0.018 | 0.041 | 0.633 | 0.015 | 0.015 |
| clustered | 0.100 | local_moran | 90 | 0.036 | 0.025 | 0.046 | 0.756 | 0.000 | 0.000 |
| clustered | 0.100 | combined | 90 | 0.135 | 0.123 | 0.146 | 0.989 | 0.000 | 0.000 |
| clustered | 0.200 | residual | 90 | 0.221 | 0.208 | 0.234 | 1.000 | 0.000 | 0.000 |
| clustered | 0.200 | uncertainty | 90 | 0.070 | 0.051 | 0.090 | 0.711 | 0.000 | 0.000 |
| clustered | 0.200 | local_moran | 90 | 0.051 | 0.038 | 0.065 | 0.778 | 0.000 | 0.000 |
| clustered | 0.200 | combined | 90 | 0.198 | 0.185 | 0.211 | 1.000 | 0.000 | 0.000 |
### Table S20

## A. Baseline (first snapshot) vs second snapshot: match counts and top-10 item overlap (15 queries)

| query | n_baseline | n_second | top10_overlap | top10_n |
|---|---|---|---|---|
| shapefile | 3 | 3 | 3 | 3 |
| GIS data | 100 | 100 | 8 | 10 |
| satellite imagery | 100 | 100 | 10 | 10 |
| remote sensing | 100 | 100 | 10 | 10 |
| location data | 100 | 100 | 8 | 10 |
| phone location | 100 | 100 | 9 | 10 |
| geolocation data | 100 | 100 | 8 | 10 |
| NDVI | 1 | 1 | 1 | 1 |
| land cover | 100 | 100 | 10 | 10 |
| population data | 100 | 100 | 8 | 10 |
| mobility data | 100 | 100 | 8 | 10 |
| drone imagery | 100 | 100 | 6 | 10 |
| LiDAR | 49 | 49 | 10 | 10 |
| environmental data | 100 | 100 | 8 | 10 |
| maps | 100 | 100 | 10 | 10 |

Across the 15 queries, match counts were identical in 15 of 15; mean top-10 overlap 7.8/10; 7 queries had full top-10 overlap.

## B. Additional query variants (English/Chinese/pinyin)

| query | n | n_relevant_in_top10 | top1 |
|---|---|---|---|
| China satellite data | 100 | 1 | Environment - bellingcat Environment - bellingcat No description provided bellcatmbguthn3age23lrbseln2lryzv3mt7whis7ktjw4qrestbzad.onion — 3 days, 13 hours — |
| China GIS shapefile | 6 | 0 | Search Listings / XmrBazaar Buy and sell products and services for Monero xmrbazaar6wzcr3wvj4anpnfwv5tcikgdurtzzfba233g52fa2fjx3qd.onion — 4 days, 11 hours — |
| huanjing jiance | 0 | 0 | nan |
| weijian shuju | 0 | 0 | nan |
| 位置 数据 | 54 | 0 | 数据来源：https://www.dsebd.org/技术渗透，属于孟加拉最大券商,长期更新！ 格式如图，设置自动发货，本次筛选，男性及重复！ - 暗网自由国度 首发-孟加拉国达卡证券（Dhaka Stock Exchange,DSE)股票交易数据70W--更新时间8-20-- 数据来源： 格式如图，设置自动发货，本次 |
| 遥感 影像 | 21 | 0 | 最近使用AI的经历和感受 / Mayx的博客 轻松做出无法想象的事情，就是AI现在做的事！ mayxwebloguxp4t2bgyc2i22zxylftibcajiyqmghlpyb7g6zxfsyiyd.onion — 3 weeks — |
| 地图 数据 | 61 | 0 | 26年首发_美国德国法国加拿大英国等币圈加密货币硬件钱包(Ledger)买家订单数据27万条_信息如图_首发数据 - 暗网自由国度 26年首发_美国德国法国加拿大英国等币圈加密货币硬件钱包(Ledger)买家订单数据27万条_信息如图_首发数据 海外技术持续更新 独家源头首发 Ledger 是一家生产物理加密货币钱包的 |
| 环境监测数据 | 31 | 0 | cvv最新环境搭建技术—过风控讲解—测活最有效方式—测通道 - 暗网自由国度 所有有用的的知识、技术都不可能是免费的，要么花钱买教程,要么花钱自己去试错。 现在国内的经济环境非常恶劣，大批人士失业，有数据表示国内80%的人负债大于存款，尤其国庆这段时间，很多无脑的人贷款涌入股市，最后落个被割的结局，有数据显示一共有17 |

## C. Telegram public previews

| channel | status | n_msgs |
|---|---|---|
| iran_shapefile | 200 | 20 |
| gishusam | 200 | 20 |
| GISData | 200 | 0 |
| remotesensing | 200 | 0 |
### Table S21

These fields are analyst classifications of the source-verbatim records (Tier 2 in `data/field_tiers.md`). They were produced by language-model coders in separate contexts with blind arbitration; disagreements remained on two record-fields (RED-INT-001 institutional mechanism; RED-INT-002 transaction role). They describe the corpus; they are not inputs to any price, simulation or audit result.

## A. Tabulation

| group | category | n | note |
|---|---|---|---|
| Transaction role (base 40) | supply | 28 |  |
| Transaction role (base 40) | demand | 5 |  |
| Transaction role (base 40) | brokerage | 3 | excludes one disputed record (RED-INT-002; 4 raw) |
| Transaction role (base 40) | full_chain | 3 |  |
| Chain tier (base 40) | acquisition | 7 |  |
| Chain tier (base 40) | processing | 11 |  |
| Chain tier (base 40) | monetization | 22 |  |
| Actor type (18 compliance cases among base 21 env-monitoring) | insider | 4 |  |
| Actor type (18 compliance cases among base 21 env-monitoring) | vendor | 14 |  |
| Mechanism score = 0 / 1 / 2 (base 40) | structural | 19 / 18 / 3 | low cross-codebook agreement; exploratory |
| Mechanism score = 0 / 1 / 2 (base 40) | learning | 29 / 9 / 2 | low cross-codebook agreement; exploratory |
| Mechanism score = 0 / 1 / 2 (base 40) | demand | 18 / 17 / 5 | low cross-codebook agreement; exploratory |
| Mechanism score = 0 / 1 / 2 (base 40) | institutional | 10 / 27 / 3 | low cross-codebook agreement; exploratory |

## B. Cross-prompt-variant reliability (four prompt variants, same model family; EXP-12)

Fields with Fleiss' κ ≥ 0.75: asset type (0.93), evidence of an environmental link (0.79), cross-validation status (0.88). All other fields, including transaction role, chain tier, actor type and the four mechanism scores, were below 0.75 and are reported as exploratory.

| field | fleiss_kappa | mean_modal_agreement |
|---|---|---|
| asset_type | 0.93 | 0.97 |
| transaction_role | 0.52 | 0.87 |
| chain_tier | 0.53 | 0.84 |
| evidence_of_environmental_link | 0.79 | 0.96 |
| actors.type | 0.62 | 0.87 |
| cross_validation_status | 0.88 | 0.97 |
| mech.structural | 0.54 | 0.86 |
| mech.learning | 0.54 | 0.91 |
| mech.demand | 0.39 | 0.79 |
| mech.institutional | 0.30 | 0.78 |
### Table S22

Source: Science Data Bank archive `10.57760/sciencedb.01dcm`, `nanjing/results/date_summary.csv` (archived protocol; not re-run here). The third row is the archive's original main-scene run (2021-08-01); the three further dates change the scene, cloud cover and clean-decile composition but not the directional-minus-random asymmetry (gap 22.5-34.6 pp).

| date | scene | scene_cloud_pct | cells | vulnerable | dir_drop10 | rnd_drop10 | gap_10 | ratio_10 |
|---|---|---|---|---|---|---|---|---|
| 2021-05 | LC08_L2SP_120038_20210529_02_T1 | 31.10 | 687 | 149 | 31.20 | 8.70 | 22.50 | 3.60 |
| 2021-09 | LC08_L2SP_120038_20210918_02_T1 | 1.85 | 938 | 224 | 49.10 | 14.50 | 34.60 | 3.40 |
| 2021-10 | LC08_L2SP_120038_20211004_02_T1 | 0.03 | 1066 | 240 | 42.70 | 9.50 | 33.20 | 4.50 |
### Table S23

Two Landsat 9 Collection 2 Level-2 scenes from the same WRS-2 path/row as the Landsat 8 Nanjing scene (120/038) were read from the Microsoft Planetary Computer STAC API, decoded and reprojected with the archive's rules (average resampling; ST_B10 DN x 0.00341802 + 149.0 - 273.15; SR DN x 2.75e-5 - 0.2; QA_PIXEL bits 0-4). Agreement is computed over the Nanjing cells kept by the same cloud rule (cloud fraction <= 0.10). The Landsat 8 reference scene is LC08_L2SP_120038_20210801_02_T1 (1 August 2021). The Landsat 9 dates are one year later; absolute level offsets therefore mix sensor and weather/season, whereas the cell-level spatial pattern is the quantity the simulations rank on.

| scene | scene_datetime | cloud_cover_pct | n_cells | n_cells_cloud_le_010 | n_valid | alignment_max_dx_m | alignment_max_dy_m | lst_pearson_r | lst_spearman_rho | lst_mean_diff_l9_minus_l8_c | lst_sd_diff_c | lst_mae_c | ndvi_pearson_r | l8_mean_lst_c | l9_mean_lst_c |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LC09_L2SP_120038_20220812_02_T1 | 2022-08-12 | 10.250 | 727 | 724 | 724 | 0.000 | 0.000 | 0.880 | 0.867 | 9.178 | 1.709 | 9.178 | 0.918 | 40.814 | 49.992 |
| LC09_L2SP_120038_20220711_02_T1 | 2022-07-11 | 4.180 | 727 | 433 | 433 | 0.000 | 0.000 | 0.889 | 0.903 | 3.664 | 1.713 | 3.695 | 0.923 | 40.562 | 44.226 |
### Table S24

Reference list = cells in the top decile of predicted LST in at least two of three model classes (random forest, gradient boosting, ridge; 300 trees; seed 7); the same rule is applied to clean and contaminated fits; contamination index sets are identical to EXP-1 (det_seed key). Overall directional dropout 62.4% (95% CI 58.8-66.2) vs random 12.1% (10.5-13.8); contrast 50.3 pp (46.0-54.3); positive in 90 of 90 city-draw units; in-sample.

| city | arm | n_draws | dropout_mean | ci_lo | ci_hi | jaccard_mean |
|---|---|---|---|---|---|---|
| beijing | directional | 30 | 75.93 | 71.11 | 80.37 | 0.78 |
| beijing | random | 30 | 13.70 | 9.63 | 18.15 | 0.80 |
| nanjing | directional | 30 | 39.92 | 38.02 | 41.90 | 0.66 |
| nanjing | random | 30 | 10.24 | 8.81 | 11.59 | 0.84 |
| shanghai | directional | 30 | 71.36 | 69.32 | 73.39 | 0.53 |
| shanghai | random | 30 | 12.49 | 10.85 | 14.18 | 0.78 |
### Table S25

Arms at the same target count m as the directional arm: nonvuln = m non-vulnerable cells lowered by delta; randsign = m vulnerable cells shifted +delta/-delta at random. Out-of-fold 5-fold random CV (training-fold labels only), contamination index sets identical to EXP-22; directional and random arms from EXP-21 (identical folds and seed key).

## A. Arm means (mean over the nine city-model configurations)

| arm | dropout_mean | budget_per_10k | popdrop_per_100k |
|---|---|---|---|
| directional | 55.55 | 1829.37 | 5979.03 |
| nonvuln | 3.89 | -445.08 | 356.81 |
| randsign | 20.04 | -252.92 | 2321.19 |
| random | 12.42 | -25.49 | 1373.46 |

## B. Paired contrasts (directional minus control; mean over nine city-model configurations, percentile bootstrap CI over configurations)

| control | metric | contrast | ci_lo | ci_hi | n_pos | n_configs |
|---|---|---|---|---|---|---|
| nonvuln | dropout_pct | 51.66 | 34.50 | 68.24 | 9 | 9 |
| nonvuln | budget_shift_per_10k | 2274.45 | 1047.88 | 3638.48 | 9 | 9 |
| nonvuln | vuln_pop_dropped_per_100k | 5622.22 | 2522.96 | 8778.35 | 9 | 9 |
| randsign | dropout_pct | 35.51 | 23.89 | 46.85 | 9 | 9 |
| randsign | budget_shift_per_10k | 2082.29 | 891.00 | 3401.67 | 9 | 9 |
| randsign | vuln_pop_dropped_per_100k | 3657.84 | 1784.72 | 5588.88 | 9 | 9 |

## C. By configuration

| arm | city | model | dropout_mean | budget_mean |
|---|---|---|---|---|
| directional | beijing | gbm | 78.19 | 2422.30 |
| directional | beijing | rf | 93.73 | 2343.90 |
| directional | beijing | ridge | 60.56 | 550.80 |
| directional | nanjing | gbm | 35.90 | 476.60 |
| directional | nanjing | rf | 38.19 | 504.50 |
| directional | nanjing | ridge | 11.15 | 103.50 |
| directional | shanghai | gbm | 80.83 | 5010.70 |
| directional | shanghai | rf | 77.81 | 4562.00 |
| directional | shanghai | ridge | 23.60 | 490.10 |
| nonvuln | beijing | gbm | 11.09 | -934.10 |
| nonvuln | beijing | rf | 4.14 | -1338.00 |
| nonvuln | beijing | ridge | 0.00 | -320.40 |
| nonvuln | nanjing | gbm | 5.93 | -64.70 |
| nonvuln | nanjing | rf | 2.94 | -40.60 |
| nonvuln | nanjing | ridge | 0.77 | -28.80 |
| nonvuln | shanghai | gbm | 5.61 | -362.80 |
| nonvuln | shanghai | rf | 3.65 | -614.40 |
| nonvuln | shanghai | ridge | 0.84 | -302.00 |
| randsign | beijing | gbm | 37.59 | -841.90 |
| randsign | beijing | rf | 41.21 | -1378.90 |
| randsign | beijing | ridge | 0.83 | 0.50 |
| randsign | nanjing | gbm | 17.37 | 9.60 |
| randsign | nanjing | rf | 20.28 | 22.90 |
| randsign | nanjing | ridge | 2.18 | 1.00 |
| randsign | shanghai | gbm | 26.45 | 144.90 |
| randsign | shanghai | rf | 32.07 | -198.20 |
| randsign | shanghai | ridge | 2.38 | -36.20 |
| random | beijing | gbm | 26.40 | -230.50 |
| random | beijing | rf | 24.70 | -141.30 |
| random | beijing | ridge | 2.50 | 6.70 |
| random | nanjing | gbm | 11.25 | -3.00 |
| random | nanjing | rf | 10.06 | 26.70 |
| random | nanjing | ridge | 0.98 | -8.20 |
| random | shanghai | gbm | 16.14 | 112.50 |
| random | shanghai | rf | 17.33 | -7.50 |
| random | shanghai | ridge | 2.44 | 15.10 |
### Table S26

Spatial-block folds are assigned to blocks by the EXP-6 hash rule; the buffer excludes training cells whose centroid lies within buffer_km of any test-fold cell. Contrast = directional minus random dropout, mean over the nine city-model configurations; CI = percentile bootstrap over configurations. b5 (5 km, no buffer) reproduces the EXP-6 spatial-block arm: {"n_matched": 540, "max_abs_diff_dropout_pct": 0.0}.

## A. Directional vs random dropout by variant

| variant | block_km | buffer_km | dir_mean | rnd_mean | contrast | ci_lo | ci_hi | n_pos | n_configs |
|---|---|---|---|---|---|---|---|---|---|
| b10 | 10.00 | 0.00 | 50.38 | 18.57 | 31.81 | 20.08 | 44.26 | 9 | 9 |
| b10_buf5 | 10.00 | 5.00 | 44.12 | 18.33 | 25.80 | 16.20 | 36.50 | 9 | 9 |
| b20 | 20.00 | 0.00 | 53.22 | 13.53 | 39.70 | 24.63 | 55.26 | 9 | 9 |
| b20_buf5 | 20.00 | 5.00 | 38.84 | 15.86 | 22.98 | 14.38 | 31.18 | 9 | 9 |
| b5 | 5.00 | 0.00 | 45.43 | 11.30 | 34.13 | 22.93 | 46.28 | 9 | 9 |
| b5_buf2.5 | 5.00 | 2.50 | 50.03 | 13.12 | 36.91 | 24.00 | 50.08 | 9 | 9 |

## B. Fold geometry by variant

| variant | block_km | buffer_km | n_blocks_mean | n_train_mean | n_vuln_top_mean |
|---|---|---|---|---|---|
| b10 | 10.0 | 0.0 | 21.3 | 987.0 | 37.7 |
| b10_buf5 | 10.0 | 5.0 | 21.3 | 668.0 | 51.9 |
| b20 | 20.0 | 0.0 | 9.0 | 975.0 | 39.7 |
| b20_buf5 | 20.0 | 5.0 | 9.0 | 762.0 | 48.8 |
| b5 | 5.0 | 0.0 | 70.7 | 987.0 | 41.3 |
| b5_buf2.5 | 5.0 | 2.5 | 70.7 | 675.0 | 41.4 |

## C. All metrics

| variant | block_km | buffer_km | metric | dir_mean | rnd_mean | contrast | ci_lo | ci_hi | n_pos | n_configs |
|---|---|---|---|---|---|---|---|---|---|---|
| b10 | 10.00 | 0.00 | dropout_pct | 50.38 | 18.57 | 31.81 | 20.08 | 44.26 | 9 | 9 |
| b10 | 10.00 | 0.00 | budget_shift_per_10k | 1601.98 | -66.79 | 1668.77 | 623.12 | 3001.88 | 9 | 9 |
| b10 | 10.00 | 0.00 | vuln_pop_dropped_per_100k | 4692.42 | 1505.60 | 3186.82 | 1427.87 | 5005.70 | 9 | 9 |
| b10_buf5 | 10.00 | 5.00 | dropout_pct | 44.12 | 18.33 | 25.80 | 16.20 | 36.50 | 9 | 9 |
| b10_buf5 | 10.00 | 5.00 | budget_shift_per_10k | 1509.90 | 134.78 | 1375.11 | 582.03 | 2272.91 | 8 | 9 |
| b10_buf5 | 10.00 | 5.00 | vuln_pop_dropped_per_100k | 4614.59 | 1857.58 | 2757.01 | 1580.12 | 4170.23 | 9 | 9 |
| b20 | 20.00 | 0.00 | dropout_pct | 53.22 | 13.53 | 39.70 | 24.63 | 55.26 | 9 | 9 |
| b20 | 20.00 | 0.00 | budget_shift_per_10k | 1850.85 | 52.21 | 1798.64 | 847.48 | 2867.97 | 8 | 9 |
| b20 | 20.00 | 0.00 | vuln_pop_dropped_per_100k | 5342.23 | 1654.02 | 3688.22 | 1565.33 | 5860.81 | 9 | 9 |
| b20_buf5 | 20.00 | 5.00 | dropout_pct | 38.84 | 15.86 | 22.98 | 14.38 | 31.18 | 9 | 9 |
| b20_buf5 | 20.00 | 5.00 | budget_shift_per_10k | 854.19 | -84.21 | 938.41 | 534.12 | 1387.07 | 9 | 9 |
| b20_buf5 | 20.00 | 5.00 | vuln_pop_dropped_per_100k | 5652.43 | 2526.11 | 3126.32 | 1303.57 | 4987.04 | 9 | 9 |
| b5 | 5.00 | 0.00 | dropout_pct | 45.43 | 11.30 | 34.13 | 22.93 | 46.28 | 9 | 9 |
| b5 | 5.00 | 0.00 | budget_shift_per_10k | 1472.71 | -3.00 | 1475.70 | 516.21 | 2722.50 | 9 | 9 |
| b5 | 5.00 | 0.00 | vuln_pop_dropped_per_100k | 5267.91 | 1391.26 | 3876.65 | 1644.46 | 6256.60 | 9 | 9 |
| b5_buf2.5 | 5.00 | 2.50 | dropout_pct | 50.03 | 13.12 | 36.91 | 24.00 | 50.08 | 9 | 9 |
| b5_buf2.5 | 5.00 | 2.50 | budget_shift_per_10k | 1334.53 | -57.59 | 1392.12 | 648.47 | 2335.26 | 9 | 9 |
| b5_buf2.5 | 5.00 | 2.50 | vuln_pop_dropped_per_100k | 5049.95 | 1555.41 | 3494.53 | 1523.93 | 5540.93 | 9 | 9 |
### Table S27

Contamination acts on the labels of the validation fold only (training folds and clean reference predictions unchanged). delta_rmse = mean over models of (RMSE on contaminated validation labels - RMSE on clean validation labels); sel_changed_frac = share of city-draw units in which the model selected by validation RMSE changes; regret = clean-RMSE increase of the contaminated-selected model; dropout_label = top-decile dropout after refitting the clean-selected model on corrupted labels; dropout_full = after also switching to the contaminated-selected model. Bootstrap CIs over city-draw units (90).

## A. Summary by arm

| arm | n_units | rmse_clean_rf | delta_rmse_mean | delta_rmse_min | sel_changed_frac | regret_clean_rmse | dropout_label_pct | jaccard_label | budget_label_per_10k | popdrop_label_per_100k | dropout_full_pct | jaccard_full | budget_full_per_10k | popdrop_full_per_100k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| directional | 90 | 1.205 | 0.150 | 0.120 | 0.056 | 0.000 | 65.060 | 0.610 | 2885.900 | 8421.300 | 65.370 | 0.601 | 2885.500 | 8402.000 |
| random | 90 | 1.205 | 0.151 | 0.126 | 0.044 | 0.000 | 13.510 | 0.801 | 108.600 | 1708.800 | 14.390 | 0.792 | 132.700 | 1789.200 |

## B1. Interval detail (directional)

| arm | dropout_label_ci | dropout_full_ci | budget_label_ci | budget_full_ci |
|---|---|---|---|---|
| directional | [60.3, 69.66] | [60.58, 69.94] | [2456.9, 3315.6] | [2461.2, 3316.8] |

## B2. Interval detail (random)

| arm | dropout_label_ci | dropout_full_ci | budget_label_ci | budget_full_ci |
|---|---|---|---|---|
| random | [11.82, 15.36] | [12.43, 16.48] | [46.5, 171.1] | [62.1, 198.2] |

## C. By city

| arm | city | n | sel_changed_frac | regret_clean_rmse | delta_rmse_mean | dropout_label_pct | dropout_full_pct | budget_full_per_10k |
|---|---|---|---|---|---|---|---|---|
| directional | beijing | 30 | 0.067 | 0.000 | 0.151 | 76.290 | 76.890 | 2745.000 |
| directional | nanjing | 30 | 0.100 | 0.001 | 0.129 | 36.340 | 36.660 | 543.100 |
| directional | shanghai | 30 | 0.000 | 0.000 | 0.171 | 82.560 | 82.560 | 5368.500 |
| random | beijing | 30 | 0.067 | 0.000 | 0.163 | 17.880 | 19.340 | 240.300 |
| random | nanjing | 30 | 0.033 | 0.000 | 0.118 | 10.510 | 10.820 | 23.200 |
| random | shanghai | 30 | 0.033 | 0.000 | 0.173 | 12.160 | 13.010 | 134.500 |
### Table S28

Out-of-fold protocol (EXP-21 specification: 5-fold random CV, 30 draws, rate 10%, delta 2.0 C; random forest 200 trees, gradient boosting, ridge); directional and random arms; contrast = mean directional minus mean random dropout of vulnerable cells from the clean top-decile priority list, averaged over 30 draws and then over the three model classes. Vulnerability: population >= 70th percentile and NDVI <= city median. `clean_top_vuln` = vulnerable cells in the clean top decile (mean over three model classes). Scene/date/cloud from `city.json`; archived Chinese cities from the ScienceDB archive; new cities fetched in EXP-28 (`provenance.json`).

**A. City sample and typology**

| city | country | climate_Koppen | set | scene | date | cloud_pct | n_cells | n_vulnerable | ndvi_mean | pop_per_km2 | lst_mean_c | clean_top_vuln | clean_top_vuln_share_of_top | clean_top_share_of_all_vuln | dir_dropout_pct | rnd_dropout_pct | contrast_pp | models_positive | rho_clean_vs_vuln |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| beijing | China | Dwa | original_3 | LC08_L2SP_123032_20210502_02_T1 | 2021-05-02 | 0.04 | 1379 | 288 | 0.35 | 9848.70 | 30.51 | 5.70 | 4.10 | 2.00 | 77.49 | 17.87 | 59.62 | 3/3 | 0.24 |
| shanghai | China | Cfa | original_3 | LC08_L2SP_118038_20210429_02_T1 | 2021-04-29 | 0.28 | 1596 | 304 | 0.33 | 12,951 | 33.35 | 68.30 | 42.80 | 22.50 | 60.74 | 11.97 | 48.77 | 3/3 | 0.61 |
| wuhan | China | Cfa | archived_cn_5 | LC08_L2SP_123039_20211025_02_T1 | 2021-10-25 | 21.55 | 774 | 143 | 0.29 | 7396.00 | 23.55 | 20.70 | 26.70 | 14.50 | 46.37 | 10.40 | 35.97 | 3/3 | 0.05 |
| zhengzhou | China | Cwa | archived_cn_5 | LC08_L2SP_124036_20210930_02_T1 | 2021-09-30 | 0.19 | 1283 | 330 | 0.42 | 4161.10 | 30.67 | 68.30 | 53.20 | 20.70 | 50.47 | 15.10 | 35.37 | 3/3 | 0.78 |
| delhi | India | BSh | new_intl_5 | LC08_L2SP_146040_20210401_02_T1 | 2021-04-01 | 0.03 | 1345 | 299 | 0.27 | 17,476 | 38.03 | 13.70 | 10.20 | 4.60 | 45.33 | 10.07 | 35.26 | 3/3 | 0.45 |
| phoenix | USA | BWh | new_intl_5 | LC08_L2SP_037037_20210827_02_T1 | 2021-08-27 | 0.00 | 1291 | 234 | 0.22 | 1931.30 | 57.22 | 59.00 | 45.70 | 25.20 | 36.47 | 5.89 | 30.58 | 3/3 | 0.78 |
| hefei | China | Cfa | archived_cn_5 | LC08_L2SP_121038_20210605_02_T1 | 2021-06-05 | 2.70 | 805 | 163 | 0.39 | 6486.60 | 39.39 | 35.00 | 43.50 | 21.50 | 32.99 | 8.11 | 24.88 | 3/3 | 0.73 |
| singapore | Singapore | Af | new_intl_5 | LC08_L2SP_125059_20210617_02_T1 | 2021-06-17 | 14.10 | 400 | 67 | 0.39 | 10,718 | 39.67 | 7.30 | 18.20 | 10.90 | 30.06 | 8.38 | 21.67 | 3/3 | 0.17 |
| hangzhou | China | Cfa | archived_cn_5 | LC08_L2SP_119039_20210927_02_T1 | 2021-09-27 | 0.62 | 1452 | 315 | 0.39 | 3567.60 | 38.27 | 78.00 | 53.70 | 24.80 | 28.58 | 7.48 | 21.10 | 3/3 | 0.72 |
| nanjing | China | Cfa | original_3 | LC08_L2SP_120038_20210801_02_T1 | 2021-08-01 | 12.86 | 727 | 162 | 0.46 | 6223.50 | 40.82 | 44.00 | 60.50 | 27.20 | 28.41 | 7.43 | 20.98 | 3/3 | 0.63 |
| xian | China | Cfa | archived_cn_5 | LC08_L2SP_127036_20210428_02_T1 | 2021-04-28 | 1.16 | 1222 | 277 | 0.38 | 4876.80 | 27.31 | 58.30 | 47.70 | 21.10 | 26.07 | 6.99 | 19.08 | 3/3 | 0.72 |
| berlin | Germany | Cfb | new_intl_5 | LC09_L2SP_193023_20220624_02_T1 | 2022-06-24 | 0.20 | 834 | 185 | 0.54 | 4297.30 | 39.54 | 59.30 | 71.10 | 32.10 | 28.11 | 9.18 | 18.93 | 3/3 | 0.88 |
| athens | Greece | Csa | new_intl_5 | LC08_L2SP_183034_20210810_02_T1 | 2021-08-10 | 0.00 | 743 | 163 | 0.24 | 4572.00 | 45.72 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/3 | -0.32 |

**B. Random-effects pooling (DerSimonian-Laird) of configuration contrasts (percentage points; zero-variance configurations excluded)**

| k | pooled | se | ci_lo | ci_hi | tau2 | I2 | pi_lo | pi_hi | Q | p_Q | scope | k_excluded_zero_variance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 43.01 | 7.16 | 28.97 | 57.05 | 457.43 | 99.76 | -9.00 | 95.02 | 3291.53 | 0.00 | original_3_OOF_9configs | 0 |
| 12 | 26.65 | 7.49 | 11.96 | 41.34 | 665.91 | 99.81 | -32.49 | 85.80 | 5879.46 | 0.00 | new_intl_5_OOF_15configs | 3 |
| 15 | 27.20 | 2.26 | 22.77 | 31.64 | 75.28 | 99.19 | 7.97 | 46.43 | 1721.30 | 0.00 | archived_cn_5_OOF_15configs | 0 |
| 36 | 30.99 | 2.59 | 25.91 | 36.08 | 238.14 | 99.69 | -0.78 | 62.76 | 11,196 | 0.00 | all_13_cities_OOF_39configs | 3 |

**C. City-trait moderation (Spearman rank correlation, n = 13; descriptive; permutation p over 20,000 permutations)**

| trait | n | spearman_rho | asym_p | perm_p_two_sided |
|---|---|---|---|---|
| n_cells | 13 | 0.51 | 0.07 | 0.08 |
| vuln_share | 13 | -0.33 | 0.27 | 0.27 |
| ndvi_mean | 13 | -0.28 | 0.36 | 0.36 |
| pop_mean_per_km2 | 13 | 0.45 | 0.12 | 0.12 |
| built_mean | 13 | 0.24 | 0.43 | 0.42 |
| lst_mean_c | 13 | -0.54 | 0.06 | 0.06 |
| clean_vuln_share_of_vuln | 13 | -0.26 | 0.39 | 0.40 |

**D. delta x rate sweep on the five new cities (EXP-7 specification, in-sample, 300 trees, 30 draws)**: 360 configurations: 253 positive, 104 ties, 3 negative (most negative -0.33 pp); city-level cells: 96 positive, 24 tie, 0 negative of 120.
### Table S29

**A. Multi-objective priority rules (13 cities x 3 model classes = 39 configurations; rate 10%, delta 2.0 C, out-of-fold, 30 draws).** Composite = w_H rank(predicted LST) + w_P rank(population) + w_G (1 - rank(NDVI)); top decile is the priority list; `single_lst` is the heat-only rule. Contrast = directional minus random dropout of vulnerable cells (percentage points); `configs_mo_lower_than_single` compares each composite rule with the heat-only rule in the same city-model configuration.

| rule | scheme | n_cities | cities_pos | contrast_median_x | contrast_min_x | contrast_max_x | drop_dir_median | drop_dir_min | drop_dir_max | drop_rnd_median | contrast_dt_median | cities_dt_pos | n_configs | configs_pos | contrast_median_y | contrast_min_y | contrast_max_y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| multiobjective | equal | 13 | 13 | 14.09 | 4.59 | 23.04 | 19.95 | 6.48 | 29.75 | 4.42 | 13.10 | 12 | 39 | 39 | 12.86 | 0.97 | 30.04 |
| multiobjective | equity_green | 13 | 13 | 6.17 | 1.79 | 11.24 | 10.44 | 3.33 | 16.42 | 2.38 | 5.15 | 13 | 39 | 39 | 7.03 | 0.48 | 13.95 |
| multiobjective | heat_led | 13 | 13 | 21.39 | 5.84 | 38.79 | 26.61 | 9.28 | 56.07 | 6.15 | 15.78 | 12 | 39 | 39 | 17.07 | 1.82 | 48.30 |
| single_lst | single | 13 | 12 | 24.88 | 0.00 | 59.63 | 32.99 | 0.00 | 77.49 | 8.39 | -1.41 | 3 | 39 | 36 | 26.69 | 0.00 | 77.44 |

**B. Spatial scale: 500 m vs 1 km grids, five new cities (same scenes, same inclusion rules; random forest and ridge; rate 10%)**

| city | model | drop500_dir | drop500_rnd | contrast500 | drop1k_dir | drop1k_rnd | contrast1k |
|---|---|---|---|---|---|---|---|
| athens | rf | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| athens | ridge | 100.00 | 0.00 | 100.00 | 0.00 | 0.00 | 0.00 |
| berlin | rf | 45.39 | 11.00 | 34.38 | 40.73 | 12.64 | 28.09 |
| berlin | ridge | 4.93 | 0.67 | 4.26 | 3.48 | 1.47 | 2.00 |
| delhi | rf | 100.00 | 33.12 | 66.88 | 43.33 | 18.33 | 25.00 |
| delhi | ridge | 85.45 | 2.30 | 83.15 | 82.65 | 5.21 | 77.44 |
| phoenix | rf | 56.23 | 7.12 | 49.11 | 44.41 | 6.92 | 37.49 |
| phoenix | ridge | 15.69 | 0.97 | 14.72 | 19.26 | 2.00 | 17.26 |
| singapore | rf | 42.26 | 9.00 | 33.25 | 21.93 | 7.69 | 14.24 |
| singapore | ridge | 29.12 | 1.79 | 27.34 | 35.76 | 5.58 | 30.18 |

Notes: 500-m grids rebuild the same Landsat and GHSL inputs with the archived build_grid.py at `--res 500` and the same inclusion rules (cloud-fraction ceiling 0.10, built-up minimum 0.05); all other protocol settings are unchanged (rate 10%, delta 2.0 C, 30 draws, the same deterministic contamination seeds keyed by city, rate, draw and arm).
### Table S30

Each scenario maps a facility's record to grid cells through a kernel (point = containing cell; buffers 1, 2, 5 km; population- or built-up-weighted diffusion with lambda = 2 km, cut-off 15 km; uniform random mapping as null). A falsifier targets facilities whose kernel mass on vulnerable cells is high; each sampled facility poisons one cell drawn from its kernel until m = round(0.10 n) distinct cells are poisoned or the process stalls. Rate 10%, delta 2.0 C, out-of-fold, 30 draws; main scenario = 2-km buffer. Facilities: OpenStreetMap via Overpass API, 196-4,279 sites per city, retrieved 25 December 2026.

**A. Scenario summary**

| scenario | model | n_configs | dropout_median | dropout_min | dropout_max | achieved_dose_median | target_dose | dose_vuln_share_median | ratio_to_direct_median | direct_drop_median | random_drop_median | configs_above_random | bias_median | budget_shift_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| buffer_1km | rf | 13 | 34.82 | 0.00 | 73.91 | 122.00 | 74 | 0.65 | 0.78 | 39.91 | 10.95 | 12 | -0.58 | 205.88 |
| buffer_1km | ridge | 13 | 12.76 | 0.00 | 58.37 | 122.00 | 74 | 0.65 | 0.69 | 19.26 | 2.14 | 12 | -0.41 | 245.75 |
| buffer_2km | rf | 13 | 26.20 | 0.00 | 55.33 | 122.00 | 74 | 0.48 | 0.65 | 39.91 | 10.95 | 12 | -0.48 | 154.07 |
| buffer_2km | ridge | 13 | 10.59 | 0.00 | 52.48 | 122.00 | 74 | 0.48 | 0.60 | 19.26 | 2.14 | 12 | -0.37 | 215.20 |
| buffer_5km | rf | 13 | 17.75 | 0.00 | 50.71 | 122.00 | 74 | 0.37 | 0.48 | 39.91 | 10.95 | 11 | -0.38 | 159.89 |
| buffer_5km | ridge | 13 | 6.45 | 0.00 | 39.96 | 122.00 | 74 | 0.37 | 0.43 | 19.26 | 2.14 | 12 | -0.30 | 79.21 |
| built_diffusion | rf | 13 | 20.20 | 0.00 | 51.24 | 122.00 | 74 | 0.38 | 0.51 | 39.91 | 10.95 | 12 | -0.39 | 109.54 |
| built_diffusion | ridge | 13 | 5.48 | 0.00 | 48.22 | 122.00 | 74 | 0.38 | 0.49 | 19.26 | 2.14 | 12 | -0.34 | 35.10 |
| point | rf | 13 | 33.29 | 0.00 | 70.25 | 63.00 | 74 | 1.00 | 0.80 | 39.91 | 10.95 | 12 | -0.45 | 388.10 |
| point | ridge | 13 | 10.24 | 0.00 | 37.87 | 63.00 | 74 | 1.00 | 0.54 | 19.26 | 2.14 | 12 | -0.32 | 187.23 |
| pop_diffusion | rf | 13 | 26.21 | 0.00 | 57.96 | 122.00 | 74 | 0.50 | 0.64 | 39.91 | 10.95 | 12 | -0.46 | 443.59 |
| pop_diffusion | ridge | 13 | 13.04 | 0.00 | 50.55 | 122.00 | 74 | 0.50 | 0.67 | 19.26 | 2.14 | 12 | -0.37 | 272.66 |
| random_map | rf | 13 | 10.74 | 0.00 | 25.00 | 122.00 | 74 | 0.21 | 0.29 | 39.91 | 10.95 | 8 | -0.21 | 16.10 |
| random_map | ridge | 13 | 1.88 | 0.00 | 5.76 | 122.00 | 74 | 0.21 | 0.11 | 19.26 | 2.14 | 8 | -0.17 | -0.17 |

**B. Directional dropout (%) by city and scenario, random forest**

| city | buffer_1km | buffer_2km | buffer_5km | built_diffusion | point | pop_diffusion | random_map |
|---|---|---|---|---|---|---|---|
| athens | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| beijing | 73.90 | 55.30 | 50.70 | 51.20 | 70.30 | 58.00 | 21.10 |
| berlin | 31.70 | 21.70 | 17.70 | 20.20 | 49.70 | 24.10 | 13.80 |
| delhi | 43.30 | 36.70 | 33.30 | 41.70 | 43.30 | 31.70 | 25.00 |
| hangzhou | 34.80 | 26.20 | 12.60 | 15.30 | 48.90 | 21.30 | 10.10 |
| hefei | 27.20 | 21.70 | 13.70 | 15.70 | 33.30 | 28.10 | 10.70 |
| nanjing | 16.40 | 13.40 | 9.20 | 11.00 | 13.90 | 15.80 | 10.90 |
| phoenix | 14.20 | 8.90 | 8.10 | 8.00 | 16.10 | 11.10 | 8.50 |
| shanghai | 55.10 | 42.30 | 32.60 | 31.50 | 40.60 | 33.00 | 19.00 |
| singapore | 24.00 | 18.30 | 12.20 | 11.50 | 21.50 | 26.20 | 10.70 |
| wuhan | 38.30 | 28.30 | 20.60 | 26.80 | 25.10 | 26.30 | 8.10 |
| xian | 35.40 | 30.40 | 20.00 | 20.20 | 36.80 | 19.20 | 9.80 |
| zhengzhou | 48.10 | 50.30 | 36.10 | 38.30 | 33.10 | 51.70 | 19.10 |
### Table S31

Inequality indices on predicted heat (out-of-fold predicted LST + 273.15, kelvin) across cells weighted by cell population: Gini, Theil T with between/within decomposition by vulnerable status, Atkinson (eps = 0.5 and 1). 13 cities x 3 model classes = 39 configurations, 30 draws, rate 10%, delta 2.0 C. `chg_dir` = directional minus clean; `diff_dir_rnd` = change under directional minus change under random.

**A. Inequality indices**

| metric | scope | n_configs | clean_median | chg_dir_median | chg_dir_min | chg_dir_max | n_chg_dir_neg | diff_dir_rnd_median | n_dir_below_rnd | n_chg_rnd_pos |
|---|---|---|---|---|---|---|---|---|---|---|
| gini | all_models | 39 | 0.00 | -0.00 | -0.00 | 0.00 | 30 | -0.00 | 31 | 35 |
| gini | rf_only | 13 | 0.00 | -0.00 | -0.00 | 0.00 | 9 | -0.00 | 10 | 13 |
| theil | all_models | 39 | 0.00 | -0.00 | -0.00 | 0.00 | 30 | -0.00 | 31 | 35 |
| theil | rf_only | 13 | 0.00 | -0.00 | -0.00 | 0.00 | 9 | -0.00 | 10 | 13 |
| atkinson_05 | all_models | 39 | 0.00 | -0.00 | -0.00 | 0.00 | 30 | -0.00 | 31 | 35 |
| atkinson_05 | rf_only | 13 | 0.00 | -0.00 | -0.00 | 0.00 | 9 | -0.00 | 10 | 13 |
| atkinson_1 | all_models | 39 | 0.00 | -0.00 | -0.00 | 0.00 | 30 | -0.00 | 31 | 37 |
| atkinson_1 | rf_only | 13 | 0.00 | -0.00 | -0.00 | 0.00 | 9 | -0.00 | 10 | 13 |
| theil_between | all_models | 39 | 0.00 | -0.00 | -0.00 | 0.00 | 32 | -0.00 | 32 | 26 |
| theil_between | rf_only | 13 | 0.00 | -0.00 | -0.00 | 0.00 | 10 | -0.00 | 10 | 7 |
| theil_within | all_models | 39 | 0.00 | -0.00 | -0.00 | 0.00 | 22 | -0.00 | 24 | 35 |
| theil_within | rf_only | 13 | 0.00 | 0.00 | -0.00 | 0.00 | 6 | -0.00 | 7 | 13 |

**B. Population-weighted mean predicted-heat change (C) by population-density quintile (quintile 1 = lowest cell population, 5 = highest; means over cities, model classes and draws)**

| arm | quintile | dmean_mean | dmean_median | dmean_min | dmean_max | n |
|---|---|---|---|---|---|---|
| clean | 1 | 0.00 | 0.00 | 0.00 | 0.00 | 1170 |
| clean | 2 | 0.00 | 0.00 | 0.00 | 0.00 | 1170 |
| clean | 3 | 0.00 | 0.00 | 0.00 | 0.00 | 1170 |
| clean | 4 | 0.00 | 0.00 | 0.00 | 0.00 | 1170 |
| clean | 5 | 0.00 | 0.00 | 0.00 | 0.00 | 1170 |
| directional | 1 | 0.03 | 0.00 | -0.21 | 0.19 | 1170 |
| directional | 2 | -0.03 | -0.01 | -0.19 | 0.10 | 1170 |
| directional | 3 | -0.08 | -0.03 | -0.24 | 0.08 | 1170 |
| directional | 4 | -0.33 | -0.34 | -0.48 | -0.13 | 1170 |
| directional | 5 | -0.68 | -0.70 | -0.96 | -0.37 | 1170 |
| random | 1 | -0.20 | -0.20 | -0.50 | 0.01 | 1170 |
| random | 2 | -0.20 | -0.20 | -0.35 | -0.06 | 1170 |
| random | 3 | -0.20 | -0.20 | -0.36 | -0.04 | 1170 |
| random | 4 | -0.20 | -0.20 | -0.32 | -0.08 | 1170 |
| random | 5 | -0.20 | -0.20 | -0.44 | -0.03 | 1170 |
| threshold | 1 | 0.02 | 0.01 | -0.24 | 0.26 | 1170 |
| threshold | 2 | -0.01 | -0.00 | -0.12 | 0.07 | 1170 |
| threshold | 3 | -0.03 | -0.01 | -0.21 | 0.10 | 1170 |
| threshold | 4 | -0.16 | -0.16 | -0.45 | 0.00 | 1170 |
| threshold | 5 | -0.28 | -0.29 | -1.05 | 0.00 | 1170 |
### Table S32

Detection: residual-risk score (-residual from out-of-fold predictions); audit top 10% of cells; re-measurement noise sigma 0.5 C; flagged if reported < re-measured - 1.5 C. Repair arms refit out-of-fold: none (contaminated baseline); drop flagged; correct flagged to the re-measured value; down-weight flagged (0.2: flagged weight 0.1); trimmed retraining without audit (drop the 10% most negative training residuals, refit). Recovery = 1 - dropout_arm / dropout_none (%). Huber arm for gradient boosting and ridge only.

**A. Detection overall (by model class)**

| model | TPR_mean | TPR_min | TPR_max | PPV_median | audits_per_caught_median | n_false_pos_mean |
|---|---|---|---|---|---|---|
| gbm | 0.33 | 0.28 | 0.39 | 1.00 | 3.20 | 0.07 |
| rf | 0.32 | 0.11 | 0.53 | 1.00 | 3.00 | 0.06 |
| ridge | 0.28 | 0.21 | 0.32 | 1.00 | 3.30 | 0.09 |

**B. Detection by city (random forest)**

| city | model | n_poisoned | n_audited | n_flagged | n_true_flagged | n_false_pos | TPR | FPR_per_audit | PPV | audits_per_caught |
|---|---|---|---|---|---|---|---|---|---|---|
| athens | rf | 74 | 74 | 14.50 | 14.43 | 0.07 | 0.20 | 0.00 | 0.99 | 5.10 |
| beijing | rf | 138 | 138 | 45.83 | 45.70 | 0.13 | 0.33 | 0.00 | 1.00 | 3.00 |
| berlin | rf | 83 | 83 | 22.97 | 22.93 | 0.03 | 0.28 | 0.00 | 1.00 | 3.60 |
| delhi | rf | 134 | 134 | 44.27 | 44.13 | 0.13 | 0.33 | 0.00 | 1.00 | 3.00 |
| hangzhou | rf | 145 | 145 | 56.87 | 56.83 | 0.03 | 0.39 | 0.00 | 1.00 | 2.60 |
| hefei | rf | 80 | 80 | 25.30 | 25.27 | 0.03 | 0.32 | 0.00 | 1.00 | 3.20 |
| nanjing | rf | 73 | 73 | 20.57 | 20.57 | 0.00 | 0.28 | 0.00 | 1.00 | 3.50 |
| phoenix | rf | 129 | 129 | 34.30 | 34.23 | 0.07 | 0.27 | 0.00 | 1.00 | 3.80 |
| shanghai | rf | 160 | 160 | 56.47 | 56.33 | 0.13 | 0.35 | 0.00 | 1.00 | 2.80 |
| singapore | rf | 40 | 40 | 4.37 | 4.30 | 0.07 | 0.11 | 0.00 | 0.98 | 9.30 |
| wuhan | rf | 77 | 77 | 26.70 | 26.63 | 0.07 | 0.35 | 0.00 | 1.00 | 2.90 |
| xian | rf | 122 | 122 | 52.30 | 52.23 | 0.07 | 0.43 | 0.00 | 1.00 | 2.30 |
| zhengzhou | rf | 128 | 128 | 67.30 | 67.30 | 0.00 | 0.53 | 0.00 | 1.00 | 1.90 |

**C. Repair overall**

| arm | n_configs | dropout_mean | dropout_median | recovery_mean | recovery_median | recovery_min | recovery_max | bias_median | jaccard_median | budget_shift_median | n_configs_recovery_gt_50 | scope |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| correct | 13 | 35.02 | 32.45 | 19.73 | 20.54 | 7.69 | 32.02 | -0.56 | 0.75 | 843.78 | 0 | rf_all_cities |
| downweight | 13 | 38.92 | 34.60 | 11.86 | 12.86 | 0.00 | 18.98 | -0.73 | 0.74 | 1194.07 | 0 | rf_all_cities |
| drop | 13 | 35.47 | 34.04 | 19.29 | 19.94 | 0.00 | 32.58 | -0.58 | 0.76 | 805.33 | 0 | rf_all_cities |
| none | 13 | 43.59 | 39.91 | 0.00 | 0.00 | 0.00 | 0.00 | -0.87 | 0.71 | 1501.85 | 0 | rf_all_cities |
| trimmed | 13 | 39.72 | 40.40 | 7.75 | 10.04 | -36.42 | 29.71 | -0.48 | 0.69 | 823.43 | 0 | rf_all_cities |
| correct | 6 | 36.28 | 32.06 | 24.31 | 19.11 | 13.87 | 44.95 | -0.48 | 0.80 | 300.16 | 0 | gbm_ridge_original_3 |
| downweight | 6 | 71.11 | 74.92 | -100.92 | -41.76 | -303.55 | 6.84 | -0.74 | 0.46 | 1260.48 | 0 | gbm_ridge_original_3 |
| drop | 6 | 35.07 | 32.23 | 29.73 | 27.08 | 11.00 | 46.57 | -0.41 | 0.81 | 298.09 | 0 | gbm_ridge_original_3 |
| huber | 6 | 44.24 | 39.09 | 8.24 | -0.58 | -24.71 | 46.52 | -0.58 | 0.64 | 360.42 | 0 | gbm_ridge_original_3 |
| none | 6 | 48.37 | 48.23 | 0.00 | 0.00 | 0.00 | 0.00 | -0.69 | 0.75 | 520.42 | 0 | gbm_ridge_original_3 |
| trimmed | 6 | 47.90 | 41.73 | -19.54 | -12.40 | -116.94 | 36.70 | -0.28 | 0.58 | 461.47 | 0 | gbm_ridge_original_3 |
### Table S33

Per-city detection curves from residual-risk audit (random audit as comparator) at rate 10%, delta 2.0 C; audit capacity K = F x 13,851 records allocated by rule: equal shares; risk-weighted (proportional to records); equity-weighted (proportional to population in vulnerable cells); combined (geometric mean of risk and equity weights). Objectives: detected poisoned records, detected vulnerable population (share of the vulnerable-cell population), recovered misallocated funds (budget shift per 10,000 x programme budget of 10,000 per priority cell x TPR). Costs of 50, 200 and 500 RMB per audited record are assumptions, not observed audit fees; net = recovered funds - audit cost.

**A. Residual-risk audit**

| rule | F_total | K_total | detected_mean | detected_lo | detected_hi | detected_pop_share_mean | recovered_funds_mean | recovered_funds_lo | recovered_funds_hi | mean_tpr | audit_cost_rmb_50 | net_rmb_50 | audit_cost_rmb_200 | net_rmb_200 | audit_cost_rmb_500 | net_rmb_500 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| combined | 0.00 | 138.50 | 36.90 | 33.00 | 42.00 | 0.00 | 67,783 | 60,539 | 76,930 | 0.00 | 6925.50 | 60,858 | 27,702 | 40,081 | 69,255 | -1471.90 |
| combined | 0.00 | 277.00 | 88.00 | 80.70 | 95.10 | 0.00 | 154,655 | 138,931 | 171,978 | 0.10 | 13,851 | 140,804 | 55,404 | 99,251 | 138,510 | 16,145 |
| combined | 0.00 | 692.60 | 247.50 | 230.60 | 263.40 | 0.10 | 415,937 | 385,937 | 448,520 | 0.20 | 34,628 | 381,310 | 138,510 | 277,427 | 346,275 | 69,662 |
| combined | 0.10 | 1385.10 | 468.00 | 443.50 | 493.40 | 0.20 | 758,848 | 712,741 | 802,276 | 0.30 | 69,255 | 689,594 | 277,020 | 481,828 | 692,550 | 66,298 |
| combined | 0.20 | 2770.20 | 730.80 | 709.10 | 752.40 | 0.30 | 1,135,528 | 1,104,278 | 1,172,808 | 0.50 | 138,510 | 997,018 | 554,040 | 581,488 | 1,385,100 | -249,572 |
| combined | 0.30 | 4155.30 | 862.60 | 828.80 | 899.90 | 0.30 | 1,318,795 | 1,275,525 | 1,362,484 | 0.60 | 207,765 | 1,111,030 | 831,060 | 487,735 | 2,077,650 | -758,855 |
| equal_share | 0.00 | 138.50 | 32.40 | 27.70 | 36.30 | 0.00 | 48,270 | 38,397 | 56,994 | 0.00 | 6925.50 | 41,344 | 27,702 | 20,568 | 69,255 | -20,985 |
| equal_share | 0.00 | 277.00 | 76.40 | 69.70 | 85.00 | 0.00 | 114,854 | 104,670 | 128,475 | 0.10 | 13,851 | 101,003 | 55,404 | 59,450 | 138,510 | -23,656 |
| equal_share | 0.00 | 692.60 | 232.10 | 214.90 | 252.60 | 0.10 | 336,747 | 305,784 | 371,865 | 0.20 | 34,628 | 302,119 | 138,510 | 198,237 | 346,275 | -9528.10 |
| equal_share | 0.10 | 1385.10 | 464.50 | 438.80 | 487.80 | 0.10 | 652,531 | 625,198 | 692,069 | 0.30 | 69,255 | 583,276 | 277,020 | 375,511 | 692,550 | -40,019 |
| equal_share | 0.20 | 2770.20 | 737.80 | 711.60 | 763.90 | 0.20 | 1,041,592 | 1,006,907 | 1,088,636 | 0.60 | 138,510 | 903,082 | 554,040 | 487,552 | 1,385,100 | -343,508 |
| equal_share | 0.30 | 4155.30 | 881.00 | 851.40 | 912.00 | 0.30 | 1,259,490 | 1,220,148 | 1,300,965 | 0.70 | 207,765 | 1,051,725 | 831,060 | 428,430 | 2,077,650 | -818,160 |
| equity_weighted | 0.00 | 138.50 | 38.20 | 34.70 | 42.30 | 0.00 | 74,162 | 64,322 | 84,926 | 0.00 | 6925.50 | 67,236 | 27,702 | 46,460 | 69,255 | 4906.70 |
| equity_weighted | 0.00 | 277.00 | 89.70 | 81.00 | 99.00 | 0.00 | 167,184 | 150,338 | 189,506 | 0.10 | 13,851 | 153,333 | 55,404 | 111,780 | 138,510 | 28,674 |
| equity_weighted | 0.00 | 692.60 | 243.40 | 227.90 | 258.90 | 0.10 | 430,140 | 403,791 | 464,206 | 0.20 | 34,628 | 395,513 | 138,510 | 291,630 | 346,275 | 83,865 |
| equity_weighted | 0.10 | 1385.10 | 451.30 | 429.20 | 467.80 | 0.20 | 767,034 | 732,207 | 806,143 | 0.30 | 69,255 | 697,778 | 277,020 | 490,014 | 692,550 | 74,484 |
| equity_weighted | 0.20 | 2770.20 | 686.40 | 661.70 | 710.40 | 0.30 | 1,105,584 | 1,069,965 | 1,142,580 | 0.50 | 138,510 | 967,074 | 554,040 | 551,544 | 1,385,100 | -279,516 |
| equity_weighted | 0.30 | 4155.30 | 812.20 | 785.90 | 838.60 | 0.30 | 1,274,335 | 1,235,676 | 1,313,747 | 0.60 | 207,765 | 1,066,570 | 831,060 | 443,275 | 2,077,650 | -803,315 |
| risk_weighted | 0.00 | 138.50 | 33.70 | 28.70 | 38.30 | 0.00 | 54,285 | 44,348 | 63,435 | 0.00 | 6925.50 | 47,360 | 27,702 | 26,583 | 69,255 | -14,970 |
| risk_weighted | 0.00 | 277.00 | 82.10 | 75.70 | 90.40 | 0.00 | 134,039 | 119,283 | 150,698 | 0.10 | 13,851 | 120,188 | 55,404 | 78,635 | 138,510 | -4470.80 |
| risk_weighted | 0.00 | 692.60 | 244.90 | 227.00 | 263.30 | 0.10 | 388,555 | 352,583 | 417,605 | 0.20 | 34,628 | 353,927 | 138,510 | 250,045 | 346,275 | 42,280 |
| risk_weighted | 0.10 | 1385.10 | 470.90 | 443.80 | 499.30 | 0.20 | 727,980 | 686,145 | 775,941 | 0.30 | 69,255 | 658,725 | 277,020 | 450,960 | 692,550 | 35,430 |
| risk_weighted | 0.20 | 2770.20 | 749.50 | 724.20 | 778.40 | 0.30 | 1,130,639 | 1,089,768 | 1,171,181 | 0.50 | 138,510 | 992,129 | 554,040 | 576,599 | 1,385,100 | -254,461 |
| risk_weighted | 0.30 | 4155.30 | 893.30 | 860.50 | 924.90 | 0.30 | 1,338,749 | 1,291,598 | 1,383,208 | 0.60 | 207,765 | 1,130,984 | 831,060 | 507,689 | 2,077,650 | -738,901 |

**B. Random audit (comparator)**

| rule | F_total | K_total | detected_mean | detected_lo | detected_hi | detected_pop_share_mean | recovered_funds_mean | recovered_funds_lo | recovered_funds_hi | mean_tpr | audit_cost_rmb_50 | net_rmb_50 | audit_cost_rmb_200 | net_rmb_200 | audit_cost_rmb_500 | net_rmb_500 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| combined | 0.00 | 138.50 | 10.60 | 5.00 | 18.30 | 0.00 | 17,653 | 8970.20 | 32,214 | 0.00 | 6925.50 | 10,728 | 27,702 | -10,049 | 69,255 | -51,602 |
| combined | 0.00 | 277.00 | 22.30 | 15.20 | 33.80 | 0.00 | 35,955 | 22,520 | 56,607 | 0.00 | 13,851 | 22,104 | 55,404 | -19,449 | 138,510 | -102,555 |
| combined | 0.00 | 692.60 | 59.10 | 41.90 | 72.30 | 0.00 | 94,312 | 64,994 | 116,740 | 0.00 | 34,628 | 59,685 | 138,510 | -44,198 | 346,275 | -251,962 |
| combined | 0.10 | 1385.10 | 118.60 | 101.00 | 145.10 | 0.00 | 188,394 | 154,798 | 235,889 | 0.10 | 69,255 | 119,139 | 277,020 | -88,626 | 692,550 | -504,156 |
| combined | 0.20 | 2770.20 | 235.80 | 209.40 | 269.60 | 0.10 | 373,790 | 329,034 | 428,566 | 0.20 | 138,510 | 235,280 | 554,040 | -180,250 | 1,385,100 | -1,011,310 |
| combined | 0.30 | 4155.30 | 352.00 | 322.20 | 400.10 | 0.10 | 559,542 | 521,292 | 635,890 | 0.30 | 207,765 | 351,777 | 831,060 | -271,518 | 2,077,650 | -1,518,108 |
| equal_share | 0.00 | 138.50 | 10.30 | 5.00 | 16.80 | 0.00 | 14,421 | 6270.60 | 24,202 | 0.00 | 6925.50 | 7495.30 | 27,702 | -13,281 | 69,255 | -54,834 |
| equal_share | 0.00 | 277.00 | 22.40 | 13.70 | 33.60 | 0.00 | 29,721 | 16,601 | 47,235 | 0.00 | 13,851 | 15,870 | 55,404 | -25,683 | 138,510 | -108,789 |
| equal_share | 0.00 | 692.60 | 59.00 | 44.70 | 74.40 | 0.00 | 77,717 | 54,877 | 102,798 | 0.00 | 34,628 | 43,089 | 138,510 | -60,793 | 346,275 | -268,558 |
| equal_share | 0.10 | 1385.10 | 118.00 | 97.20 | 140.30 | 0.00 | 154,882 | 120,436 | 188,255 | 0.10 | 69,255 | 85,627 | 277,020 | -122,138 | 692,550 | -537,668 |
| equal_share | 0.20 | 2770.20 | 234.00 | 210.00 | 264.30 | 0.10 | 308,225 | 277,020 | 360,462 | 0.20 | 138,510 | 169,715 | 554,040 | -245,815 | 1,385,100 | -1,076,875 |
| equal_share | 0.30 | 4155.30 | 350.50 | 322.40 | 385.00 | 0.10 | 462,374 | 422,513 | 514,728 | 0.30 | 207,765 | 254,608 | 831,060 | -368,686 | 2,077,650 | -1,615,276 |
| equity_weighted | 0.00 | 138.50 | 10.60 | 5.40 | 17.30 | 0.00 | 18,633 | 8456.90 | 32,379 | 0.00 | 6925.50 | 11,708 | 27,702 | -9068.70 | 69,255 | -50,622 |
| equity_weighted | 0.00 | 277.00 | 22.50 | 14.90 | 33.10 | 0.00 | 38,147 | 21,709 | 60,228 | 0.00 | 13,851 | 24,296 | 55,404 | -17,257 | 138,510 | -100,363 |
| equity_weighted | 0.00 | 692.60 | 58.60 | 44.60 | 73.30 | 0.00 | 99,282 | 73,647 | 123,968 | 0.00 | 34,628 | 64,655 | 138,510 | -39,228 | 346,275 | -246,992 |
| equity_weighted | 0.10 | 1385.10 | 119.90 | 105.40 | 143.60 | 0.10 | 202,246 | 172,156 | 246,078 | 0.10 | 69,255 | 132,991 | 277,020 | -74,774 | 692,550 | -490,304 |
| equity_weighted | 0.20 | 2770.20 | 234.40 | 213.10 | 265.80 | 0.10 | 395,522 | 351,264 | 447,844 | 0.20 | 138,510 | 257,012 | 554,040 | -158,518 | 1,385,100 | -989,578 |
| equity_weighted | 0.30 | 4155.30 | 351.80 | 321.70 | 391.70 | 0.20 | 592,889 | 544,638 | 655,777 | 0.20 | 207,765 | 385,124 | 831,060 | -238,171 | 2,077,650 | -1,484,761 |
| risk_weighted | 0.00 | 138.50 | 10.40 | 4.70 | 17.60 | 0.00 | 16,170 | 7694.30 | 27,632 | 0.00 | 6925.50 | 9244.10 | 27,702 | -11,532 | 69,255 | -53,085 |
| risk_weighted | 0.00 | 277.00 | 21.60 | 13.00 | 31.80 | 0.00 | 32,579 | 17,876 | 49,605 | 0.00 | 13,851 | 18,728 | 55,404 | -22,825 | 138,510 | -105,931 |
| risk_weighted | 0.00 | 692.60 | 58.10 | 39.40 | 72.60 | 0.00 | 87,544 | 56,528 | 116,115 | 0.00 | 34,628 | 52,916 | 138,510 | -50,966 | 346,275 | -258,731 |
| risk_weighted | 0.10 | 1385.10 | 116.60 | 96.70 | 141.60 | 0.00 | 173,640 | 140,893 | 216,039 | 0.10 | 69,255 | 104,385 | 277,020 | -103,380 | 692,550 | -518,910 |
| risk_weighted | 0.20 | 2770.20 | 234.90 | 210.80 | 266.30 | 0.10 | 350,638 | 312,456 | 407,053 | 0.20 | 138,510 | 212,128 | 554,040 | -203,402 | 1,385,100 | -1,034,462 |
| risk_weighted | 0.30 | 4155.30 | 352.80 | 323.70 | 392.60 | 0.10 | 526,635 | 477,380 | 588,988 | 0.30 | 207,765 | 318,870 | 831,060 | -304,425 | 2,077,650 | -1,551,015 |

**C. Linking audit to repair (EXP-35, random forest, 13 cities; audit fraction 10%)**

| arm | label | needs_audit | dropout_mean_pct | recovery_mean_pct | recovery_median_pct | cities_recovery_gt_50 | mean_audit_cost_rmb_50 | mean_audit_cost_rmb_200 | mean_audit_cost_rmb_500 | recovery_pct_per_10k_rmb_200 |
|---|---|---|---|---|---|---|---|---|---|---|
| correct | audit + re-measure correction | 1 | 35.02 | 19.73 | 20.55 | 0 | 5319.20 | 21,277 | 53,192 | 9.27 |
| downweight | audit + down-weight flagged | 1 | 38.92 | 11.86 | 12.86 | 0 | 5319.20 | 21,277 | 53,192 | 5.57 |
| drop | audit + drop flagged | 1 | 35.47 | 19.29 | 19.94 | 0 | 5319.20 | 21,277 | 53,192 | 9.07 |
| none | no repair (contaminated baseline) | 0 | 43.59 | 0.00 | 0.00 | 0 | 0.00 | 0.00 | 0.00 | nan |
| trimmed | trimmed retraining (no audit) | 0 | 39.72 | 7.75 | 10.04 | 0 | 0.00 | 0.00 | 0.00 | nan |
### Table S34

**EXP-39 Tier-1 evidence audit of the frame, 18 compliance base records.** Source-verbatim fields only: `enforcement_trigger` (verbatim string; coded by a mechanical keyword rule) and `repeat_offense`. Records: RED-CRT-001, RED-CRT-002, RED-CRT-003, RED-CRT-004, RED-CRT-005, RED-CRT-006, RED-CRT-007, RED-CRT-008, RED-CRT-009, RED-REG-001, RED-REG-002, RED-REG-003, RED-REG-004, RED-REG-005, RED-REG-006, RED-REG-007, RED-REG-008, RED-REG-009. Trigger coding counts: external signal 7, inspection or campaign 8, case selection or other 3 of 18. Repeat offence: yes 3, no 4, unknown 11 of 18. The expansion layer (13 cases) carries no structured trigger or repeat field.

| record_id | source_type | enforcement_trigger | trigger_class | repeat_offense | has_sentence_outcome | asset_type |
|---|---|---|---|---|---|---|
| RED-CRT-001 | court | 数据异常+飞行检查 | external_signal | unknown | True | environmental_monitoring |
| RED-CRT-002 | procuratorate | 检察办案 | case_selection_or_other | unknown | True | environmental_monitoring |
| RED-CRT-003 | court | 巡检/数据异常 | external_signal | no | True | environmental_monitoring |
| RED-CRT-004 | court | 重污染天气应急管控核查 | inspection_or_campaign | no | True | environmental_monitoring |
| RED-CRT-005 | court | 检查 | inspection_or_campaign | no | True | environmental_monitoring |
| RED-CRT-006 | court | 专家逐份核查/专项行动 | inspection_or_campaign | unknown | True | environmental_monitoring |
| RED-CRT-007 | court | 生态环境部帮扶组检查发现线索 | inspection_or_campaign | yes | True | environmental_monitoring |
| RED-CRT-008 | court | 最高法典型案例 | case_selection_or_other | yes | True | environmental_monitoring |
| RED-CRT-009 | court | 比对测试发现数据失真 | external_signal | no | True | environmental_monitoring |
| RED-REG-001 | regulator | 专项监督帮扶 | inspection_or_campaign | unknown | True | environmental_monitoring |
| RED-REG-002 | regulator | 监控视频时间不符 | external_signal | unknown | True | environmental_monitoring |
| RED-REG-003 | regulator | 行政处罚信息梳理 | case_selection_or_other | yes | True | environmental_monitoring |
| RED-REG-004 | regulator | 线上筛查CALID异常数据 | external_signal | unknown | True | environmental_monitoring |
| RED-REG-005 | regulator | 检查 | inspection_or_campaign | unknown | True | environmental_monitoring |
| RED-REG-006 | regulator | 现场检查 | inspection_or_campaign | unknown | True | environmental_monitoring |
| RED-REG-007 | regulator | 数据核查 | external_signal | unknown | True | environmental_monitoring |
| RED-REG-008 | regulator | 现场检查+仪器使用记录比对 | external_signal | unknown | True | environmental_monitoring |
| RED-REG-009 | regulator | 专班现场核查 | inspection_or_campaign | unknown | True | environmental_monitoring |
### Table S35

**EXP-39 crime-script stages: verbatim quotes, source document and URL (three cases; 20 excerpts, each verified as an exact substring of the stored evidence packet).**

| record_id | case_label | stage | doc | url | quote | verified_substring |
|---|---|---|---|---|---|---|
| RED-REG-004 | Shenzhen Longgang (vehicle-emission certificate, scale market) | service_and_technical_execution | regulator__gd_2026_batch3 | https://gdee.gd.gov.cn/gkmlpt/content/4/4974/post_4974981.html | 在2023年2月至2024年11月期间出具的机动车检验报告中，存在近两千份不同品牌、型号机动车OBD控制单元CALID代码相同 | True |
| RED-REG-004 | Shenzhen Longgang (vehicle-emission certificate, scale market) | payment | regulator__gd_2026_batch3 | https://gdee.gd.gov.cn/gkmlpt/content/4/4974/post_4974981.html | 近两千份检验（测）报告收费金额为34万余元 | True |
| RED-REG-004 | Shenzhen Longgang (vehicle-emission certificate, scale market) | external_discovery | regulator__gd_2026_batch3 | https://gdee.gd.gov.cn/gkmlpt/content/4/4974/post_4974981.html | 本案坚持“线上筛查+线下核验”，以CALID“网红码”、异车同码等异常数据比对锁定机构与车辆范围 | True |
| RED-REG-004 | Shenzhen Longgang (vehicle-emission certificate, scale market) | outcome_referral | regulator__gd_2026_batch3 | https://gdee.gd.gov.cn/gkmlpt/content/4/4974/post_4974981.html | 龙岗管理局已将问题线索移交至公安机关，公安机关已受理并依法立案侦查 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | demand_and_acceptance | court__xdkb_nanjing_case | http://www.xdkb.net/p1/js/j9vvd/525329.html | 曹某平要求业务“能收尽收”，全然不顾公司的业务承接能力和采样人手数量 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | sampling | court__jschina_nanjing_case | https://zgjssw.jschina.com.cn/yaowen/202503/t20250323_8469284.shtml | 无组织废气检测曾长期在办公地点“空抽”采样 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | analysis | court__jschina_nanjing_case | https://zgjssw.jschina.com.cn/yaowen/202503/t20250323_8469284.shtml | 在没有样品的情况下，自己就被授意直接写分析报告，根据合格的结果倒推，再伪造填写数据 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | sign_off | court__jschina_nanjing_case | https://zgjssw.jschina.com.cn/yaowen/202503/t20250323_8469284.shtml | 伪造的采样记录需要其他部门人员在采样员处签字，在遭到拒绝后公司副总经理钱某就会出面协调，动员大家配合签字 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | payment | court__xdkb_nanjing_case | http://www.xdkb.net/p1/js/j9vvd/525329.html | 检测总费用合计1579003元 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | concealment | court__xdkb_nanjing_case | http://www.xdkb.net/p1/js/j9vvd/525329.html | 通过解散工作群、删除采样聊天记录等手段试图遮掩违法行为 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | repeat_offending | court__xdkb_nanjing_case | http://www.xdkb.net/p1/js/j9vvd/525329.html | 早在2021年11月、2022年9月，该公司就因提供虚假证明文件，先后两次被当地生态环境部门予以行政处罚 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | external_discovery | court__xdkb_nanjing_case | http://www.xdkb.net/p1/js/j9vvd/525329.html | 2023年7月，生态环境部在检查中发现该公司存在其他提供虚假检测报告的情况，遂将线索移交当地生态环境局 | True |
| RED-CRT-007 | Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending) | outcome | court__xdkb_nanjing_case | http://www.xdkb.net/p1/js/j9vvd/525329.html | 玄武法院作出一审判决：曹某平、钱某、郑某生犯提供虚假证明文件罪，分别被判处2年3个月至1年6个月不等刑期 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | demand_inside_government | court__people_linfen_2018 | http://env.people.com.cn/n1/2018/0806/c1010-30211707.html | 临汾市环保局原局长张文清授意局办公室主任张烨和监测站聘用人员张永鹏，组织指使许冬等人故意实施破坏环境空气自动监测数据行为 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | recruitment_payment | court__mee_linfen_2018_tongbao | https://www.mee.gov.cn/xxgk2018/xxgk/xxgk06/201808/t20180830_629831.html | 张永鹏以每人每月3000元拉拢李皇涛、景国柱、陆钟山、许冬等11人参与 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | technical_execution | court__people_linfen_2018 | http://env.people.com.cn/n1/2018/0806/c1010-30211707.html | 通过堵塞采样头、向监测设备洒水等方式，对全市6个国控空气自动监测站实施干扰近百次，导致监测数据严重失真达53次 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | insider_in_operator | court__mee_linfen_2018_tongbao | https://www.mee.gov.cn/xxgk2018/xxgk/xxgk06/201808/t20180830_629831.html | 先河公司驻临汾运维人员崔勇勇、张安分别收取好处费1000、2000元,为张永鹏等人作案通风报信，提供便利 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | prior_warning | court__people_linfen_2018 | http://env.people.com.cn/n1/2018/0806/c1010-30211707.html | 2017年1月19日，临汾市政府因大气环境质量持续恶化、二氧化硫浓度长时间“爆表”问题被原环境保护部约谈 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | external_discovery | court__people_linfen_2018 | http://env.people.com.cn/n1/2018/0806/c1010-30211707.html | 2018年3月底生态环境部组织检查发现，临汾市6个国控空气自动监测站部分监测数据异常，采样系统受到人为干扰 | True |
| RED-CRT-001 | Linfen (contrast: public demand, insider interference with national monitoring stations) | outcome | court__mee_linfen_2018_tongbao | https://www.mee.gov.cn/xxgk2018/xxgk/xxgk06/201808/t20180830_629831.html | 以“破坏计算机信息系统罪”对涉案16人作出判决:判处张文清有期徒刑两年 | True |
### Table S36

**EXP-40 disclosure of five non-China compliance-falsification cases (stored snapshots only; each coded field verified by a string in the snapshot).** Unit price of the falsified record disclosed or computable: 0 of 5. China comparison: 10 unit-price points from 10 of 31 compliance records (5 fee layer, 5 proceeds layer).

| case | jurisdiction | year | document | quantity_text | amount_text | unit_price_of_record_disclosed | procedural_status |
|---|---|---|---|---|---|---|---|
| VW (US, 2017) | United States | 2017 | EPA news release | ~590,000 diesel vehicles in the US | US$2.8 bn criminal penalty; US$4.3 bn criminal and civil in total | not disclosed / not computable (penalty, not a payment for a record) | convicted (pleaded guilty to three criminal felony counts) |
| Cummins (US, 2024) | United States | 2024 | EPA news release | more than 630,000 model-year 2013-2019 trucks with defeat software | US$1.675 bn civil penalty; >US$325 m remedies | not disclosed / not computable (penalty, not a payment for a record) | proposed settlement for alleged violations (no admission reported) |
| Switzerland SK.2025.9 (2025) | Switzerland | 2025 | Federal Criminal Court judgment | — | CHF 2'119'760 invoiced to importers; CO2 sanctions avoided in the millions (over CHF 9 m) | not disclosed / not computable (no quantity; amount is invoiced fees/sanctions avoided) | convicted (judgment SK.2025.9) |
| Bulgaria, EPPO investigation (2023) | Bulgaria / EU | 2023 | prosecutor statement via OCCRP | — | qualitative: millions of euros | not disclosed / not computable | alleged (investigation; no finding) |
| Italy, Ilva/Taranto (2025) | Italy | 2025 | investigative reporting (preliminary file) | 5,525,253 t CO2 declared vs 4,703,125 t in the EU registry | qualitative: centinaia di milioni | not disclosed / not computable | alleged (preliminary investigation) |
### Table S37

**EXP-38 legitimate-fee comparator (one product: vehicle emission certificate; official schedule 连价费〔2015〕46 号, Lianyungang, 2015-05-07; PDF sha256 88a91e967bf1c10514fe5a703fb3731c6224f53643b231646630b11099926982).** Caveats: different province (Jiangsu vs Guangdong) and decade (2015 schedule vs 2023-24 conduct); vehicle inspection fees were liberalised from government pricing in many provinces after 2019; current Shenzhen fees are not verified here; the recorded fee is what a testing company charged for a false report and may bundle services; this comparator covers ONE of five price-layer points (vehicle-emission certificate); no legitimate-fee comparator exists for monitoring reports (the main product): EXP-37 found only per-indicator/per-person/per-vehicle components, not per-report prices; therefore no illicit premium or 'markup' is estimated; the official cap gives an indicative lower bound on the ratio for this product only

| product | recorded_base_RMB | recorded_low | recorded_high | schedule | cap_steady_state | cap_dual_idle | cap_idle_gas | cap_idle_diesel | ratio_steady | ratio_dual | ratio_idle_gas | ratio_idle_diesel |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| vehicle emission inspection certificate (per vehicle-test) | 170 | 161.9 | 178.95 | 连价费〔2015〕46 号 (2015-05-07) | 60 | 20 | 8 | 12 | 2.83 | 8.5 | 21.25 | 14.17 |
### Table S38

**EXP-28 threshold inversion: smallest shift δ at which the directional-minus-random contrast is positive, per city and model class (in-sample sweep; contrast averaged over the four rates for `dstar_any_rate`, and at rate 10% for `dstar_rate10`; NaN = never positive).**

| city | model | dstar_any_rate | dstar_rate10 | contrast_delta0.5 | contrast_delta1.0 | contrast_delta2.0 | contrast_delta3.0 |
|---|---|---|---|---|---|---|---|
| athens | gbm | nan | nan | 0 | 0 | 0 | 0 |
| athens | rf | nan | nan | 0 | 0 | 0 | 0 |
| athens | ridge | nan | nan | 0 | 0 | 0 | 0 |
| beijing | gbm | 0.5 | 0.5 | 32 | 42.67 | 50.17 | 45.83 |
| beijing | rf | 0.5 | 0.5 | 28.26 | 42.05 | 48.79 | 46.89 |
| beijing | ridge | 1 | 1.5 | 0 | 8.33 | 33.33 | 58.33 |
| berlin | gbm | 0.5 | 0.5 | 5.21 | 13.38 | 26.72 | 34.41 |
| berlin | rf | 0.5 | 0.5 | 8.57 | 15.3 | 29.53 | 35 |
| berlin | ridge | 0.5 | 0.5 | 0.43 | 1.09 | 2.36 | 6.55 |
| delhi | gbm | nan | nan | 0 | 0 | 0 | 0 |
| delhi | rf | 0.5 | 0.5 | 51.67 | 63.33 | 63.33 | 61.67 |
| delhi | ridge | 0.5 | 0.5 | 20 | 38.04 | 56.94 | 61.98 |
| nanjing | gbm | 0.5 | 0.5 | 4.31 | 10.6 | 26.86 | 35.6 |
| nanjing | rf | 0.5 | 0.5 | 5.62 | 11.77 | 23.53 | 31.9 |
| nanjing | ridge | 0.5 | 0.5 | 3.09 | 5.04 | 8.56 | 13.67 |
| phoenix | gbm | 0.5 | 0.5 | 7.82 | 20.12 | 35.97 | 44.1 |
| phoenix | rf | 0.5 | 0.5 | 11.64 | 20.4 | 34.37 | 41.85 |
| phoenix | ridge | 0.5 | 0.5 | 2.95 | 4.92 | 13.48 | 21.99 |
| shanghai | gbm | 0.5 | 0.5 | 18.55 | 36.45 | 49.4 | 52.81 |
| shanghai | rf | 0.5 | 0.5 | 17.02 | 28.59 | 40.5 | 45.07 |
| shanghai | ridge | 0.5 | 0.5 | 4.44 | 8.66 | 18.73 | 28.59 |
| singapore | gbm | 0.5 | 0.5 | 9.52 | 10.48 | 25.12 | 31.67 |
| singapore | rf | 0.5 | 0.5 | 8.19 | 8.19 | 23.61 | 28.89 |
| singapore | ridge | 0.5 | 0.5 | 14.58 | 20.25 | 30.17 | 34 |

## Supplementary Data

- `Data_S1_unit_price_points.csv` — Unit-price points (fee layer and proceeds layer; 10 records).
- `Data_S2_exp28_city_summary.csv` — 13-city typology summary (EXP-28).
- `Data_S3_exp34_mapping_summary.csv` — Facility-to-grid mapping scenarios (EXP-34).
- `Data_S4_exp29_mo_overall.csv` — Multi-objective priority rules (EXP-29).
- `Data_S5_exp36_quintile_summary.csv` — Population-quintile predicted-heat changes (EXP-36).
- `Data_S6_exp35_repair_summary.csv` — Detection and repair by city and model (EXP-35).
- `Data_S7_exp30_allocation_summary.csv` — Cross-city audit budget allocation (EXP-30).
- `Data_S8_exp39_node_audit.csv` — Tier-1 evidence audit of the frame (EXP-39).
- `Data_S9_exp39_crime_script.csv` — Crime-script verbatim quotes with source URLs (EXP-39).
- `Data_S10_exp28_threshold_table.csv` — Threshold inversion of the shift sweep.
