# R3 — Statistics and reproducibility review

## Summary judgement (1 paragraph)

The corpus and price analyses are outside my remit; I assess the simulation claims carrying the adaptation result. The sign is credible—201/216 EXP-7 contrasts positive, 21/21 spatial-block contrasts, residual audit best in 90/90 city–draws (my recomputation)—and the authors are candid that the mechanism is simulated. But the headline number is neither identified nor estimated as described: the "random" control poisons ~10% of vulnerable cells against 45–53% in the directional arm, EXP-1 fits and predicts on the same cells yet is called random cross-validation, its "bootstrap" CI is a 1.96×SE interval on 270 pooled draws, and EXP-7 uses 150 trees, not 300. The abstract's numbers are not reproducible from the stated design. I recommend major revision; absent Major 1–2 the simulation section is reject-level.

## Major concerns

### 1. The primary contrast is not dose-matched and its uncertainty is misreported

**Claim.** At 10% contamination, directional contamination removed 47.6% of vulnerable cells (95% CI 44.8–50.4) vs 8.9% random; paired difference 38.7 pp (36.3–41.1), Wilcoxon p=4.6e-46; H=69.9 (city), 161.3 (model); "paired by draw", bootstrap CIs.

**Evidence.** `exp1_poisoning.py` draws m=0.10n targets from `vuln` (directional) or all cells (random); `det_seed` omits model; `manuscript_ns_build.py` computes mean±1.96·SE on 270 pooled draws; `summarise_exp1.py` does the same; Kruskal–Wallis uses 90 draws/group.

**Why it fails.** (i) Vulnerable cells are 22.3%, 20.9%, 19.0% of each city; directional poisons 73/162, 138/288, 160/304 vulnerable cells (45.1%, 47.9%, 52.6%), random an expected 16.3, 28.8, 30.5 (10%). The 38.7 pp is targeting plus a 4.5–5.3× dose to the measured group, not direction at matched exposure. (ii) The three models share the same 30 index sets per city, so replication is 90 city×draws, not 270. My cluster bootstrap over those 90 gives 44.6–50.5, but resampling the three cities gives 28.7–59.4 (city means 28.5, 59.7, 54.6): 44.8–50.4 is Monte Carlo precision for three fixed cities/models, not multi-city uncertainty. (iii) Arms use independent RNG streams (`...|arm`), so pairing by draw is nominal. (iv) KW treats 90 draws of fixed algorithms as population replicates; p=1e-16/1e-36 is an artefact of n. (v) The dropout denominator is vulnerable cells on the clean top-decile list (336 of 754 = 44.6% of vulnerable cells), so 47.6% ≈ 21% of all vulnerable cells.

**Fix.** Report vulnerable-cell incidence by arm and restate the estimand as concentrated-vs-uniform; add a dose-matched wrong-target arm (m non-vulnerable cells lowered by δ) if the direction claim is retained; replace KW with city×model means and a cluster bootstrap by city×draw; report city-level uncertainty; fix the abstract denominator; use the promised bootstrap.

### 2. The robustness and sensitivity experiments are not the primary experiment

**Claim.** Main experiment uses random CV (l45, l65); EXP-7 "as in EXP-1" (l238); "our re-run gives 36.4%" (l214); 54/54 PASS.

**Evidence.** `exp1_poisoning.py` l51/70 fit and predict on all cells—no folds. EXP-6 random-CV (5-fold OOF) RF is 68.12% (63.0–73.3, n=90) vs EXP-1 RF 57.75% (54.0–61.5); gbm/ridge barely move (61.9 vs 62.2; 24.6 vs 22.9), locating the difference in RF's evaluation design, not seeds or composition. EXP-6's random-CV rows appear only in ED Table 9, not the main text; the text compares 47.6% with spatial-block 52.4% when the matched comparison is 68.1→52.4. EXP-7 metadata says trees=150 (EXP-1: 300) and its seed key includes δ; at δ=2, 10% it gives 49.9% (gbm 68.1, rf 59.1) against EXP-1's 47.6% (62.2, 57.8). `headline.json` archive_check and `manuscript_ns/extended_data/ED_Table5...` report 35.26%, not 36.4%; 36.40 survives only in the stale `submission_package` ED table.

**Why it fails.** Headline, spatial-robustness and 216-contrast results come from three estimators (resubstitution, 300-tree OOF, 150-tree resubstitution with different draws). "Spatial-block CV preserves the primary result" and "random-fold magnitudes are upper bounds" are untested; the OOF random-CV value is larger.

