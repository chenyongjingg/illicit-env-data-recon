# Pre-response to the red-team reviews (Round 3)

Date: 2026-12-24. Companion to `redteam_review.md` (three independent reviewer contexts: R1 ML/spatial, R2 criminology/governance, R3 statistics/reproducibility). This file records, for each deduplicated issue, what was changed in the manuscript and supporting materials and what remains a human task.

## Issue 1 — Dose confound (directional vs random) [R1-M2, R3-M1]

**Reviewer point.** Directional arms poison 45–53% of vulnerable cells versus ~10% under the all-cell random arm; the 38.7 pp contrast mixes targeting with a 4.5–5.3× dose. The EXP-9 targeting curve is collinear with dose.

**Action.** Added EXP-22 dose-matched controls (in-sample, 300 trees, same index sets): (i) lowering the same number m of *non-vulnerable* cells (targeting control); (ii) contaminating the same m *vulnerable* cells with random sign (+δ/−δ; direction control at matched vulnerable-cell dose). Results at 10% contamination, δ = 2 °C: non-vulnerable targets 1.3% dropout; vulnerable random-sign 20.4%; directional 47.6% (directional − random-sign 27.2 pp; directional higher in 9/9 city–model configurations; BH q < 0.05). Budget shift: directional +¥1,575 vs random-sign −¥314 per ¥10,000 (population-weighted). The estimand is now stated in two parts: targeting the vulnerable set (random-all vs vulnerable random-sign) and systematic direction at matched dose (random-sign vs directional). EXP-9's targeting curve is relabelled as a dose–response in which precision and recall move together. Manuscript: Results ("Directional contamination..." §, robustness paragraph), Fig. 6, ED Table 18.

**Status.** Resolved in text and experiments. Residual caveat: the vulnerable set is defined from public population and NDVI, so "proxy" targeting is not a latent-variable exercise; stated in Limitations.

## Issue 2 — In-sample primary mislabelled as cross-validation [R1-M1, R3-M2]

**Reviewer point.** EXP-1 fits and predicts on the same rows; the text calls it randomly split CV; the matched OOF comparison is EXP-6 random-CV RF (68.1% vs 15.6%), not the spatial-block numbers.

**Action.** Added EXP-21: a five-fold out-of-fold version of the primary design with identical contamination index sets, 3 cities × 3 models × 4 rates × 3 arms × 30 draws (200 trees). The Abstract and Results now report the OOF result as primary and EXP-1 as a sensitivity; EXP-6's random-CV (68.1% vs 15.6%) and spatial-block (52.4% vs 15.8%) numbers are reported side by side. The Methods state explicitly that EXP-1 is in-sample (resubstitution); Limitation (e) says magnitudes are not strictly comparable across tree counts (150/200/300). The stale "36.4%" sentence was corrected to 35.3% (result file 35.26%).

**Status.** Resolved. The reference ranking (top decile of predicted LST) remains a modelled priority rule; clean-model accuracy statistics are reported with EXP-6 and the clean top-decile vulnerable counts are in the draws files.

## Issue 3 — Fig. 1b pooled the price and proceeds layers [R2-M1]

**Reviewer point.** "Base 4" ¥3,004 and "Expanded 10" ¥2,793 pool the two layers although the text says "never pooled".

**Action.** Fig. 1b redrawn: medians computed within layer only — price base 3 (¥2,585), price + expansion 5 (¥3,000), proceeds base 1 (¥3,432), proceeds + expansion 5 (¥108.5). The mixed ten-point median was removed from the text, Table 1, ED Table 1 and the figure. All "pooled" mentions removed.

**Status.** Resolved.

## Issue 4 — "Market/trade" language and fee-versus-price [R2-M1]

**Reviewer point.** Most price-layer numerators are ordinary service fees; no legitimate-fee counterfactual; curated sample.

