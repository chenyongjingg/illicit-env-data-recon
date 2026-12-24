# Extended Data Table 24 | EXP-19: majority-vote ensemble clean-ranking sensitivity (in-sample EXP-1 protocol, 10% contamination, delta = 2 C, 30 draws)

Reference list = cells in the top decile of predicted LST in at least two of three model classes (random forest, gradient boosting, ridge; 300 trees; seed 7); the same rule is applied to clean and contaminated fits; contamination index sets are identical to EXP-1 (det_seed key). Overall directional dropout 62.4% (95% CI 58.8-66.2) vs random 12.1% (10.5-13.8); contrast 50.3 pp (46.0-54.3); positive in 90 of 90 city-draw units; in-sample.

| city | arm | n_draws | dropout_mean | ci_lo | ci_hi | jaccard_mean |
|---|---|---|---|---|---|---|
| beijing | directional | 30 | 75.93 | 71.11 | 80.37 | 0.78 |
| beijing | random | 30 | 13.70 | 9.63 | 18.15 | 0.80 |
| nanjing | directional | 30 | 39.92 | 38.02 | 41.90 | 0.66 |
| nanjing | random | 30 | 10.24 | 8.81 | 11.59 | 0.84 |
| shanghai | directional | 30 | 71.36 | 69.32 | 73.39 | 0.53 |
| shanghai | random | 30 | 12.49 | 10.85 | 14.18 | 0.78 |
