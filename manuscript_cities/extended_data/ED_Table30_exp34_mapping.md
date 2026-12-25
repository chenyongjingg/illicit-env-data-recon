# Extended Data Table 30 | EXP-34: facility-to-grid mapping scenarios (OpenStreetMap industrial and facility sites)

Each scenario maps a facility's record to grid cells through a kernel (point = containing cell; buffers 1, 2, 5 km; population- or built-up-weighted diffusion with lambda = 2 km, cut-off 15 km; uniform random mapping as null). A falsifier targets facilities whose kernel mass on vulnerable cells is high; each sampled facility poisons one cell drawn from its kernel until m = round(0.10 n) distinct cells are poisoned or the process stalls. Rate 10%, delta 2.0 C, out-of-fold, 30 draws; main scenario = 2-km buffer. Facilities: OpenStreetMap via Overpass API, 196-4,279 sites per city, retrieved 25 December 2026.

**A. Scenario summary**

| scenario | model | n_configs | dropout_median | dropout_min | dropout_max | achieved_dose_median | target_dose | dose_vuln_share_median | ratio_to_direct_median | direct_drop_median | random_drop_median | configs_above_random | bias_median | budget_shift_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| buffer_1km | rf | 13 | 34.82 | 0.00 | 73.91 | 122.00 | 74 | 0.65 | 0.78 | 39.91 | 10.95 | 12 | -0.58 | 205.88 |
| buffer_1km | ridge | 13 | 12.76 | 0.00 | 58.37 | 122.00 | 74 | 0.65 | 0.69 | 19.26 | 2.14 | 12 | -0.41 | 245.75 |
| buffer_2km | rf | 13 | 26.20 | 0.00 | 55.33 | 122.00 | 74 | 0.48 | 0.65 | 39.91 | 10.95 | 12 | -0.48 | 154.07 |
| buffer_2km | ridge | 13 | 10.59 | 0.00 | 52.48 | 122.00 | 74 | 0.48 | 0.60 | 19.26 | 2.14 | 12 | -0.37 | 215.20 |
| buffer_5km | rf | 13 | 17.75 | 0.00 | 50.71 | 122.00 | 74 | 0.37 | 0.48 | 39.91 | 10.95 | 11 | -0.38 | 159.89 |
| buffer_5km | ridge | 13 | 6.45 | 0.00 | 39.96 | 122.00 | 74 | 0.37 | 0.43 | 19.26 | 2.14 | 12 | -0.30 | 79.21 |
| built_diffusion | rf | 13 | 20.20 | 0.00 | 51.24 | 122.00 | 74 | 0.38 | 0.51 | 39.91 | 10.95 | 12 | -0.39 | 109.54 |
| built_diffusion | ridge | 13 | 5.48 | 0.00 | 48.22 | 122.00 | 74 | 0.38 | 0.49 | 19.26 | 2.14 | 12 | -0.34 | 35.10 |
| point | rf | 13 | 33.29 | 0.00 | 70.25 | 63.00 | 74 | 1.00 | 0.80 | 39.91 | 10.95 | 12 | -0.45 | 388.10 |
| point | ridge | 13 | 10.24 | 0.00 | 37.87 | 63.00 | 74 | 1.00 | 0.54 | 19.26 | 2.14 | 12 | -0.32 | 187.23 |
| pop_diffusion | rf | 13 | 26.21 | 0.00 | 57.96 | 122.00 | 74 | 0.50 | 0.64 | 39.91 | 10.95 | 12 | -0.46 | 443.59 |
| pop_diffusion | ridge | 13 | 13.04 | 0.00 | 50.55 | 122.00 | 74 | 0.50 | 0.67 | 19.26 | 2.14 | 12 | -0.37 | 272.66 |
| random_map | rf | 13 | 10.74 | 0.00 | 25.00 | 122.00 | 74 | 0.21 | 0.29 | 39.91 | 10.95 | 8 | -0.21 | 16.10 |
| random_map | ridge | 13 | 1.88 | 0.00 | 5.76 | 122.00 | 74 | 0.21 | 0.11 | 19.26 | 2.14 | 8 | -0.17 | -0.17 |

**B. Directional dropout (%) by city and scenario, random forest**

| city | buffer_1km | buffer_2km | buffer_5km | built_diffusion | point | pop_diffusion | random_map |
|---|---|---|---|---|---|---|---|
| athens | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| beijing | 73.90 | 55.30 | 50.70 | 51.20 | 70.30 | 58.00 | 21.10 |
| berlin | 31.70 | 21.70 | 17.70 | 20.20 | 49.70 | 24.10 | 13.80 |
| delhi | 43.30 | 36.70 | 33.30 | 41.70 | 43.30 | 31.70 | 25.00 |
| hangzhou | 34.80 | 26.20 | 12.60 | 15.30 | 48.90 | 21.30 | 10.10 |
| hefei | 27.20 | 21.70 | 13.70 | 15.70 | 33.30 | 28.10 | 10.70 |
| nanjing | 16.40 | 13.40 | 9.20 | 11.00 | 13.90 | 15.80 | 10.90 |
| phoenix | 14.20 | 8.90 | 8.10 | 8.00 | 16.10 | 11.10 | 8.50 |
| shanghai | 55.10 | 42.30 | 32.60 | 31.50 | 40.60 | 33.00 | 19.00 |
| singapore | 24.00 | 18.30 | 12.20 | 11.50 | 21.50 | 26.20 | 10.70 |
| wuhan | 38.30 | 28.30 | 20.60 | 26.80 | 25.10 | 26.30 | 8.10 |
| xian | 35.40 | 30.40 | 20.00 | 20.20 | 36.80 | 19.20 | 9.80 |
| zhengzhou | 48.10 | 50.30 | 36.10 | 38.30 | 33.10 | 51.70 | 19.10 |