**Action.** Abstract/Results now say "fees and illegal gains recorded for falsified compliance records" and "recorded payments, not an estimate of an illicit premium"; Discussion says "a priced, recurrent practice—a recorded market". The sample is described as enforcement-selected, and the 269 national automatic-monitoring cases reported by MEE (fines > ¥20 million by October 2022) are cited as context for selection. Limitation (c)–(d) add "no legitimate-fee counterfactual".

**Status.** Partly resolved (reframing). A systematic sampling frame and a legitimate-fee benchmark remain future work.

## Issue 5 — Simulated adaptation link and conflicting allocation figures [R2-M2]

**Reviewer point.** No falsified compliance record is observed entering a model; ¥1,575 (EXP-1/2) conflicts with ¥1,283 (EXP-10) for the same nominal rule.

**Action.** Root cause found: EXP-1's `budget_shift_per_10k` is a **population-weighted** budget share, while EXP-10's "uniform" was a count share. EXP-23 reran EXP-10 with EXP-1 contamination draws: at 10% contamination, population-weighted ¥1,575 (matching EXP-1), uniform per-cell ¥1,277, vulnerability-weighted ¥1,408; top-5%/20% uniform ¥1,424/¥1,143. The text now reports the rule-specific numbers together and never gives a single "uniform" figure equal to ¥1,575. The Abstract says "simulation-based experiments"; Discussion says "simulation-based sensitivity analysis, not an observation" and "the compliance layer is a plausible, not an observed, entry point".

**Status.** Resolved in text. The construct gap (certificates vs 1-km LST cells) is stated as an assumed mapping in Limitations (f).

## Issue 6 — Failed-gate fields, disputed role, 21 vs 18 compliance records [R2-M1]

**Action.** Disputed RED-INT-002 role excluded from counts: brokerage = 3 (one disputed, excluded). Environmental-monitoring compliance cases = 18 of 21 (14 vendor, 4 insider; the other 3 are weather-data acquisition). All structural counts are marked exploratory (LLM-coded; role κ 0.52, tier 0.65). EXP-12 reports Fleiss' κ across four prompt variants: 0.93 asset type, 0.79 environmental link, 0.88 cross-validation; 0.31–0.62 for the other seven fields (mean across fields 0.60; mean pairwise Cohen's κ 0.61). Human double coding remains in HUMAN_TASKS.

**Status.** Resolved in text; human validation outstanding (cannot be automated).

## Issue 7 — Statistical reporting: bootstrap, pseudo-replication, EXP-8 multiplicity, ties [R3-M1, R3-minor, R1-minor]

**Action.** Headline intervals are now cluster bootstraps over the nine city–model configurations (2,000 resamples); Wilcoxon and Kruskal–Wallis are labelled descriptive consistency indices. EXP-23 provides paired audit-strategy contrasts over 90 city–draw units with bootstrap CI and BH q (residual vs random: +23.9 pp, 95% CI 22.8–24.7; 90/90 positive; q < 0.001; clustered: +15.0 pp, 90/90 positive). EXP-16 gives the variance decomposition (rate 46%, model 14%, δ 13%, city 10%, residual 18%; R² = 0.82; within-configuration draw variance 3% of total) and the random-effects pooled estimate (40.6 pp, 95% CI 30.6–50.5, τ² = 230, I² = 99.9%, 95% prediction interval 3.7–77.4) plus the 15 tie configurations (all ridge, Beijing 13 / Nanjing 2), rewritten as coarsened-denominator floor effects rather than "low shift and low rate". EXP-7's 150 vs 300 trees and the 2,000-resample bootstrap statement are now consistent.

**Status.** Resolved. A 300-tree EXP-7 rerun and buffered larger spatial blocks remain possible extensions.

## Issue 8 — Factual/consistency errors [R2-minor, R3-minor]

