# Extended Data Table 32 | EXP-35: detection, repair and recovery (out-of-fold; rate 10%, delta 2.0 C, 30 draws)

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