**Fix.** Label EXP-1 as in-sample; rerun all rates with EXP-6's OOF evaluator at 300 trees and make it primary or justify resubstitution; rerun EXP-7 at 300 trees with EXP-1's seed key; regenerate ED tables and the 36.4% sentence; replace string-matching with checks of CIs/p-values.

## Minor concerns

1. **Ties and BH (EXP-7).** All 15 ties have mean 0.0 in both arms (no event in 30 draws). They are not uniformly "low shift and low rate": Beijing ridge ties include δ=0.5 at 20%, δ=2.0 at 5% and δ=3.0 at 1%; 13/15 are Beijing ridge, whose clean top contains 3 vulnerable cells (one cell = 33.3 pp). These are coarsened-denominator floor effects, not "undetectable effects". BH is applied to 216 tests sharing draws across models within city, with 15 zero-event tests entering at p→1; 197/216 should not be read as 197 independent confirmations. Report event counts/denominators; use BY or a smaller family.

2. **EXP-8 multiplicity and uncertainty.** Five strategies × five coverages are compared; the best (residual, TPR 32.9% vs 8.0% random) is highlighted. Methods promise BH "in ... EXP-8" (l214), but no EXP-8 script computes it and Fig. 5b has no uncertainty. My recomputation shows residual > random in 90/90 city–draws (paired diff 24.1 pp, 95% CI 23.1–25.1 over 90 units): the ranking is robust—state this and add paired CIs. Random-arm AUC (~0.90 at all rates) is not comparable to directional-arm AUC (0.87→0.57), since in the directional arm poisoned status is confounded with vulnerability.

3. **Precision and wording.** With 30 draws, per-city–model MC SEs are 0.15–2.11 pp (Beijing RF 2.11); report them. 47.6% is an unweighted mean of nine config shares with denominators 3–72 (cell-weighted 47.2%; threshold 62.3% vs 65.2%), and "neighbourhoods" are 1-km cells. Separately, EXP-12's "Fleiss' κ = 0.93 for asset type" is the mean pairwise κ (0.928); Fleiss is 0.969, and the ten-field mean is 0.609 (headline 0.605), not 0.62.

## Most likely requested additional analysis

Re-run the primary design with EXP-6's OOF evaluator: 3 cities × 3 models × 4 rates × 30 draws × 3 arms, 5-fold random CV, 300 trees, EXP-1 seed key. Report 10% directional/random/threshold dropout, the 9 city×model estimates, vulnerable-cell incidence, and the contrast with a cluster bootstrap by city×draw. This is 3,240 fits; EXP-6 ran 1,800 300-tree fits in 1,098 s, so ~30–40 min on 8 cores. It tests whether 47.6%/38.7 pp survives the evaluation used in EXP-6 and reconciles 68.1% with 47.6%.

## Claims that are NOT verifiable or over-claimed (list)

- EXP-1 "2,000-resample bootstrap percentile" CIs and "paired by draw": no bootstrap computed; CIs are 1.96·SE on 270 pooled draws; arms are independent.
- "BH q-values ... in EXP-8": no such computation in `experiments/EXP-8/`.
- "Main experiment uses randomly split cross-validation": EXP-1 is in-sample.
- "Re-run gives 36.4%": cited `archive_check` is 35.263%; ED table 35.26%; 36.40 is stale.
- "54 PASS / 0 FAIL": statistical checks are substring matches of point estimates; no CI/p/q checked (file hashes and DOI are checked); "no unresolved placeholders" passes with `[TODO: DOI]` and `[TODO: IRB ...]` still present (l260, l262).
- EXP-7 "as in EXP-1": 150 vs 300 trees, δ in seed key, different 10% estimate.
- "Ties ... low shift and low rate": rate 1–20%, δ 0.5–3.0; zero-event cells, coarsened denominator.
- "Removed 47.6% of vulnerable neighbourhoods": 47.6% of vulnerable cells on the clean list (44.6% of vulnerable cells), ≈21% of all; 1-km cells.
- "Random arm ... negative control": ~10% vulnerable-cell incidence vs 45–53%; not dose-matched.
- "Kruskal–Wallis heterogeneity": pseudo-replicated fixed-factor p-values.
- "Data deposited at Zenodo [TODO: DOI]" / "IRB [TODO]": not yet verifiable.
- "9/9 ... paired Wilcoxon": true but nominal pairing.
