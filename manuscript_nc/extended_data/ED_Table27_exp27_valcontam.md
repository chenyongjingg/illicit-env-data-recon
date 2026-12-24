# Extended Data Table 27 | EXP-27: validation-fold label contamination (exploratory; 5-fold random CV, 200 trees, 10% rate, delta = 2 C, 30 draws)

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
