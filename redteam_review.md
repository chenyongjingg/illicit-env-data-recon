# Red-team review — consolidated (Round 3, pre-revision)

Date: 2026-12-24. Three independent reviewer contexts reviewed the NC manuscript, Methods, Extended Data and code:
`redteam/R1_ml_spatial.md` (environmental ML / spatial statistics), `redteam/R2_criminology_governance.md` (environmental criminology / governance), `redteam/R3_statistics_reproducibility.md` (statistics / reproducibility).

## Summary judgement (all three)

The documentary core is carefully assembled, but the reviewers independently converge on two reject-level problems: (i) the simulation's headline contrast is **not dose-matched** and its **primary design is in-sample resubstitution** described as cross-validation; and (ii) the **price/"market" language and price-layer separation** are not defensible as written (fees are not prices; Fig. 1b pools the layers), while the compliance-to-adaptation link is **simulated, not observed**. R3 adds that the sign is credible (201/216 EXP-7 contrasts positive; 21/21 spatial-block contrasts; residual audit best in 90/90 city–draws) but the estimand and uncertainty are misreported.

## Deduplicated, ranked issue list

| Rank | Issue | Raised by | Auto-fixable in Round 3? | Action |
|---|---|---|---|---|
| 1 | **Dose confound**: directional poisons 45–53% of vulnerable cells vs ~10% under "random"; 38.7 pp may be targeting × 5× dose, not direction. EXP-9 targeting curve is collinear with dose. | R1-M2, R3-M1 | Yes (new experiment) | **EXP-22** dose-matched controls: (a) same m targets drawn from non-vulnerable cells (targeting vs dose); (b) m vulnerable cells with random sign (same vulnerable-cell dose, no direction). Reframe estimand as concentrated-vs-uniform versus random. Report vulnerable-cell incidence by arm. |
| 2 | **Primary design is in-sample** (fit and predict on same rows), text calls it randomly split CV; OOF (EXP-6 random CV) gives 68.1% vs 15.6% at 10% for RF. | R1-M1, R3-M2 | Yes (new experiment) | **EXP-21** 5-fold out-of-fold version of the primary design (same index sets as EXP-1, 3 cities × 3 models × 4 rates × 3 arms × 30 draws). Relabel EXP-1 as in-sample; present OOF as primary and in-sample as sensitivity; correct all CV wording; add clean-model R²/RMSE and clean top-decile vulnerable counts. |
| 3 | **Fig. 1b pools price and proceeds layers** ("Base 4" ¥3,004; "Expanded 10" ¥2,793) despite "never pooled"; mixed per-vehicle/per-report medians. | R2-M1 | Yes | Redraw Fig. 1b layer-separated (price base 3 / expanded 5; proceeds base 1 / expanded 5); remove mixed medians from figure and text; add note that the illicit premium is unobserved (no legitimate-fee counterfactual). |
| 4 | **"Market/trade" language** over-claims: selected fees and enforcement totals, curated sample (269 automatic-monitoring cases by Oct 2022 vs 53 records). | R2-M1 | Partly | Recalibrate to "recorded fees and illegal gains in enforcement cases"; keep "market" only where qualified; add sample-selection caveat and "no legitimate-fee counterfactual". |
| 5 | **Adaptation link is simulated, not observed**; "shifted ¥1,575" stated as finding; conflict between ¥1,575 (EXP-1/2) and ¥1,283 (EXP-10) for the same nominal rule. | R2-M2 | Yes | Reconcile EXP-10 to EXP-1 contamination draws (same seed key) so the uniform top-10% value matches ¥1,575; label all allocation numbers simulation-based in Abstract/Discussion; soften "the link runs through". |
| 6 | **Failed-gate fields used for structural counts** (role κ=0.52, tier κ=0.65); disputed RED-INT-002 role counted in "four on brokerage"; "21 base environmental-monitoring records share one configuration" includes 3 weather-data records. | R2-M1 | Yes | Exclude the disputed field from counts; state 3 brokerage (1 disputed excluded); recount compliance cases = 18 (14 vendor, 4 insider); label all role/tier counts exploratory (LLM-coded, no human coding). |
| 7 | **Statistical reporting**: CIs are normal-approximation on 270 pooled draws, not the promised bootstrap; Kruskal–Wallis and pooled Wilcoxon treat draws/configs as independent (pseudo-replication); EXP-8 lacks paired CIs/BH. | R3-M1, R3-minor, R1-minor | Yes (re-analysis) | Cluster bootstrap by city×model (9 configs) for pooled headline; state Wilcoxon/KW as descriptive consistency indices; add EXP-8 paired differences with bootstrap CI and BH; report Monte Carlo SEs. |
| 8 | **Factual/consistency errors**: "2004–2026" unsupported (coded years 2011–2026); "from China" includes non-China records (FTC, arXiv, darknet, Telegram); ED Table 4 title says 10 expansion entries (now 14 entries/13 new cases); Xi'an ¥762,000 refinement gives ¥3,432 not ¥3,423; ED Table 1B denominator note "(205/0.8)"; Methods "re-run 36.4%" (actual 35.3%); EXP-12 Fleiss κ vs mean pairwise κ; EXP-7 ties described as "low shift and low rate" (they are coarsened-denominator floor effects in Beijing/Nanjing ridge). | R2-minor, R3-minor | Yes | Fix all and re-run `reproduce_check.py`; recount records after expansion (53 records: 40 Chinese cases, 2 Chinese press investigations, 11 market-index/Telegram/academic/non-China records). |
| 9 | **Detection/policy claims** conditional on δ=2, σ=0.5, τ=1.5, random folds, same RF family; clustering and covariate contamination untested; certificate→cell mapping assumed. | R1-minor, R3-minor | Yes (EXP-14 detection) | EXP-14b evaluates audit strategies and residual AUC under clustered contamination; EXP-15 = cost–recovery curve with explicit cost assumptions; add limitation on mapping. |
| 10 | **Modular chain / four conditions** uncited or over-generalised; international comparison heterogeneous ("not China-specific / same everywhere"). | R2-minor | Yes | Soften to "the direction is the same in each documented case"; tie conditions to the framework and cited literature; mark mechanism scores exploratory. |
| 11 | **Human double coding** remains the decisive missing validation; ethics and Zenodo TODO. | R2-M1, R2-minor | No (human) | `HUMAN_TASKS.md` + `pre_response_to_reviewers.md`. |

## Most-likely requested experiments (union, deduplicated)

1. Out-of-fold primary run (EXP-21, done Round 3).
2. Clustered-supplier arm + audit under clustering (EXP-14, done Round 3).
3. Dose-matched controls (EXP-22, done Round 3).
4. Human double coding (cannot be automated; HUMAN_TASKS).

## Round-3 task queue (dynamic, mapped to results)

- EXP-14 (clustered contamination; detection under clustering) → rows 1, 9.
- EXP-15 (audit cost–recovery closed loop) → row 9 and policy paragraph.
- EXP-16 (variance decomposition + random-effects meta-analysis) → row 7.
- EXP-17 (case-library second expansion: MEE batches 4/12 + Hebei 2025) → row 8 (counts).
- EXP-18 (second Ahmia snapshot + extra query variants + Telegram + grey asking prices) → row 5/negative-result boundedness.
- EXP-21 (OOF primary) → row 2.
- EXP-22 (dose-matched controls) → row 1.
- EXP-23 (reconciliation of EXP-10 with EXP-1 draws; EXP-8 paired CIs/BH) → rows 5, 7.
- Text/figure/ED fixes → rows 3–10.
