# Extended Data Table 13 | EXP-12: LLM-coding robustness across four prompt variants (same model family)

| field | n_coders | A_B | A_B2 | A_D | B_B2 | B_D | B2_D | fleiss_kappa | mean_modal_agreement |
|---|---|---|---|---|---|---|---|---|---|
| asset_type | 4 | 0.961 | 0.923 | 0.921 | 0.883 | 0.960 | 0.922 | 0.928 | 0.969 |
| transaction_role | 4 | 0.623 | 0.516 | 0.428 | 0.490 | 0.454 | 0.650 | 0.523 | 0.869 |
| chain_tier | 4 | 0.449 | 0.652 | 0.543 | 0.498 | 0.405 | 0.688 | 0.529 | 0.844 |
| evidence_of_environmental_link | 4 | 0.740 | 0.880 | 0.772 | 0.795 | 0.684 | 0.881 | 0.793 | 0.956 |
| actors.type | 4 | 0.604 | 0.653 | 0.777 | 0.379 | 0.619 | 0.660 | 0.617 | 0.869 |
| cross_validation_status | 4 | 0.764 | 0.806 | 0.806 | 0.954 | 0.954 | 1.000 | 0.883 | 0.969 |
| mech.structural | 4 | 0.534 | 0.434 | 0.495 | 0.665 | 0.731 | 0.835 | 0.543 | 0.863 |
| mech.learning | 4 | 0.391 | 0.440 | 0.440 | 0.780 | 0.780 | 1.000 | 0.538 | 0.906 |
| mech.demand | 4 | 0.440 | 0.155 | 0.193 | 0.536 | 0.603 | 0.915 | 0.387 | 0.787 |
| mech.institutional | 4 | 0.362 | 0.338 | 0.158 | 0.644 | 0.409 | 0.442 | 0.305 | 0.781 |

Pairwise Cohen's kappa (linear-weighted for the four ordinal mechanism scores); Fleiss' kappa across four raters; mean modal agreement. Human double coding not yet executed (`human_coding/`). Cross-family replication not performed (no external API access).