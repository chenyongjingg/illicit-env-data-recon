# Extended Data Table 28 | EXP-28: the 13-city sample, clean-list vulnerable coverage and out-of-fold contamination contrast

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
