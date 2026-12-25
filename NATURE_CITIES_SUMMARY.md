# NATURE CITIES SUMMARY — Round 7 (branch `nature-cities`, baseline tag `pre-nature-cities` = `b5a7320`)

Date: 25 December 2026. Science content: observed evidence (53 coded compliance records and their recorded payments) kept separate from scenario analysis (simulations on Landsat 8/9 and GHSL grids). The frozen Nature Communications manuscript (`round3`, `pre-nature-cities`, `nc-revision`) is untouched.

## 1. What changed relative to the frozen NC version

| item | frozen NC version | Nature Cities build |
|---|---|---|
| title | Pricing environmental compliance: data fraud and the integrity of climate-adaptation investment (101 chars) | Data integrity as urban adaptation infrastructure: falsified compliance records and the allocation of cooling investment (120 chars; 2 shorter options in `manuscript_cities/title_options_cities.md`) |
| abstract | 147 words | 150 words; first sentence on city cooling investment; new numbers (13 cities, 12/13, 43.0 pooled, 65% mapping attenuation, 32% detection, 20% recovery, ¥0.76 million) |
| main text | 3,356 words (Intro–Limitations) | 3,427 words (Intro–Limitations; limit 3,500; Methods 1,626 words + Supplementary Methods 4,473 words carried from the frozen protocols) |
| cities | 3 Chinese cities | 13 cities, four continents: 3 original + 5 archived Chinese + 5 new (Phoenix, Delhi, Singapore, Athens, Berlin) |
| corrected error | Abstract/Results attached the in-sample EXP-7/EXP-16 pooled 40.6 pp (95% CI 30.6–50.5; I² 99.9; PI 3.7–77.4) to the out-of-fold arm | OOF pooled contrast for the original three cities 43.0 pp (95% CI 29.0–57.0; I² 99.8; PI −9.0 to 95.0); 40.6 is not reported as out-of-fold |
| corrected error | Methods EXP-4: "adds 11 new cases from four official sources (12 entries, one duplicate)" | Methods now say 13 new expansion cases from seven official documents (14 entries, one duplicate refinement) |
| corrected error | Limitations (c): "53 records … from one jurisdiction, 11 of them … non-China" | 40 Chinese enforcement or judicial cases; 11 other records and two press investigations are not a sample |
| figures | 5 main (price layers, supply chains, dose-response, detection, cost-recovery) | 5 main: Fig. 1 supply-chain concept; Fig. 2 price layers + supply chains (old Figs 1–2); Fig. 3 city typology; Fig. 4 decision rule / mapping / scale; Fig. 5 repair / budget |
| Extended Data | Tables 1–27, Figs 1–4 | Tables 1–27 carried over + Tables 28–33 new; Figs 1–4 carried over |
| classification | one pooled headline | city typology (direction vs magnitude vs pre-condition), multi-objective rules, mapping scenarios, detection–repair, cross-city budget |

## 2. Experiments — hypothesis, key numbers, where

