# R1 — Environmental ML / spatial statistics review

## Summary judgement

The documentary core — layered prices and supply chain — is carefully assembled. The ML experiment, however, carries the claim and does not support the headline numbers. The primary experiment (EXP-1, source of 47.6%/8.9% and ¥1,575) is fitted and evaluated in-sample while the text calls it randomly split cross-validation. The directional-versus-random "asymmetry" is largely a dose artifact: at 10% the directional arm poisons ~49% of vulnerable cells versus ~10% under random. Contamination is spatially i.i.d., and the reference ranking (top decile of predicted LST) is neither validated against vulnerability nor reported with clean-model accuracy. I recommend major revision; the ML section would not pass review.

## Major concerns

**M1. Primary estimates are in-sample, the CV/spatial-leakage text misdescribes them, and the spatial check does not achieve independence.**

*Claim.* The Abstract and "Directional contamination..." present 47.6% vs 8.9%, 38.7 pp, ¥1,575 and 5,320 as cross-validated results; "Robustness to spatial design..." says "The main experiment uses randomly split cross-validation...", repeated in Limitation (f).

*Evidence.* `exp1_poisoning.py` fits and predicts on the same rows (`make_model(...).fit(X,y).predict(X)`, lines 51, 70); there is no fold. EXP-7/9/10 fit likewise; EXP-2 reads EXP-1 draws. Among these, only EXP-6 (and the EXP-3/8 detectors) uses folds. EXP-6's random-fold RF gives 68.1% vs 15.6% (ED Table 9B), not the headline. ED Table 9A reports clean residual Moran's I of 0.28/0.39/0.30 under 5-km spatial folds — *higher* than random folds (0.20/0.27/0.22) — 63–76 blocks; 5-km blocks (~5 cells) are short relative to the reported autocorrelation (I = 0.42–0.55), with no buffer. The reference ranking is unvalidated: clean rank correlation with vulnerability is 0.20–0.27 in Beijing vs 0.50–0.65 elsewhere; the clean top decile holds 3–12 of Beijing's 288 vulnerable cells (1–4%) vs 38–47/162 and 51–72/304.

*Why it fails.* An in-sample random forest (min_samples_leaf=2) can memorize each label; perturbing a label moves its in-sample prediction, so dropout is partly an estimator artefact. In Beijing the clean "priority list" already contains almost no vulnerable cells, and no clean-model R²/RMSE or null ranking is reported.

*Fix.* Re-run EXP-1/2/7/9/10 out-of-fold; make spatial-block CV primary with blocks ≥ the residual autocorrelation range plus buffer; report clean OOF R²/RMSE and a benchmark ranking (vulnerability score or observed LST); correct the CV text.

**M2. The directional–random "asymmetry" is a dose confound, the targeting curve is collinear with dose, and poisoning is spatially i.i.d.**

*Claim.* "At 10% contamination, the directional arm removed 47.6% ... against 8.9% under random ... paired difference 38.7 pp"; EXP-9's "targeting accuracy" curve (3.0% ... 48.8% with perfect targeting).

*Evidence.* Directional draws m = 0.10n cells from the vulnerable set; random the same m from all cells. ED Table 12: directional precision 1.00 and recall 0.485; random precision 0.212 and recall 0.103. The dropout ratio 47.7/9.9 = 4.80 matches the dose ratio 0.485/0.103 = 4.73. Across EXP-9's ρ grid, dropout scales with recall (dropout/recall ≈ 131, 111, 106, 101 at ρ = 0.25–1), so the "targeting accuracy" curve is a dose–response: with fixed m, precision and recall move together. "True vulnerability" is not latent: vulnerability is pop ≥ 70th percentile and NDVI ≤ median, both public columns. Contamination indices are drawn i.i.d. per cell (`rng.choice`); no arm clusters poisoned cells by firm, lab, station or district, though the corpus documents such batches (e.g. ~2,000 reports from one Shenzhen company).

*Why it fails.* With the outcome defined on vulnerable cells, poisoning them at ~5× the control's rate should produce ~5× the dropout; the experiment shows poisoning the outcome-relevant subgroup matters more than poisoning everyone, not that direction matters at equal dose. I.i.d. contamination is also the most optimistic geometry for ranking damage and residual/local-Moran audits.

