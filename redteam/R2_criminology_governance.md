# R2 — Environmental criminology and governance review

## Summary judgement

The paper asks an important question — how falsified compliance records are produced and what that could mean for adaptation allocation — and combines enforcement documents with a simulation. As written, the claims outrun the evidence: the 51 records are an enforcement-selected sample, not a market; the "prices" are service fees and enforcement totals, not illicit premia; the separation rule is violated in Fig. 1b; the supply-chain counts rest on failed-gate fields with no human coding; and the adaptation experiment poisons satellite labels that no compliance record is shown to enter. I recommend rejection in present form; a reframed, human-validated, narrower paper could be considered.

## Major concerns

**Major concern 1 — The records establish neither a market nor defensible unit prices, and the supply-chain counts rest on fields that failed the pre-specified gate.**

*Claim.* The Abstract reports "51 coded public records from China (2004–2026; 40 base records, 11 expansion cases)" showing that "falsified compliance records trade at quantifiable prices: ¥170–¥18,576..."; Results ("A layered price schedule...", ¶1) say the layers are never pooled; Discussion ¶1 concludes "the records show a market rather than isolated deviance."

*Evidence.* Ten points exist (four base, six expansion): base price n = 3 (Shenzhen ¥170; Xiamen ¥2,585; Nanjing ¥18,576), base proceeds n = 1 (Xi'an ¥3,423); expanded medians are ¥3,000 and ¥108.5 (Table 1B). But Fig. 1b shows medians of ¥3,004 ("Base 4") and ¥2,793 ("Expanded 10"), pooled across layers because those groups contain 3 + 1 and 5 + 5 points; the plotting code labels them "mixed layers" (`mixed_four_median` = 3,004.4).

Most price-layer numerators are ordinary service fees: Shenzhen's ¥340,000/≈2,000 = ¥170 is average examination revenue; Nanjing's ¥1,579,003 is "检测总费用", treated by the court as illegal gains yet classed as "price"; Xi'an's "违法所得" is "proceeds"; Guohuan's ¥664,900 is "涉案金额". These are legal labels, not an economic split. No legitimate-fee counterfactual is given, so the illicit premium is unobserved. Medians average a per-vehicle certificate (¥170), a per-vehicle substitute test (¥3,000) and monitoring reports (¥2,585–18,576).

The sample is curated: 269 automatic-monitoring cases were investigated by October 2022, yet the corpus is 51 records from 103 snapshots of MEE "typical cases."

Modular-chain counts (28 supply/5 demand/4 brokerage/3 full chain; 22/11/7 tiers) come from role and tier, which scored κ = 0.52 and 0.65 (Methods, "Screening, records and coding") and failed the gate (3/10 fields). "The 21 base environmental-monitoring records ... share one configuration" is contradicted by the paper's own 15 third-party/4 insider/2 unstated breakdown and by inclusion of RED-SEC-004/005/006 (weather-data acquisition), leaving 18 compliance records. RED-INT-002's disputed role is still counted in "four on brokerage," contrary to "excluded from primary summaries."

*Why it fails.* Selected fee totals are not market prices; the figure violates the paper's separation rule; the structural result uses failed fields without human validation.

*Fix.* Reframe as "recorded fees and illegal gains in enforcement cases"; drop "market/trade"; separate the layers in Fig. 1b; report stratified per-product ranges and no pooled median; benchmark legitimate fees; report adjudication status; use a systematic sampling frame; human-code the corpus.

**Major concern 2 — The compliance-to-adaptation link is simulated, not observed, and the bounded null is over-read.**

*Claim.* The Abstract says contamination "removed 47.6% of vulnerable neighbourhoods from a priority list ... and shifted ¥1,575 per ¥10,000 away from them"; Discussion ¶3 says "the link to adaptation runs through the record, not through a hypothetical black market" and "the record is a market commodity before it is a model input."

*Evidence.* Results concede "no falsified record was observed entering a planning model in our corpus." The poisoned labels are Landsat 8 LST (with NDVI, population, built-up); compliance records are monitoring reports, emission certificates and carbon accounts. No model, programme or procurement document is shown to ingest them. δ = 2 °C is assumed; "10%" brackets 7.2% and ≤~27%; 1-km cells become "neighbourhoods" in the Abstract; EXP-2 calls a "uniform per-cell budget" a "population-weighted share"; the same nominal uniform top-decile rule gives ¥1,575 (Results ¶2, Fig. 4) and ¥1,283 (EXP-10); the threshold arm (62.3%) exceeds the directional arm (47.6%) but is omitted from the Abstract.

The negative result is 15 Ahmia queries, two Telegram channels (ED Table 3: "planned 50+ not reached"), no e-commerce listings, one day, no repeat (Limitations a, h): a null on public indexed supply, not demand or private channels.

*Why it fails.* Construct mismatch (satellite labels versus compliance records); the risk chain is asserted; a bounded null cannot "locate" the threat.

*Fix.* Recast as a hypothetical sensitivity analysis (say so in the Abstract); remove "shifted ¥1,575" as a finding; audit actual adaptation-priority models/procurement for compliance inputs or drop the link; reconcile the allocation figures; repeat retrieval, disclosing planned versus covered channels.

## Minor concerns

1. **Counts and arithmetic.** "2004–2026" is unsupported (earliest coded year 2011); "from China" includes RED-INT-001 (US FTC) and RED-INT-002 (arXiv); ED Table 4 is titled "40 base records + 10 expansion entries" but has 12 expansion rows and 11 new cases; the Xi'an ¥762,000 refinement gives ¥3,432, not ¥3,423; ED Table 1B's "(205/0.8)" should be (530,000/0.8)/205.

2. **Ethics and legal status.** Ethics is "[TODO: IRB exemption number / institutional approval]" and Zenodo "[TODO: DOI]." Compliance was post hoc "against the amended allowlist," with one unexplained mobile-number hit. Chinese records are called "falsified" without the alleged/suspected/convicted distinction applied internationally; "confiscated proceeds" covers reported illegal gains; firms should carry adjudication status.

3. **International comparison and framing.** ED Table 7 statuses are mostly accurate (plea, alleged, preliminary, proposed settlement). The five cases are illustrative and mechanistically heterogeneous (defeat devices, a state insider, a verifier, allowance-seeking demand), so "not China-specific" and "the same everywhere" overgeneralise. The "four scope conditions" and "four mechanisms" are said to be "proposed" without citation; failed-gate mechanism scores are still narrated in Discussion ¶1.

## Most likely requested additional experiment or evidence

Execute the frozen human double-coding protocol (`human_coding/`) on all 51 records: two independent human coders blind to LLM labels and to each other, pre-registered adjudication, per-field κ for role, tier, actor type, price/quantity and layer. Re-derive Table 1, price medians and modular-chain counts from human labels. If the gate (κ ≥ 0.75 on ≥80% of fields) still fails, delete the affected claims rather than relabel them exploratory.

## Claims that are NOT verifiable or over-claimed

- "51 coded public records from China (2004–2026)": 2004 unsupported; two base records non-China; only 40 reliability-coded.
- "Falsified compliance records trade at quantifiable prices" / "the records show a market": selected fee totals; premium unobserved.
- "Never pooled": Fig. 1b's ¥3,004/¥2,793 are pooled; the ordering statement compares layers.
- "Removed 47.6% ... shifted ¥1,575": simulated cells, assumed δ, no observed pipeline; conflicts with ¥1,283.
- "Locates the threat at the compliance layer rather than the training-data layer": null from two Telegram channels, no e-commerce, one day, no repeat.
- "Carbon contracts price the value of a permit in writing": RED-REG-001's amount is undisclosed.
- "Costs as much as a square kilometre": different units, 0.07–37× range.
- "The supply chain is modular": failed role/tier fields; 21 includes three weather-data cases.
- "Four scope conditions": uncited, uncoded, necessary not sufficient.
- "Not China-specific" / "same everywhere": five heterogeneous cases.
- "Pre-specified" protocol and gate: no registration/timestamp.
- IRB approval and Zenodo DOI: placeholders.
