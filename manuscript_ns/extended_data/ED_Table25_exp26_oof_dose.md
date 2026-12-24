# Extended Data Table 25 | EXP-26: dose-matched controls under the out-of-fold protocol (EXP-21), 10% contamination, delta = 2 C, 30 draws, 200 trees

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
