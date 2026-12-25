# Nature Cities red-team review 1 — urban science

**Verdict.** As it stands I expect this to be declined at editorial triage at Nature Cities, on scope rather than quality: a careful environmental-compliance case study with a simulation attached, where the city is largely the substrate. The rebuild is the right direction, but lacks a defensible measure of heat and an external criterion for "priority". (Reviewed `manuscript_ns/manuscript_ns.md`; rebuild list is context.)

## 1. Top three likely editorial-decline reasons

**D1. The city is the substrate, not the question.** The empirical core is 53 compliance records (40 Chinese cases; Table 1A), "an enforcement-selected, non-systematic sample from one jurisdiction" (Limitations c). The urban evidence is simulated: "In simulation-based experiments on Landsat 8 and GHSL data (3 cities, 3 model classes, 30 draws)" (Abstract). It concedes: "no falsified compliance record was observed entering a planning model in our corpus" (Discussion); "the mapping from a falsified certificate or report to a 1-km training label is assumed" (Limitations f). All three cities are Chinese.

**D2. Every joint from record to heat plan is assumption.** The simulation swaps in a land-surface-temperature label for a 1 km cell, never observed. Also declared: "The link to adaptation is a simulation-based sensitivity analysis, not an observation"; "Actual budget schedules are not public" (EXP-2); "no legitimate-fee counterfactual exists, so the illicit premium is unobserved" (Limitations c). It reads as hypothetical contamination of a hypothetical planner by records of another kind — the decline letter.

**D3. A descriptive case series, plus one Results section that is a null.** Price-layer medians rest on 5 points, proceeds-layer on 5 (Table 1B: base 3 and 1), "recorded payments, not an estimated illicit premium"; the international comparison is "illustrative, not a sample". "No evidence of a training-data market in accessible channels" is 15 Ahmia queries and two same-day snapshots — "not evidence of absence". "Coding was performed by language-model coders without human coders" (Limitations b).

## 2. Two additional experiments beyond the planned list

**E1. Define heat with more than one clear-sky afternoon.** Priority is "predicted LST" from one Landsat 8 scene per city, on mismatched dates: 2 May 2021 (Beijing), 29 April 2021 (Shanghai), 1 August 2021 (Nanjing) — two spring scenes, one summer, daytime only; any city-typology contrast (EXP-28) inherits that confound. Rebuild each grid from multiple warm-season scenes, plus night-time temperature (MODIS, public) or air temperature; repeat the primary contrast. If it holds only for one mid-afternoon date, the headline is an artefact.

**E2. Give "priority" an external criterion.** Nothing shows the clean top decile is what a city would choose. Validate it against (i) an independent published heat-vulnerability index and (ii) a municipal greening/cooling project list, in at least two cities, preferably non-Chinese. Diagnostic: in `experiments/EXP-21/results/draws.csv` (`clean_vuln_in_top`), Beijing's clean top decile holds on average 3–10 of 288 vulnerable cells (~1–3%), so 10% directional contamination removes ~0.7–2.6% of all Beijing vulnerable cells against ~18–21% in Shanghai; "55.5%" is a share of a small conditional subset. Because vulnerability uses the model's own predictors, only an external criterion checks it.

**Planned list.** EXP-34 is the right answer to the assumed record→label link; call it scenarios. EXP-29 needs a vulnerability index not built from the model's features; report EXP-28 even if null.

## 3. Is "cities are only the setting" fair?

Largely yes. The outcome objects are urban: vulnerable cells defined by population and vegetation, a planting/cooling list, "vulnerable residents dropped per 100,000 residents". It is fair because the city has no causal role: any spatially autocorrelated target would run through the same machine. "Planting priority is predicted LST" from NDVI, built-up fraction, population and coordinates; the planner is a top-decile ranking at a uniform ¥10,000 per cell; nothing from urban heat science (night-time heat, air temperature, health), urban governance (which agency decides, on what list, under what procurement) or urban form (canyon, canopy, tenure) enters. The Introduction's hooks — green gentrification, data justice — never enter the design: vulnerability has no age, income or tenure dimension, so the displacement risk it cites (refs 2, 9, 10, 11) cannot appear. The rebuild answers it only if urban terms are in the design; the "urban adaptation data supply chain" Fig. 1 must mark observed and scenario arrows.

## 4. Items the authors can handle automatically this round (ranked)

1. **Denominator and city range.** From `draws.csv` (`clean_vuln_in_top`): report, per city, the clean top decile's vulnerable cells as a share of all vulnerable cells, and the share of all vulnerable cells removed. Replace the pooled "40.6 pp (95% CI 30.6–50.5)" with the observed city range (Nanjing ridge 11% to Beijing RF 94% at 10%), which I² = 99.9% announces; write "three cities × three models", not "9 of 9 configurations".
2. **Two contradictions the audits missed.** EXP-4 says "adds 11 new cases from four official sources (12 entries, one duplicate)"; EXP-11/EXP-17, Results and ED Fig. 4 say seven documents, 14 entries, 13 new cases. "The PRISMA-style flow is in Extended Data Fig. 1" points to the supply-chain network; PRISMA is ED Fig. 4. `numbering_audit.py` passes: it checks numbering, not referent.
3. **State scene dates and season in the main text**; if grids are rebuilt, match season along the EXP-24 STAC route.
4. **Reword the Abstract price range** ("from 53 coded public records" is computed on 5 price-layer and 5 proceeds-layer points; Table 1B) **and compress the negative-market section** to a paragraph: a bounded null occupying a Results heading.
