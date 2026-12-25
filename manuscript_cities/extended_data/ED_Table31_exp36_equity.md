# Extended Data Table 31 | EXP-36: multi-dimensional equity outcomes (predicted heat in kelvin; population-weighted)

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
