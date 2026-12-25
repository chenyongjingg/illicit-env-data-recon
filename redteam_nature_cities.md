# Red-team review for Nature Cities — consolidated (Phase 0, Round 7)

Date: 2026-12-25. Three independent reviewer contexts read the frozen manuscript (`manuscript_ns/manuscript_ns.md`, `manuscript_ns/methods_template.md`, `ROUND5_SUMMARY.md`, `ROUND6_SUMMARY.md`, `validation/traceability_report.md`) and wrote separate reviews, without seeing each other's output:

- `redteam/NC1_urban_science.md` — urban science / urban climatology / heat equity;
- `redteam/NC2_env_ml.md` — environmental ML / spatial statistics / reproducibility;
- `redteam/NC3_env_criminology.md` — environmental criminology / governance.

Prompt: as a Nature Cities reviewer, (i) the three most likely desk-reject / editorial-decline reasons, (ii) the two additional experiments you most want, (iii) whether "cities are only the setting" is a fair criticism, (iv) auto-handleable items. The team's planned rebuild list (EXP-28 city typology, EXP-29 multi-objective priority and MAUP, EXP-30 cross-city audit budget, EXP-34 record→grid mapping scenarios, EXP-35 detection-then-repair, EXP-36 equity metrics, urban restructure) was given as context only.

## 1. Convergence — the three risks all three reviewers raise

| # | desk-reject risk | NC1 | NC2 | NC3 | nature |
|---|---|---|---|---|---|
| R1 | **The urban claim is simulated, not observed; the city is the substrate.** The record→1-km-label link is "assumed"; no falsified record was observed entering a planning model; the priced records are emissions/testing certificates while the simulated object is a Landsat LST label. | D1, D2 | D1 | 1 | evidential (construct) |
| R2 | **The record base is a single-jurisdiction, enforcement-selected case series with thin price evidence** (5 + 5 unit-price points; "recorded payments, not an estimated illicit premium"; non-China cases "illustrative, not a sample"). | D3 | D2 | 2 | scope / evidence |
| R3 | **Headline is a setting-dependent simulation statistic resting on assumed magnitudes and costs** (δ = 2 °C assumed; audit costs ¥50–500 assumed; a non-strategic adversary; heterogeneity I² = 99.9%). | D2 | D3 | 3 | inference |

## 2. What each reviewer most wants (beyond the planned rebuild)

| reviewer | wanted experiment 1 | wanted experiment 2 | relation to the planned queue |
|---|---|---|---|
| NC1 (urban) | **Multi-scene / multi-time heat definition** (several warm-season scenes; night-time or air temperature) — the three cities use one scene each on mismatched dates (29 Apr, 2 May, 1 Aug 2021), so any city typology inherits a season confound | **An external criterion for "priority"** (published heat-vulnerability index or municipal greening list) instead of an author-defined top decile; note that a vulnerability index built from the model's own predictors is circular | EXP-29 (multi-objective priority) is the right direction but still author-defined; scene dates/season must be stated and, where possible, matched (new-city scenes chosen in the same Apr–Oct window) |
| NC2 (ML) | **Calibrate the record→label perturbation from a documented case** (independent measurement of the same quantity, in label units) — otherwise reframe as a threshold statement | **Benchmark the priority list against a real published list / HVI** | EXP-34 is the right question but mapping scenarios are not calibration: the rebuild labels EXP-34 explicitly as scenario-based, and adds a "what would change the conclusion" threshold statement |
| NC3 (criminology) | **Adaptive-adversary audit-evasion experiment** (the falsifier sees the residual-risk ranking and moves contamination at fixed dose; report TPR/PPV and the net-recovery boundary at each evasion level) | **Document the decision chain in ≥ 1 city** (which environmental record enters a heat/greening plan, who certifies it) | Not in the planned list. The reconstruction queue notes it as an optional extension (a residual-aware adversarial arm added to the audit evaluation if time allows); the decision-chain audit is an observational task that cannot be automated here (logged as a limitation) |

## 3. Auto-handleable items and disposition in this round

