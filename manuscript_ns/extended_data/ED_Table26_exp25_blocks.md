# Extended Data Table 26 | EXP-25: larger spatial blocks (10, 20 km) and training-test buffers (2.5-5 km); 10% contamination, delta = 2 C, 30 draws, 200-300 trees, 3 cities x 3 models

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
