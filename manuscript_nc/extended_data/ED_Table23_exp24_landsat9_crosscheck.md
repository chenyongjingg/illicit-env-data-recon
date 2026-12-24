# Extended Data Table 23 | EXP-24: Landsat 9 same-path, same-season cross-validation of the Nanjing 1-km grid

Two Landsat 9 Collection 2 Level-2 scenes from the same WRS-2 path/row as the Landsat 8 Nanjing scene (120/038) were read from the Microsoft Planetary Computer STAC API, decoded and reprojected with the archive's rules (average resampling; ST_B10 DN x 0.00341802 + 149.0 - 273.15; SR DN x 2.75e-5 - 0.2; QA_PIXEL bits 0-4). Agreement is computed over the Nanjing cells kept by the same cloud rule (cloud fraction <= 0.10). The Landsat 8 reference scene is LC08_L2SP_120038_20210801_02_T1 (1 August 2021). The Landsat 9 dates are one year later; absolute level offsets therefore mix sensor and weather/season, whereas the cell-level spatial pattern is the quantity the simulations rank on.

| scene | scene_datetime | cloud_cover_pct | n_cells | n_cells_cloud_le_010 | n_valid | alignment_max_dx_m | alignment_max_dy_m | lst_pearson_r | lst_spearman_rho | lst_mean_diff_l9_minus_l8_c | lst_sd_diff_c | lst_mae_c | ndvi_pearson_r | l8_mean_lst_c | l9_mean_lst_c |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LC09_L2SP_120038_20220812_02_T1 | 2022-08-12 | 10.250 | 727 | 724 | 724 | 0.000 | 0.000 | 0.880 | 0.867 | 9.178 | 1.709 | 9.178 | 0.918 | 40.814 | 49.992 |
| LC09_L2SP_120038_20220711_02_T1 | 2022-07-11 | 4.180 | 727 | 433 | 433 | 0.000 | 0.000 | 0.889 | 0.903 | 3.664 | 1.713 | 3.695 | 0.923 | 40.562 | 44.226 |
