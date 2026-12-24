# Extended Data Table 8 | Coding reliability (LLM coders) and human double-coding status

| field | round2_kappa | round2_agreement | round2_disagree | round1_kappa | round1_agreement |
|---|---|---|---|---|---|
| asset_type | 0.92 | 0.95 | 2 | 0.96 | 0.97 |
| transaction_role | 0.52 | 0.78 | 9 | 0.62 | 0.85 |
| chain_tier | 0.65 | 0.80 | 8 | 0.45 | 0.65 |
| evidence_of_environmental_link | 0.88 | 0.95 | 2 | 0.74 | 0.90 |
| actors.type | 0.65 | 0.78 | 9 | 0.60 | 0.75 |
| cross_validation_status | 0.81 | 0.90 | 4 | 0.76 | 0.88 |
| mech.structural | 0.43 | 0.81 | 15 | 0.53 | 0.85 |
| mech.learning | 0.44 | 0.86 | 11 | 0.39 | 0.84 |
| mech.demand | 0.15 | 0.69 | 24 | 0.44 | 0.80 |
| mech.institutional | 0.34 | 0.78 | 17 | 0.36 | 0.79 |
| price_or_quantity | nan | 0.38 | 25 | nan | 0.23 |
| actors.role | nan | 0.00 | 40 | nan | 0.00 |

- Agreement is Cohen's κ (linear-weighted for the four ordinal mechanism scores) between Coder A and Coder B (round 1) and Coder A and Coder B2 (round 2); exact agreement is shown for the two free-text fields (no κ).
- Pre-specified gate: κ ≥ 0.75 on ≥80% of fields. Round 2: 3/10 fields (30%) — **not met**. Mechanism scores are reported as exploratory.
- Human double-coding: protocol, frozen manual, coding sheet and κ script are in `human_coding/`; **not yet executed** (see `HUMAN_TASKS.md`). When human sheets exist, `python human_coding/kappa_human_llm.py coder1.csv coder2.csv` yields human–human and human–LLM κ.