| item (as flagged) | verified? | disposition |
|---|---|---|
| **Provenance of "pooled difference 40.6 pp (95% CI 30.6–50.5)"**: attached to the out-of-fold arm in Abstract and Results, but the values are EXP-16 pooling of the **in-sample EXP-7 grid** (δ = 2, rate 10%; I² 99.9, PI 3.7–77.4); the OOF contrast is 43.1 pp (95% CI 29.6–56.2; ED Table 17). | **confirmed in the files**: `manuscript_ns_template.md` line 43 uses `{{e16_pool}}`, `{{e16_ci_lo}}`, `{{e16_ci_hi}}`, `{{e16_I2}}`, `{{e16_pi_lo}}`, `{{e16_pi_hi}}` in the sentence that begins "the out-of-fold directional arm…"; Abstract hard-codes 40.6/30.6–50.5; `validation/frozen_facts_diff.md` PASS did not catch it because the digits are unchanged. | **Fix in the Nature Cities rebuild (and log as a correction of the frozen text):** report the OOF contrast with its own numbers (43.1 pp, 95% CI 29.6–56.2; 9/9 configurations; 55.5% vs 12.4% dropout) and a random-effects pooling of the nine OOF configuration contrasts computed in EXP-28; the EXP-7/EXP-16 in-sample pooled estimate (40.6, CI 30.6–50.5, I² 99.9, PI 3.7–77.4) is reported as the in-sample sensitivity. |
| **Methods EXP-4 stale count**: "adds 11 new cases from four official sources (12 entries, one duplicate)" vs 13 new cases / 14 entries / seven documents. | **confirmed**: `methods_template.md` line 45 vs line 69 and `data/expansion_records.csv` (14 rows). | Fix to "13 new cases from seven official documents (14 entries, one duplicate)" in the rebuild. |
| **Limitations (c) "The 53 records … from one jurisdiction, 11 of them market-index, Telegram, academic or non-China records"** | **confirmed**: wording at line 83 is self-contradictory. | Rewrite in the rebuild: 40 Chinese records are an enforcement-selected sample from one jurisdiction; the 11 market-index/Telegram/academic/non-China records are not. |
| **"PRISMA-style flow is in Extended Data Fig. 1"** | **not found** in the frozen text: the only PRISMA mention is the legend of ED Fig. 4 (flow); ED Fig. 1 is the supply-chain network legend. | No change; the claim appears to be a reviewer misreading. |
| Report the clean-list denominator (`clean_vuln_in_top` per city, from EXP-21 draws): the clean top decile holds a small share of vulnerable cells in Beijing. | **direction confirmed** in `experiments/EXP-21/results/draws.csv` (column `clean_vuln_in_top`); exact city means to be computed in EXP-28. | Add to ED Table 17 / Results: per-city clean-top vulnerable share and share of all vulnerable cells removed. |
| Scene dates/season in main text; season confound in Limitations. | confirmed (scene dates differ). | New-city scenes in the same Apr–Oct window; scene date/platform table in the text; limitation. |
| Terminology: "1-km cells" not "neighbourhoods"; "9 of 9 configurations" = 3 grids × 3 model classes on the same cells. | confirmed phrases. | Rewrite in the Nature Cities text. |
| "quantify the market" / "a recorded market" over-claim; Abstract price range from 5 + 5 points; first sentence unearned. | confirmed phrases. | Rewrite Abstract and Discussion in the urban rebuild: recorded fees and illegal gains; n stated; the conditional first sentence tied to records. |
| Retarget submission apparatus (cover letter, presubmission, checklist, reviewers, summary still say Nature Communications). | confirmed. | New Nature Cities submission package and cover letter (Phase 6–7). |
| Four scope conditions uncited. | to check against the reference list in the rebuild. | Cite literature in the rebuilt Discussion. |
| `[TODO: DOI]`, ethics self-determination. | already scripted in `HUMAN_TASKS.md`. | unchanged (two human items). |
| Ahmia baseline overwrite caveat (15 snapshots). | previously logged (`ROUND4/5`); not re-investigated here. | Keep boundary labels in the compact negative-result paragraph. |

## 4. Queue mapping for this round (auto-handleable and reviewer-requested items → phases)

| phase | experiment / task | answers |
|---|---|---|
| Phase 1 | **EXP-28**: 5 new cities (Phoenix, Delhi, Singapore, Athens, Berlin) + archived 5-city Chinese extension; EXP-21 OOF protocol on all 13 cities (RF primary; GBM/ridge for the 3 original + new), EXP-7 δ×rate sweep on new cities; city-trait moderation (descriptive; n = 13) | R1 (cities as sample), R2 (scope), NC1-E1 (season stated/matched) |
| Phase 2 | **EXP-29**: multi-objective priority (heat × population vulnerability × green supply, 2–3 weight schemes); 1 km vs 500 m MAUP in the new cities | NC1-E2 (external/decision-relevant criterion; still author-defined and labelled so) |
| Phase 3 | **EXP-30**: cross-city audit budget allocation (equal, risk-weighted, equity-weighted, combined; detection / recovery / vulnerable-population coverage; cost ¥50/200/500); links to EXP-35 | R3, NC3-A (budget efficiency) |
| Phase 4 | **EXP-34** record→grid mapping scenarios (facility buffers 1–5 km, population-weighted diffusion, sector-weighted diffusion, random null; OSM POIs where available, synthetic mapping otherwise, explicitly labelled); **EXP-35** detect→repair→recover (drop, re-measure, down-weight, Huber/trimmed; list recovery, residual bias, equity); **EXP-36** Gini/Theil/Atkinson + population-group differences | R1 (record→label link; scenarios, not calibration), NC3-A (countermeasure), NC1-E2 |
| Phase 5 (optional) | EXP-37 legitimate-fee comparator (time-boxed), EXP-31 supplier risk (time-boxed), EXP-32 real plan overlap (time-boxed), EXP-33 multi-period stability | R2 (price benchmark), R1 |
| Phase 6–7 | Nature Cities rebuild: title/abstract/Results order, Fig. 1 conceptual supply-chain figure, urban policy, cover letter, pre-response additions, `NATURE_CITIES_SUMMARY.md`, dual-track README; **corrections listed in §3** (OOF pooled number, EXP-4 count, Limitations (c), clean-list denominator) | all |

## 5. Honest boundaries this round will keep

- The record→grid mapping stays a **scenario**, not a calibration; the text will say so (no observed record entering a planning model).
- EXP-34 uses OSM facility POIs where available and states "synthetic mapping" where no real facility coordinates exist; no fabricated facility coordinates.
- City-trait moderation with n = 13 is descriptive/exploratory; no over-parameterised regression and no significance claims.
- If the city-typology contrast is not directionally consistent across cities, the main conclusion will be rewritten (not hidden).
- The frozen Nature Communications submission (tag `pre-nature-cities`, branch `round3`; `nc-revision` branch untouched) remains the fallback track; the Nature Cities rebuild is a separate branch.