**Action.** "2004–2026" → coded years 2011–2026 (one case concerns 2004 conduct, stated); "from China" → 53 records = 40 documented Chinese cases + 2 Chinese press investigations + 11 market-index/Telegram/academic/non-China records; ED Table 4 title → 14 expansion entries, 13 new cases; Xi'an ¥762,000 → ¥3,432 per report everywhere (Fig. 1, Table 1, text); ED Table 1B denominator note corrected to (530,000/0.8)/205; Methods "36.4%" → 35.3%; EXP-7 ties explained; "costs as much as a square kilometre" removed and replaced by "units differ; no price comparison"; carbon contract now notes the amount is undisclosed.

**Status.** Resolved; `pipeline/reproduce_check.py` extended and re-run.

## Issue 9 — Detection conditions and certificate-to-cell mapping [R1-minor, R3-minor]

**Action.** EXP-14b evaluates all five audit strategies and residual AUC under clustered contamination; under clustering the residual score remains the best strategy (23.6% vs 8.0% random) but yields less than under independent contamination (32.9%), while local Moran improves slightly (11.5% vs 10.0%); AUC 0.71 vs 0.81. EXP-15 converts the audit yield into net benefit with explicit cost assumptions (¥50/200/500 per record; ¥200 → net +¥308 per ¥10,000 budget at 10% coverage for residual-score audit vs −¥68 for random; at ¥500 near zero). Limitations (f) states the assumed mapping and audit parameters.

**Status.** Resolved as a conditional analysis; real audit-cost data and the mapping remain to be validated.

## Issue 10 — Modular chain / four conditions / international generalisation [R2-minor]

**Action.** International comparison rewritten in two narrative paragraphs: "shows the same direction outside China (towards pass or under-reporting) though mechanisms differ … illustrative, not a sample"; conditions tied to the framework and cited literature; mechanism scores marked exploratory; Cummins added to the comparison (alleged violations, proposed settlement).

**Status.** Resolved in wording.

## Issue 11 — Human double coding; ethics; Zenodo [R2-M1, R2-minor]

**Action.** Cannot be automated. Listed in `HUMAN_TASKS.md` (Zenodo review and publish, IRB confirmation, human double coding). The manuscript keeps `[TODO: DOI]` and `[TODO: IRB …]` as the only placeholders, disclosed in `FINAL_CHECKLIST.md`.

**Status.** Human tasks.

## New negative-result evidence and second expansion (EXP-17, EXP-18)

- EXP-17: added MEE batches 4 and 12 and the Hebei 2025 release: 7 expansion documents, 14 entries, 13 new cases, one duplicate; total 53 records; 14/14 quotes verbatim. Yantai 2026 PDF was damaged and WeChat mirrors required verification; both excluded, not bypassed.
- EXP-18: second same-day Ahmia snapshot: identical match counts for all 15 queries, mean top-10 overlap 7.8/10; eight extra query variants returned 0–100 hits with no environmental-purpose listing in the top 10; two further candidate Telegram channels returned no messages. Described as two snapshots, not a trend.

---

## Round 4 additions — two pre-responses

### "Why are the results verifiable without human coding?"

The main results do not rest on the interpretive labels that would need human coders. The record fields used in the Abstract and main text are source-verbatim (Tier 1 in `data/field_tiers.md`): record identifiers, source type and URL, amounts, quantities, dates, penalties, sentences and documented conduct. Each reported case number is registered in `validation/claim_traceability.csv` (58 rows: 50 anchored to a verbatim quote, 4 derived arithmetic, 4 aggregate counts) with record ID, doc ID, character span in the stored snapshot text, snapshot URL and SHA-256; `pipeline/traceability.py` re-checks value ↔ data file ↔ quote ↔ snapshot at run time (`validation/traceability_report.md`, 58/58 PASS, 100%). Experiment numbers are reconciled separately by `pipeline/reproduce_check.py` (146/146 PASS). The LLM-coded interpretive fields (transaction role, chain tier, actor type, mechanism scores) are reported only as exploratory tabulations (Extended Data Tables 13 and 21) and are not evidence for any main result; the human double-coding protocol in `human_coding/` is offered for future validation of those fields only.

