# Extended Data Table 18 | EXP-22: dose-matched controls (in-sample, 300 trees, delta = 2 C)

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
