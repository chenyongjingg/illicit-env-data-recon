# Extended Data Table 6 | EXP-8: detection and risk-based audit (Nanjing, Beijing, Shanghai; 30 draws each, 10% contamination)

## A. Audit strategies at equal coverage (directional arm): detection rate (TPR), PPV and audits per poisoned cell caught

| strategy | audit_frac | TPR | FPR_per_audit | PPV | audits_per_caught |
|---|---|---|---|---|---|
| combined | 0.010 | 0.017 | 0.000 | 1.000 | 5.812 |
| combined | 0.050 | 0.107 | 0.001 | 0.997 | 4.640 |
| combined | 0.100 | 0.204 | 0.001 | 0.996 | 4.907 |
| combined | 0.200 | 0.327 | 0.001 | 0.993 | 6.104 |
| combined | 0.300 | 0.423 | 0.001 | 0.991 | 7.087 |
| local_moran | 0.010 | 0.003 | 0.000 | 1.000 | 38.276 |
| local_moran | 0.050 | 0.041 | 0.001 | 0.991 | 12.171 |
| local_moran | 0.100 | 0.098 | 0.001 | 0.991 | 10.155 |
| local_moran | 0.200 | 0.190 | 0.001 | 0.993 | 10.472 |
| local_moran | 0.300 | 0.264 | 0.001 | 0.992 | 11.344 |
| random | 0.010 | 0.008 | 0.002 | 0.977 | 12.907 |
| random | 0.050 | 0.039 | 0.001 | 0.982 | 12.671 |
| random | 0.100 | 0.080 | 0.001 | 0.986 | 12.436 |
| random | 0.200 | 0.170 | 0.002 | 0.982 | 11.752 |
| random | 0.300 | 0.254 | 0.001 | 0.985 | 11.777 |
| residual | 0.010 | 0.020 | 0.001 | 0.996 | 4.890 |
| residual | 0.050 | 0.165 | 0.001 | 0.998 | 3.026 |
| residual | 0.100 | 0.329 | 0.001 | 0.998 | 3.042 |
| residual | 0.200 | 0.522 | 0.001 | 0.996 | 3.819 |
| residual | 0.300 | 0.628 | 0.001 | 0.994 | 4.769 |
| uncertainty | 0.010 | 0.005 | 0.001 | 0.982 | 20.556 |
| uncertainty | 0.050 | 0.038 | 0.002 | 0.979 | 13.214 |
| uncertainty | 0.100 | 0.120 | 0.001 | 0.988 | 8.300 |
| uncertainty | 0.200 | 0.292 | 0.001 | 0.992 | 6.837 |
| uncertainty | 0.300 | 0.440 | 0.001 | 0.992 | 6.803 |

## B. Random contamination arm (same strategies)

| strategy | audit_frac | TPR | PPV | audits_per_caught |
|---|---|---|---|---|
| combined | 0.010 | 0.033 | 1.000 | 2.984 |
| combined | 0.050 | 0.163 | 0.998 | 3.051 |
| combined | 0.100 | 0.270 | 0.998 | 3.699 |
| combined | 0.200 | 0.365 | 0.994 | 5.465 |
| combined | 0.300 | 0.450 | 0.992 | 6.657 |
| local_moran | 0.010 | 0.013 | 0.993 | 7.450 |
| local_moran | 0.050 | 0.066 | 0.996 | 7.520 |
| local_moran | 0.100 | 0.135 | 0.995 | 7.430 |
| local_moran | 0.200 | 0.226 | 0.994 | 8.813 |
| local_moran | 0.300 | 0.292 | 0.992 | 10.246 |
| random | 0.010 | 0.009 | 0.980 | 11.443 |
| random | 0.050 | 0.045 | 0.986 | 11.078 |
| random | 0.100 | 0.089 | 0.988 | 11.254 |
| random | 0.200 | 0.171 | 0.983 | 11.654 |
| random | 0.300 | 0.259 | 0.985 | 11.561 |
| residual | 0.010 | 0.042 | 1.000 | 2.377 |
| residual | 0.050 | 0.262 | 1.000 | 1.901 |
| residual | 0.100 | 0.506 | 0.999 | 1.976 |
| residual | 0.200 | 0.702 | 0.998 | 2.840 |
| residual | 0.300 | 0.762 | 0.996 | 3.931 |
| uncertainty | 0.010 | 0.008 | 0.989 | 12.759 |
| uncertainty | 0.050 | 0.041 | 0.987 | 12.306 |
| uncertainty | 0.100 | 0.084 | 0.986 | 11.840 |
| uncertainty | 0.200 | 0.174 | 0.988 | 11.461 |
| uncertainty | 0.300 | 0.251 | 0.987 | 11.916 |

## C. Residual screen: ROC AUC for identifying poisoned cells (3 cities, 5-fold CV RF residuals)

| arm | rate_pct | auc_mean | auc_lo | auc_hi | tpr5 | tpr10 |
|---|---|---|---|---|---|---|
| directional | 5 | 0.872 | 0.773 | 0.925 | 0.468 | 0.663 |
| directional | 10 | 0.807 | 0.744 | 0.850 | 0.291 | 0.498 |
| directional | 20 | 0.570 | 0.508 | 0.628 | 0.057 | 0.135 |
| random | 5 | 0.903 | 0.800 | 0.955 | 0.575 | 0.757 |
| random | 10 | 0.902 | 0.816 | 0.948 | 0.579 | 0.757 |
| random | 20 | 0.897 | 0.831 | 0.940 | 0.579 | 0.751 |
