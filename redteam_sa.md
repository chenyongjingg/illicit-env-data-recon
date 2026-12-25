# Science Advances red team — consolidated (Round 8, Phase 0)

Date: 25 December 2026. Branch `sa-revision`, baseline tag `pre-sa` (= `a34fbdb`). Three independent reviewer contexts read `manuscript_cities/manuscript_cities.md` (the latest Nature Cities build), `NATURE_CITIES_SUMMARY.md`, `ROUND6_SUMMARY.md`, `redteam_nature_cities.md`, `validation/ncities_check_report.md` and result files, without seeing each other's output:

- `redteam/SA1_criminology_governance.md` — environmental criminology / public governance;
- `redteam/SA2_spatial_ml.md` — spatial machine learning / geospatial statistics;
- `redteam/SA3_editor.md` — general editor / broad readership.

Prompt: as a Science Advances reviewer, (1) the two problems that would block sending to review, (2) the one reinforcement most needed, (3) whether the paper makes a genuine contribution for this field / for a broad readership, (4) auto-fixable items.

## 1. The three blocking problems (ranked by how many reviewers raised them)

| # | blocker | SA1 | SA2 | SA3 | what it is |
|---|---|---|---|---|---|
| B1 | **Construct / type gap in the record→allocation step** | B2 | B1 | Blocker 1 | The simulation's label is a Landsat land-surface-temperature retrieval; the priced records are monitoring reports, emission/vehicle-test certificates and carbon accounts. No false report changes a satellite retrieval; "no falsified compliance record was observed entering a planning model". Also the priority rule (top decile of predicted LST; vulnerability = population + NDVI, two of the model's own predictors) is analyst-defined. Read as: priced quantity ≠ simulated quantity. |
| B2 | **Thin, one-sided market evidence and simulation-dependent headline** | B2 | B2 | Blocker 2 | 53 records, 40 Chinese enforcement/judicial; price layer 5 points, proceeds layer 5; non-China cases illustrative; no legitimate-fee counterfactual (EXP-37 found per-indicator fees only). Magnitudes depend on assumed δ = 2 °C, 2-km mapping kernel, ¥50–500 audit costs, ¥10,000-per-cell budget; the "¥0.76 million" is a linear product of assumptions. Effective n of the pooled 43.0 is three cities. |
| B3 | **Criminology is currently decoration and the frame contradicts the field tiers** | B1, §3 | B2 (partly) | Blocker 2 | Fig. 1 says solid arrows are "observed in the coded records" while the fields that carry them (transaction role, chain tier, actor type) are Tier-2 interpretive and "not used as evidence"; repeat_offence is known for only 12 of 40 base records (yes 3 / no 9 / unknown 28); "supplier concentration" is asserted without measurement; the cross-domain claim sits in one closing sentence. |

## 2. What each reviewer most needs

| reviewer | one reinforcement | disposition in this round |
|---|---|---|
| SA1 (criminology) | **Link-by-link Tier-1 evidence audit** (re-specified EXP-39), not a flow diagram: tabulate the six-node frame against Tier-1 fields only; code the populated Tier-1 `enforcement_trigger` field into external-reference detection vs routine inspection/case-selection with counts and raw strings; report repeat_offence; write "no Tier-1 record" where absent. Proposition to test: for credence-type compliance records, detection comes from orthogonal data streams, not inspection intensity. | **Done in Phase 2 (EXP-39 re-specified)**; the flow diagram is kept only as an illustration anchored in verbatim Tier-1 quotes. |
| SA2 (spatial ML) | **Threshold inversion of the δ sweep**: per city and model, the smallest δ at which the directional contrast appears ("the conclusion requires δ ≥ δ*"), instead of only "43 pp at δ = 2 °C". | **Done in Phase 2** from the existing sweep draws (EXP-7 / EXP-28); no new simulation. |
| SA3 (editor) | A **cross-jurisdiction, cross-domain coded record layer** on the same template (non-China and carbon/ETS). | **Partly in Phase 2 (EXP-40)**: coded disclosure comparison of the five non-China cases + the carbon-accounting record using existing material only (no new sources). A full non-China coded sample is stated as the principal open task (Limitations). |

## 3. Auto-fixable items accepted for the SA rebuild

| item | source | action |
|---|---|---|
| "13 cities on four continents" is wrong (China, India, Singapore = Asia; USA; Greece, Germany = Europe → **three continents**) | SA2, SA3 | corrected everywhere |
| "records" used for 1-km cell labels in detection/budget (1,385 of 13,851) | SA2 | renamed "cells"/"cell labels"; "records" reserved for the 53 compliance records |
| Abstract stacks CI, ratio chains and the ¥0.76 million product | SA1, SA2, brief | abstract rebuilt: price + modular supply chain; directional contamination in 13 cities; detection/repair with cost and mapping constraints; n beside price range; no CI stack, no single budget figure |
| Fig. 1 arrows drawn from Tier-2 fields and labelled "observed" | SA1 | arrows restricted to Tier-1 items; interpretive content labelled "interpretation" |
| "supplier concentration" asserted without measurement | SA1 | moved to an explicitly untested hypothesis in the governance subsection |
| "companion Nature Communications version" sentence and status inconsistency | SA3 | removed; status stated once ("not published or submitted elsewhere") |
| pooled CI in Abstract (effective n = 3 cities) | SA2 | replaced by the 13-city distribution (12 of 13; 18.9–59.6 pp) |
| EXP-38 (legitimate fee) | SA1, SA3 | kept as a **disclosed null**: per-item public fees only; no per-report legitimate fee; the manuscript says so |

## 4. Not fixable by analysis in this round (kept as explicit limitations)
- No observed falsified record entering a municipal planning model; the record→allocation step is a simulation-based scenario (the label is a land-surface-temperature retrieval, not a compliance product).
- One Landsat scene per city (mixed seasons; Berlin 2022 Landsat 9); 13 cities are not a random sample; random 5-fold CV is the primary protocol (spatial-block only a sensitivity); small denominators in some cities (Athens 0, Beijing ~6, Delhi RF 2).
- Price evidence is 5 + 5 points from one jurisdiction's enforcement releases; the non-China and carbon cases are illustrative; the legitimate-fee counterfactual is absent.
- A passive adversary; audit costs assumed; a full non-China cross-domain coded sample is future work.