### "Why is the pooled effect reported when I² = 99.9%?"

The main result is stated as direction consistency first: the directional-minus-random contrast is positive in 9 of 9 city–model configurations, and the pooled random-effects difference is 40.6 pp (95% CI 30.6–50.5; τ² = 230). High heterogeneity (I² = 99.9%; 95% prediction interval 3.7–77.4 pp) is disclosed in the same sentence and is why the single number is reported as a configuration-level mean with its interval (55.5%, 95% CI 37.4–72.4) rather than as a point claim. The variance decomposition in Extended Data Table 16 shows that most of the variance is systematic and interpretable — contamination rate 46%, model class 14%, shift 13%, city 10%, residual 18% — and within-configuration draw variance is 3% of total; i.e. the magnitude depends on the rate, model and shift (as expected for a dose–response), while the sign does not. We therefore claim a robust sign and a setting-dependent magnitude, not a universal effect size.

---

## Round 5 additions — two pre-responses

### "Does the asymmetry survive larger spatial blocks and training–test buffers?" (EXP-25)

Spatial-block cross-validation was extended to blocks of 10 and 20 km and to training–test buffers (2.5 or 5 km: training cells within the buffer of any test-fold cell are excluded). Six variants (5 km; 5 km + 2.5 km buffer; 10 km; 10 km + 5 km; 20 km; 20 km + 5 km), 3 cities × 3 models × 30 draws at 10% contamination and δ = 2 °C with the EXP-6 protocol and seeds: the 5-km variant reproduces the EXP-6 spatial-block arm exactly (540 matched draw rows; maximum absolute difference 0.0 percentage points). The directional-minus-random contrast is positive in **9 of 9 city–model configurations in every variant**, with a contrast range of 23.0–39.7 pp. It is smallest for 20-km blocks with a 5-km buffer: directional 38.8% against random 15.9% (contrast 23.0 pp, 95% CI 14.4–31.2), versus 45.4% against 11.3% (34.1 pp) for 5-km blocks without a buffer. Adding buffers reduces the contrast (10 km: 31.8 → 25.8 pp; 20 km: 39.7 → 23.0 pp) and random dropout rises for larger blocks; we report this attenuation in Limitations (e) and Extended Data Table 26. The sign is robust; the magnitude does not transfer unchanged to landscape-scale extrapolation.

### "Are the dose-matched controls out-of-fold or only in-sample?" (EXP-26)

Both. The two EXP-22 controls (the same number of non-vulnerable cells lowered; the same number of vulnerable cells shifted ±δ at random sign) were re-run under the out-of-fold protocol of the primary analysis (EXP-21: 5-fold random CV, KFold shuffled by draw, 200 trees, contamination acting on training-fold labels only, identical folds and seed keys), with contamination index sets identical to EXP-22's in-sample controls. Out-of-fold arm means at 10% contamination: directional 55.5%, non-vulnerable targets 3.9%, random-sign 20.0% (random contamination 12.4%). Directional minus random-sign is 35.5 pp (95% CI 23.9–46.9; 9 of 9 configurations) and directional minus non-vulnerable 51.7 pp (34.5–68.2; 9 of 9); the budget-shift contrast for directional minus random-sign is +¥2,082 per ¥10,000 (891–3,402; 9 of 9). The main text now reports these out-of-fold controls (Extended Data Table 25); the in-sample EXP-22 values (47.6%, 20.4%, 1.3%; 27.2 pp; Extended Data Table 18) are kept as secondary counterparts in the same sentence. A separate exploratory check (EXP-27) corrupts validation-fold rather than training-fold labels: apparent validation RMSE rises by 0.150 °C, the validation-selected model changes in 6% of city–draw units, and refitting on the corrupted labels still removes 65.1% (directional) versus 13.5% (random) of vulnerable cells from the top decile (Extended Data Table 27, Limitations d).
