
## Acknowledgments

We thank the open data providers: the U.S. Geological Survey and Microsoft Planetary Computer (Landsat Collection 2 Level-2), the European Commission Joint Research Centre (Global Human Settlement Layer R2023A, via the JRC mirror on AWS Open Data) and OpenStreetMap contributors (Overpass API; ODbL).

**Funding.** This research was supported by the National Social Science Fund of China, Youth Program (25CSH113).

**Author contributions.** Conceptualization: Y.C., Z.X., S.Z. Data curation: Y.C., Z.X. Formal analysis: Y.C., Z.X. Investigation: Y.C., Z.X., S.Z. Methodology: Y.C., Z.X. Writing – original draft: Y.C., Z.X., S.Z. Writing – review and editing: Y.C., Z.X., S.Z. All authors approved the final manuscript.

**Competing interests.** The authors declare no competing interests.

**Data and materials availability.** The de-identified record-level dataset (53 records: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records — and 13 new expansion cases; the 14 de-duplicated expansion entries include one duplicate refinement), codebooks, arbitration decisions, layered price tables, the 1-km cell tables of all 13 cities with scene identifiers, acquisition dates and provenance hashes (and 500-m grids of the five new cities), OpenStreetMap facility inputs, archived cell-level inputs and all analysis scripts are openly available in the GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0). A DOI-bearing Zenodo archive of this release is reserved: [TODO: DOI]. Raw third-party web pages and the raw satellite and GHSL rasters are not redistributed (`NOT_REDISTRIBUTED.md`); retrieval metadata and SHA-256 hashes are retained. `run_all.py` rebuilds every table and figure from the stored data; the environment is recorded in `requirements.txt` and each experiment's `run_metadata.json`. The three original cities' cell tables are additionally deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`; recorded there as restricted access). No new data were generated for this study beyond the derived tables listed here and the public inputs named.

## Figure captions

![Fig. 1](figures/Fig1_supply_chain_concept.png)

**Fig. 1 | Record fraud as supply-chain crime: the illicit market for environmental compliance records and its propagation into public allocation.** Conceptual map. Solid arrows and boxes with a Tier-1 tag are supported by source-verbatim record fields (source type, amounts, quantities, documented conduct, enforcement trigger; EXP-39); dashed boxes are interpretation or scenario. (1) Regulated demand: facility or vehicle owners need a passing record; the demand side is carried by case narrative, not by a structured field. (2) Third-party supply: testing, operations-and-maintenance and consulting firms, subcontractors and internally split roles. (3) Technically complete fabrication: sampling that does not occur, back-calculated analysis, fabricated times or locations, cheat devices, recycled software identifiers. (4) External detection difficulty: the record passes its own checks; detection uses independent streams. (5) Repeat offending and institutional lag. (6) Scenario link (simulation-based, not observed): a directional "compliance-pass" label shift of 2.0 °C at 10% of cells, mapped from OpenStreetMap facilities to 1-km cells through a 1–5 km kernel, reaches a priority list and a budget. Green: countermeasures evaluated (residual-risk audit, repair, cross-city budget). Numbers refer to Figs. 2–6.

![Fig. 2](figures/Fig2_price_supply.png)

**Fig. 2 | Recorded payments and the supply chain.** (a) Unit payments by evidence layer: fee layer (fees, receipts, contract prices) and proceeds layer (recorded illegal gains), base and expanded points, log scale; the two layers are never pooled. (b) Supply-chain roles and detection points from coded records (Shenzhen scale market; Nanjing high-value market). Sources: Table 1; Tables S1–S4.

![Fig. 3](figures/Fig3_crime_script.png)

**Fig. 3 | Crime-script stages from source-verbatim evidence.** Three cases: Shenzhen Longgang (vehicle-emission certificates, scale market), Nanjing (monitoring reports, full-chain fabrication with repeat offending, as the main case; RED-CRT-007) and Linfen (contrast: public demand, insider interference with national monitoring stations; RED-CRT-001). Each stage is shown with a verbatim excerpt from the stored evidence packet (all 20 excerpts verified as exact substrings; Table S35); empty cells mean the stage is not stated in the retrieved source. No interpretive scoring is used.

![Fig. 4](figures/Fig4_propagation.png)

**Fig. 4 | From falsified record to public allocation model.** (a) Facility-to-grid mapping scenarios from OpenStreetMap sites: median directional dropout of vulnerable cells (bars), share of the poisoned dose landing on vulnerable cells (labels) and the random-mapping null (dotted line); the 2-km buffer (orange) is the main scenario. (b) Threshold inversion: directional-minus-random contrast as a function of the assumed shift δ (0.5–3 °C; mean over rates, in-sample sweep) for 8 cities × 3 model classes; the contrast appears at δ = 0.5 °C in 19 of 24 configurations (Table S38). (c) City-level contrast in vulnerable-cell dropout at 10% contamination for 13 cities (out-of-fold; three model classes; 30 draws); marker size, number of 1-km cells; grey, Athens (clean list with no vulnerable cell; contrast zero). Sources: Tables S28, S30, S38.

![Fig. 5](figures/Fig5_allocation.png)

**Fig. 5 | Allocation consequences and institutional buffers.** (a) City-level directional-minus-random contrast at 10% contamination for 13 cities (dots: three model classes; bars: city means); Athens at zero. (b) Dropout of vulnerable cells for the heat-only priority rule and three multi-objective rules (heat-led, equal, equity–green): bars are city medians, dots the 13 cities (directional, red; random, grey); the fraction above each pair is the number of cities with a positive directional-minus-random contrast. (c) Population-weighted mean change in predicted heat by population-density quintile (quintile 5 = densest; directional, random, threshold). Sources: Tables S28, S29, S31.

![Fig. 6](figures/Fig6_repair_budget.png)

**Fig. 6 | Detection, repair and cross-city audit governance.** (a) List recovery after a 10% residual-risk audit for four repair arms (random forest, 13 cities): bars are means, ticks the minimum and maximum across cities; re-measure and drop need audit flags, trimmed retraining does not. (b) Poisoned labels detected against audit coverage (1–30% of 13,851 cell labels) for four allocation rules (equal, risk-weighted, equity-weighted, combined) and random audit. (c) Net return (recovered misallocated funds minus audit cost) against coverage at assumed costs of ¥200 (solid) and ¥500 (dashed) per audited label. Sources: Tables S32–S33.

## Table 1 caption

**Table 1 | Coded records and compliance unit prices, with fee layer and proceeds layer separated.** (A) Records by asset type (40 base records and 13 new expansion cases). (B) Compliance unit prices by evidence layer (amount ÷ quantity; derived by the authors; the fee layer and the proceeds layer are never pooled). Denominators are as reported; Xiamen bank receipts are a lower bound on fees, so its unit price is an upper bound; Zhongshan's ¥86,000 per environmental-impact-acceptance package is a project fee, not a per-report price, and is excluded from medians. Sources: `data/records_final.jsonl`, `data/expansion_records.csv`, `experiments/EXP-4/results/unit_price_points_expanded.csv`, `data/price_layers_unit.csv`.

## Supplementary Materials

**Supplementary Text** — detailed protocols of the robustness experiments and earlier analyses (EXP-1 to EXP-27; 4,473 words).
**Figs. S1–S8** — S1 supply-chain co-occurrence network; S2 targeting, direction and contamination geometry; S3 allocation misallocation (original three cities; 1 km vs 500 m); S4 retrieval, screening and coding flow; S5 clean-list vulnerable coverage by city; S6 city traits and magnitude; S7 spatial scale (1 km vs 500 m); S8 crime-script verbatim excerpts (same content as Fig. 3 in table form).
**Tables S1–S38** — S1–S27: earlier analysis tables (prices; record partitions; EXP-4 to EXP-27 results); S28: 13-city sample and typology; S29: multi-objective rules and spatial scale; S30: facility-to-grid mapping; S31: equity indices; S32: detection and repair; S33: cross-city audit budgets; S34: Tier-1 evidence audit of the frame (EXP-39); S35: crime-script verbatim quotes and sources (EXP-39); S36: disclosure comparison of five non-China cases (EXP-40); S37: legitimate-fee comparator (EXP-38); S38: threshold inversion of the shift sweep (EXP-28 threshold).
**Data S1–S10** — source data for Figs. 2–6 (CSV): unit-price points; EXP-28 city summary; EXP-34 mapping summary; EXP-29 multi-objective summary; EXP-36 quintile summary; EXP-35 repair summary; EXP-30 allocation and link summaries; EXP-39 node audit and crime-script quotes; EXP-40 disclosure table; EXP-28 threshold table.
