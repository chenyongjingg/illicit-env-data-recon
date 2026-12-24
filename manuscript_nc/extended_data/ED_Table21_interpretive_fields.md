# Extended Data Table 21 | Interpretive (LLM-coded) labels: exploratory only — NOT used as evidence in the main results

These fields are analyst classifications of the source-verbatim records (Tier 2 in `data/field_tiers.md`). They were produced by language-model coders in separate contexts with blind arbitration; disagreements remained on two record-fields (RED-INT-001 institutional mechanism; RED-INT-002 transaction role). They describe the corpus; they are not inputs to any price, simulation or audit result.

## A. Tabulation

| group | category | n | note |
|---|---|---|---|
| Transaction role (base 40) | supply | 28 |  |
| Transaction role (base 40) | demand | 5 |  |
| Transaction role (base 40) | brokerage | 3 | excludes one disputed record (RED-INT-002; 4 raw) |
| Transaction role (base 40) | full_chain | 3 |  |
| Chain tier (base 40) | acquisition | 7 |  |
| Chain tier (base 40) | processing | 11 |  |
| Chain tier (base 40) | monetization | 22 |  |
| Actor type (18 compliance cases among base 21 env-monitoring) | insider | 4 |  |
| Actor type (18 compliance cases among base 21 env-monitoring) | vendor | 14 |  |
| Mechanism score = 0 / 1 / 2 (base 40) | structural | 19 / 18 / 3 | low cross-codebook agreement; exploratory |
| Mechanism score = 0 / 1 / 2 (base 40) | learning | 29 / 9 / 2 | low cross-codebook agreement; exploratory |
| Mechanism score = 0 / 1 / 2 (base 40) | demand | 18 / 17 / 5 | low cross-codebook agreement; exploratory |
| Mechanism score = 0 / 1 / 2 (base 40) | institutional | 10 / 27 / 3 | low cross-codebook agreement; exploratory |

## B. Cross-prompt-variant reliability (four prompt variants, same model family; EXP-12)

Fields with Fleiss' κ ≥ 0.75: asset type (0.93), evidence of an environmental link (0.79), cross-validation status (0.88). All other fields, including transaction role, chain tier, actor type and the four mechanism scores, were below 0.75 and are reported as exploratory.

| field | fleiss_kappa | mean_modal_agreement |
|---|---|---|
| asset_type | 0.93 | 0.97 |
| transaction_role | 0.52 | 0.87 |
| chain_tier | 0.53 | 0.84 |
| evidence_of_environmental_link | 0.79 | 0.96 |
| actors.type | 0.62 | 0.87 |
| cross_validation_status | 0.88 | 0.97 |
| mech.structural | 0.54 | 0.86 |
| mech.learning | 0.54 | 0.91 |
| mech.demand | 0.39 | 0.79 |
| mech.institutional | 0.30 | 0.78 |
