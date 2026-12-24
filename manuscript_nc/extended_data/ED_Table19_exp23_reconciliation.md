# Extended Data Table 19 | EXP-23: reconciliation of allocation rules with EXP-1 draws, and paired audit-strategy comparisons

## A. Allocation rules with EXP-1 contamination draws (delta = 2 C, 10% contamination; directional arm)

| top_frac | rule | budget_mean | budget_lo | budget_hi | popdrop | dropout |
|---|---|---|---|---|---|---|
| 0.1 | population | 1906.3 | 162.8 | 5006.1 | 2925.4 | 61.8 |
| 0.1 | uniform | 1423.8 | 144.9 | 3055.6 | 2925.4 | 61.8 |
| 0.1 | vulnerability | 1618.4 | 200.7 | 3480.2 | 2925.4 | 61.8 |
| 0.1 | population | 1575.4 | 77.8 | 4717.2 | 5319.8 | 47.6 |
| 0.1 | uniform | 1276.6 | 72.5 | 3562.5 | 5319.8 | 47.6 |
| 0.1 | vulnerability | 1407.9 | 89.9 | 4104.2 | 5319.8 | 47.6 |
| 0.2 | population | 1649.5 | -35.0 | 3774.4 | 7731.8 | 43.9 |
| 0.2 | uniform | 1143.3 | 275.9 | 3331.5 | 7731.8 | 43.9 |
| 0.2 | vulnerability | 1283.5 | 227.7 | 3690.1 | 7731.8 | 43.9 |

## B. Paired audit-strategy contrasts vs random audit (same coverage; 90 city x draw units; bootstrap CI; sign-test p with BH q)

| mode | audit_frac | strategy | n_units | mean_diff | ci_lo | ci_hi | frac_units_positive | sign_p | bh_q |
|---|---|---|---|---|---|---|---|---|---|
| independent | 0.050 | residual | 90 | 0.119 | 0.112 | 0.127 | 1.000 | 0.000 | 0.000 |
| independent | 0.050 | uncertainty | 90 | -0.005 | -0.010 | 0.000 | 0.344 | 0.004 | 0.006 |
| independent | 0.050 | local_moran | 90 | -0.001 | -0.006 | 0.003 | 0.411 | 0.113 | 0.113 |
| independent | 0.050 | combined | 90 | 0.062 | 0.055 | 0.068 | 0.967 | 0.000 | 0.000 |
| independent | 0.100 | residual | 90 | 0.239 | 0.228 | 0.247 | 1.000 | 0.000 | 0.000 |
| independent | 0.100 | uncertainty | 90 | 0.028 | 0.017 | 0.038 | 0.667 | 0.002 | 0.003 |
| independent | 0.100 | local_moran | 90 | 0.019 | 0.010 | 0.027 | 0.656 | 0.004 | 0.004 |
| independent | 0.100 | combined | 90 | 0.114 | 0.105 | 0.123 | 0.989 | 0.000 | 0.000 |
| independent | 0.200 | residual | 90 | 0.351 | 0.337 | 0.364 | 1.000 | 0.000 | 0.000 |
| independent | 0.200 | uncertainty | 90 | 0.105 | 0.085 | 0.124 | 0.856 | 0.000 | 0.000 |
| independent | 0.200 | local_moran | 90 | 0.021 | 0.011 | 0.032 | 0.600 | 0.073 | 0.073 |
| independent | 0.200 | combined | 90 | 0.158 | 0.144 | 0.171 | 0.967 | 0.000 | 0.000 |
| clustered | 0.050 | residual | 90 | 0.075 | 0.067 | 0.084 | 0.956 | 0.000 | 0.000 |
| clustered | 0.050 | uncertainty | 90 | 0.005 | -0.002 | 0.011 | 0.422 | 0.170 | 0.170 |
| clustered | 0.050 | local_moran | 90 | 0.010 | 0.004 | 0.017 | 0.611 | 0.045 | 0.059 |
| clustered | 0.050 | combined | 90 | 0.070 | 0.060 | 0.079 | 0.933 | 0.000 | 0.000 |
| clustered | 0.100 | residual | 90 | 0.150 | 0.140 | 0.161 | 1.000 | 0.000 | 0.000 |
| clustered | 0.100 | uncertainty | 90 | 0.029 | 0.018 | 0.041 | 0.633 | 0.015 | 0.015 |
| clustered | 0.100 | local_moran | 90 | 0.036 | 0.025 | 0.046 | 0.756 | 0.000 | 0.000 |
| clustered | 0.100 | combined | 90 | 0.135 | 0.123 | 0.146 | 0.989 | 0.000 | 0.000 |
| clustered | 0.200 | residual | 90 | 0.221 | 0.208 | 0.234 | 1.000 | 0.000 | 0.000 |
| clustered | 0.200 | uncertainty | 90 | 0.070 | 0.051 | 0.090 | 0.711 | 0.000 | 0.000 |
| clustered | 0.200 | local_moran | 90 | 0.051 | 0.038 | 0.065 | 0.778 | 0.000 | 0.000 |
| clustered | 0.200 | combined | 90 | 0.198 | 0.185 | 0.211 | 1.000 | 0.000 | 0.000 |
