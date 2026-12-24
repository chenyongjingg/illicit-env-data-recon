# Extended Data Table 9 | EXP-6: spatial robustness (10% contamination, 30 draws)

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