### EXP-28 | City typology (P0)
- **Hypothesis.** The directional ("compliance-pass") contamination effect on vulnerable cells holds across cities of different climate, size and green supply; city traits may change its magnitude.
- **Data.** 5 new cities built with the unchanged archived pipeline (Landsat 8/9 C2 L2 + GHSL R2023A epoch-2020 30 arc-second from the official JRC mirror on AWS Open Data `s3://jrc-ghsl`; JRC tile portal was down on 2026-12-25): Phoenix 1,291 cells (2021-08-27, 0.00% cloud), Delhi 1,345 (2021-04-01, 0.03%), Singapore 400 (2021-06-17, 14.10%; six same-city scenes evaluated), Athens 743 (2021-08-10, 0.00%), Berlin 834 (2022-06-24, Landsat 9, 0.20%; 2021-07-15 scene retained 291 cells → fallback). 5 archived Chinese cities (Hangzhou, Hefei, Wuhan, Xi'an, Zhengzhou) from `_archive_sciencedb`. Total 13 cities. Provenance in `experiments/EXP-28/results/cities/*/provenance.json`; plan in `experiments/EXP-28/SITE_PLAN.md`.
- **Out-of-fold protocol (EXP-21 spec) on 10 extra cities × 3 model classes × 4 rates × 3 arms × 30 draws:** 10,800 rows (`experiments/EXP-28/results/oof_draws.csv`).
- **Key numbers (10%).** Contrast (directional − random dropout of vulnerable cells from the clean top decile): positive in **12 of 13 cities** and **36 of 39 configurations**; city-level range 18.9–59.6 pp (median 24.9); pooled random-effects over the 9 original-city OOF contrasts **43.0 (95% CI 29.0–57.0; I² 99.8; PI −9.0 to 95.0)**; over 36 non-degenerate configuration contrasts 31.0 (25.9–36.1). **Athens: clean top decile contains 0 of 163 vulnerable cells** (their mean LST 44.3 vs 46.1 °C) → contrast 0 by construction. Clean-list vulnerable coverage uneven: 68/304 Shanghai, 59/234 Phoenix, 56/185 Berlin (RF), 6/288 Beijing, 7/67 Singapore, 2/299 Delhi RF (38 ridge). Traits (n = 13, descriptive): Spearman ρ 0.51 n_cells (perm p 0.08), −0.54 mean LST (0.06), 0.45 pop density (0.12), −0.28 NDVI (0.36).
- **δ × rate sweep (EXP-7 spec) on the five new cities:** 360 configurations — 253 positive, 104 tied, 3 negative (most −0.33 pp); city-level cells 96 positive / 24 tie / 0 negative of 120 (`experiments/EXP-28/results/sweep_draws.csv`, 21,600 rows; `sweep_headline.json`).
- **Manuscript.** Results "A city typology of falsification sensitivity"; Fig. 3; Extended Data Table 28; Methods "City grids and the 13-city sample"; Limitations (c).
- **Status.** complete. Not done: multi-scene / multi-date heat definition per city (red-team wish; only the frozen EXP-24 four-date/landsat-9 Nanjing check exists); external priority list benchmark.

### EXP-29 (+ EXP-36) | Multi-objective priority and spatial scale (P0)
- **Hypothesis.** Multi-objective priority (heat × population × green supply) changes—possibly reduces—the falsification effect; 1 km vs 500 m (MAUP) does not reverse it.
- **Design.** Composite w_H rank(pred LST) + w_P rank(pop) + w_G (1 − rank(NDVI)); weights heat-led 0.5/0.3/0.2, equal, equity–green 0.2/0.4/0.4; OOF protocol, 13 cities × 3 models × 30 draws, rate 10% (`experiments/EXP-29/results/mo_draws.csv`, 14,040 rows; `equity_draws.csv`). 500 m grids for the five new cities with the same scenes and inclusion rules (`experiments/EXP-29/cities500`; 1,648–5,118 cells), OOF rf + ridge (`results_500m/mo_draws.csv`, 3,600 rows).
- **Key numbers.** Heat-only: 12/13 cities, 36/39 configs positive, median dropout 33.0%. Composite: 13/13 cities & 39/39 configs positive for every scheme; median contrasts 21.4 (heat-led), 14.1 (equal), 6.2 (equity–green) pp; median dropout 26.6 / 20.0 / 10.4%; composite contrast lower than heat-only in 30 / 32 / 35 of 39 configs; Athens positive under composite. MAUP: 500 m contrasts for Berlin 19.3, Delhi 75.0, Phoenix 31.9, Singapore 30.3 pp vs 18.9, 35.3, 30.6, 21.7 at 1 km (medians 31.1 vs 26.1); Athens stays degenerate (rf clean top 0 vulnerable cells; ridge about 1, removed under directional).
- **Manuscript.** Results "Multi-objective priority rules and spatial scale"; Fig. 4a,c; Extended Data Table 29; Methods.
- **Status.** complete.

### EXP-34 | Facility → grid mapping scenarios (P0)
- **Hypothesis.** The record→label link is a spatial mapping; results should be robust in direction but attenuated in magnitude when a record influences cells around a facility.
- **Design.** OpenStreetMap industrial/facility sites (Overpass API, 2026-12-25; 196–4,279 sites/city; `experiments/EXP-34/results/osm_facilities.json`); scenarios: point, 1/2/5 km buffers, population-weighted & built-up-weighted diffusion (λ = 2 km, cutoff 15 km), uniform random null; facility-targeted poisoning to nominal dose 10%; OOF rf & ridge, 30 draws (5,460 rows).
- **Key numbers (rf median; ratio to direct 39.9%):** main **2-km buffer 26.2% (0.65), 48% of dose on vulnerable cells**; point 33.3% (0.80; nominal dose reached in only 3/13 cities, median 63 cells = 55% of m); 1 km 34.8% (0.78; 65%); pop diffusion 26.2% (0.64; 50%); built-up diffusion 20.2% (0.51; 38%); 5 km 17.8% (0.48; 37%); random-map null 10.7% vs random arm 11.0%; above random in 11–12 of 13 cities per scenario (exception Athens).
- **Manuscript.** Results "From falsified record to grid label"; Fig. 4b; Extended Data Table 30; Methods.
- **Status.** complete. No synthetic facility points were needed (all 13 cities returned real OSM sites).

### EXP-35 | Detection → repair → recovery (P0)
- **Hypothesis.** Residual-risk detection followed by re-measurement correction or robust retraining recovers part of the lost priority list.
- **Design.** Directional contamination 10%, δ = 2 °C, OOF rf 13 cities (plus gbm/ridge on the three original cities), 30 draws; residual score audit top 10%; σ = 0.5 °C, τ = 1.5 °C; arms none/drop/correct/down-weight/trimmed (+Huber for gbm/ridge); `experiments/EXP-35/results/repair_draws.csv` (3,030 rows; gbm/ridge merged from the corrected rerun).
- **Key numbers (rf, 13 cities).** Detection: mean recall 32% (11–53%), PPV median 99.8%, 3.0 audits per caught record. Recovery: re-measure correct 19.7% (median 20.5%, 7.7–32.0), drop 19.3%, down-weight 11.9%, trimmed (no audit) mean 7.8% / median 10.0% (positive 8 cities, zero 1, negative 3; −36.4 to +29.7; Athens undefined). Bias on vulnerable cells −0.87 → −0.56 (correct) / −0.58 (drop) °C. (gbm/ridge: correct 24.3% mean; huber 8.2%; trimmed −19.5% — secondary.)
- **Manuscript.** Results "Detection, repair and recovery"; Fig. 5a; Extended Data Table 32; Methods.
- **Status.** complete. Note: the first EXP-35 run had a coding error for gbm/ridge trimmed/huber arms (RF substituted / linear Huber for gbm); fixed and gbm/ridge rerun; RF (primary) unaffected.

### EXP-30 | Cross-city audit budget allocation (P0)
- **Hypothesis.** Where a programme can audit only a share of records across cities, allocation rule (equal, risk, equity, combined) changes detection, recovered funds and vulnerable population reached; costs assumed ¥50/200/500 per record determine net return.
- **Design.** Per-city residual-risk detection curves (13 cities × 30 draws; 13,851 records); F_total ∈ {1,2,5,10,20,30}%; four rules; objectives detected records, detected vulnerable population, recovered funds (budget shift per ¥10k × programme budget; ¥10k per priority cell); `experiments/EXP-30/results/allocation_summary.csv`, `pareto_frontier.csv`, `link_audit_repair.csv`.
- **Key numbers (F = 10%, 1,385 audits).** Residual audit detects 468 records (combined) / 451–471 across rules vs 117–120 under random audit; recovers ¥0.758 million (¥0.65–0.77m; combined +16% over equal shares ¥652,531); reaches 17% of vulnerable population (equity rule 18%, slightly more funds, fewer records). Net at ¥200/record positive for all rules up to F = 30% (combined +¥482,000 at F = 10%); at ¥500/record negative from F = 20% for every rule; at F = 10% all but equal-share stay positive. Link to EXP-35: re-measure correction recovers 19.7% of list positions at a mean audit cost of ¥21,277 per city at ¥200/record (9.3% recovery per ¥10,000), trimmed retraining needs no audit but is unstable.
- **Manuscript.** Results "Cross-city audit budgets" and Fig. 5b,c; Extended Data Table 33; Methods.
- **Status.** complete.

### EXP-36 | Equity indices (P1)
- **Hypothesis.** Falsification changes measured heat inequality and its group distribution beyond the list outcome.
- **Design.** Population-weighted Gini, Theil T with between/within decomposition by vulnerable status, Atkinson ε = 0.5/1 on predicted heat in kelvin; population-quintile mean changes; OOF 13 cities × 3 models × 30 draws (`experiments/EXP-36/results/equity_k_draws.csv`, 4,680 rows; `quintile_draws.csv`, 23,400 rows).
- **Key numbers.** Gini and Theil fall under directional contamination in 30 of 39 configurations (median change −1.8 × 10⁻⁴ and −1.1 × 10⁻⁶) and more than under random in 31 of 39; most-negative quintile is the densest in all 39 configurations (directional −0.68 °C vs random −0.20 °C): contamination makes the city look more equal while shifting budget away from the densest quintile.
- **Manuscript.** Results "Allocation consequences" (equity paragraph); Extended Data Table 31; Methods.
- **Status.** complete. (First EXP-29/36 equity run used predicted LST in °C, which is not a ratio scale; replaced by kelvin in EXP-36.)

### EXP-37 | Legitimate-fee comparator (P1, time-boxed) — attempted, stopped
- Two public procurement announcements were fetched and text-verified (2025 Wenchuan enforcement-monitoring service: ¥126 per monitoring indicator + ¥215 personnel + ¥255 vehicle; 2025 Bayuquan third-party testing: lump sum ¥950,000 + second lot, unit prices by provincial fee schedule). No per-report legitimate fee is published; constructing one would require assuming indicators/staff per report. Stopped; **no legitimate-fee counterfactual built**; limitation retained. Documented in `experiments/EXP-37/EXP37_NOTE.md` (URLs + page SHA-256).

### Not done (optional P2/P1)
- EXP-31 (supplier risk indicator from public procurement), EXP-32 (overlap with real municipal plans), EXP-33 (multi-period vulnerable-area stability) — not attempted (time; data access not established). Adaptive-adversary audit evasion (red-team request) — not modelled; noted in Limitations. Multi-scene heat definition and external priority-list benchmark — not done; noted.

## 3. Red team and data access
- `redteam/NC1_urban_science.md`, `NC2_env_ml.md`, `NC3_env_criminology.md`; consolidated `redteam_nature_cities.md` (three desk-reject risks; requested experiments; auto-handled items; two errors confirmed and corrected: OOF 40.6 mislabel; EXP-4 stale count).
- Access: Planetary Computer STAC available; JRC GHSL portal unavailable 2026-12-25 (maintenance page) → AWS Open Data `s3://jrc-ghsl` (official mirror): GHS_POP sha256 b6eec24c… (424,616,290 B), GHS_BUILT_S sha256 c622f778… (173,085,842 B); OSM Overpass API available.

## 4. Checks and package
- `pipeline/ncities_check.py`: 46/46 PASS (`validation/ncities_check_report.md`, `validation/ncities_claims.csv`).
- Frozen-track checks still pass on this branch: `reproduce_check.py` 170/170, `traceability.py` 58/58.
- Package: `submission_package_cities/` (docx + pdf + md of the manuscript; supplementary methods; 5 main + 4 ED figures; ED Tables 1–33; statements; cover letter; reviewers; pre-response; summary; manifest).
- Remaining human items: unchanged two (`HUMAN_TASKS.md`): publish Zenodo archive & backfill `[TODO: DOI]`; confirm institutional ethics self-determination.

## 5. Dual track
- Fallback: frozen NC version at tag `pre-nature-cities` (`round3`; `nc-revision` untouched). If Nature Cities declines at initial screening: small changes only → submit to *npj Urban Sustainability*. Do not submit the Nature Cities rebuild to npj Urban Sustainability.
- Nature Cities: this branch (`nature-cities`), `manuscript_cities/`, `submission_package_cities/`.
