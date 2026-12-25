# Extended Data Table 29 | EXP-29: multi-objective priority rules and spatial scale (500 m vs 1 km)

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