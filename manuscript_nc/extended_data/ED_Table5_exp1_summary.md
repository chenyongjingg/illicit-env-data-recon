# Extended Data Table 5 | EXP-1 and EXP-2: contamination experiment results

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