*Fix.* Add a dose-matched control (same vulnerable cells, random sign) and a fixed-dose arm mixing vulnerable and non-vulnerable cells; add clustered arms (blocks, districts or station catchments, matched total poisoned cells) and re-run EXP-8 under them. Otherwise reframe the claim as conditional on ~49% of vulnerable cells being falsified.

## Minor concerns

1. **Inference treats Monte Carlo draws as a population sample.** p-values are Wilcoxon tests over 30 draws per configuration; the headline p = 4.6e-46 pools 270 paired draws from nine city–model configurations (three fit the same cells). Kruskal–Wallis H = 69.9/161.3 likewise treats draws as independent. These intervals measure seed-to-seed reproducibility of a deterministic simulation, not sampling uncertainty about cities. Methods claims "2,000-resample bootstrap percentiles," but 44.8–50.4 and 36.3–41.1 equal mean ± 1.96·SE over 270 pooled draws (my paired bootstrap: 36.2–41.0).

2. **δ and target selection are uncalibrated; the primary arm is the least realistic.** δ = 2°C is an assumption; at δ = 0.5°C directional dropout falls to 18.6% (ED Table 11A). The more plausible threshold "made to pass" rule gives 62.3% at 10%, yet the constant-shift arm is headlined. The threshold arm is not dose-matched either: Beijing gbm/rf is 100% at 5, 10 and 20% (the `min(m, len(pool))` cap), and Beijing ridge is 0% at every rate. The vulnerability cut-offs (70th percentile population, median NDVI), top-decile cut and 5-km block are arbitrary and unvaried.

3. **Policy claims outrun the tested conditions.** EXP-8 "poisoned" means a −2°C label shift, σ = 0.5°C, τ = 1.5°C, random folds, a residual screen from the same RF family that generated the error. Detection is not evaluated under imperfect targeting, clustering, covariate contamination or δ ≠ 2; the random arm's residual AUC (0.90) exceeds directional (0.57–0.87), unexplained. The audit operates on 1-km LST cells while compliance records are per report, vehicle or facility; mapping from certificate to training label is assumed.

## Most likely requested additional experiment

Re-run the contamination experiment with (i) out-of-fold spatial-block CV (blocks ≥ residual autocorrelation range, e.g. 20–50 km, plus 5–10 km buffer); (ii) a clustered arm poisoning a contiguous block, district or station catchment (varying cluster size at fixed total poisoned cells), mirroring one falsifying firm; (iii) a dose-matched control perturbing the same number of vulnerable cells with random sign; and (iv) the EXP-8 audit under the clustered arm. `cells.csv` and code exist; EXP-1's grid ran in 224 s, so a 3-city × 3-model × 30-draw clustered design is minutes.

## Claims that are NOT verifiable or over-claimed

- **Abstract "removed 47.6% of vulnerable neighbourhoods from a priority list."** Denominator is vulnerable cells already in the clean top decile (3–72 per city–model; 3–12 of 288 in Beijing); the share removed averages ~7% (max 18%).
- **"10% of training labels."** 10% of all cells, ~49% of vulnerable cells (recall 0.485); the random arm hits ~10% of vulnerable cells, so "random: 8.9%" is not dose-matched.
- **"The main experiment uses randomly split cross-validation" (Results; Limitations f).** EXP-1/2/7/9/10 fit and predict in-sample; EXP-1 has no split. The out-of-fold EXP-6 figures (52.4 vs 15.8; 67.4 vs 19.2; 47.1 vs 13.8) are not comparable.
- **"Only observable proxies ... rather than true vulnerability" / "effect decays with targeting accuracy."** Vulnerability is defined from public population and NDVI, so it is not latent; the EXP-9 curve is collinear with recall/dose and does not isolate precision.
- **Detection/policy numbers (PPV 98.6%/99.8%; audits 12.4→3.0).** Conditional on δ = 2, σ = 0.5, τ = 1.5, random folds, same RF family; untested under clustered or covariate contamination.
- **Clean-model accuracy.** No R²/RMSE, calibration or benchmark is reported.
- **"Shifted ¥1,575 per ¥10,000" / "5,320 per 100,000."** In-sample normalised simulation outputs; the Abstract states them as findings.
