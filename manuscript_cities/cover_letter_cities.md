# Cover letter — Nature Cities

**To:** The Editors, *Nature Cities*
**Date:** 25 December 2026
**Re:** Article submission — “Data integrity as urban adaptation infrastructure: falsified compliance records and the allocation of cooling investment”

Dear Editors,

We submit the above manuscript for consideration as an Article in *Nature Cities*. It asks a question that belongs to cities: city governments and national programmes allocate cooling investment — street trees, parks, cool roofs, cooling centres — through spatial data that rank neighbourhoods for heat, and those data are compliance records produced by regulated firms and their contractors. What happens to a city's priority map when those records are falsified and bought?

**Why this is urban research, not a generic analysis set in cities.** The object is the city's adaptation data supply chain: 1-km grids from Landsat 8/9 and GHSL for 13 cities on four continents, a 10% top-decile cooling priority list, vulnerable residents defined by population and vegetation, and the budget those lists direct. The city enters the design at four points. First, the damage is urban-form dependent: directional contamination removes vulnerable cells from a heat-based priority list in 12 of 13 cities and in every model class, but the magnitude varies threefold (18.9–59.6 percentage points; 43.0 pooled out-of-fold for the original three cities), and in Athens the heat-only list contains none of the city's 163 vulnerable cells — so cities differ in whether they are exposed at all. Second, the decision rule is a city choice: replacing the heat-only rule with multi-objective priority (heat, population, green supply) reduces how much vulnerable cells lose and restores a positive contrast in all 13 cities. Third, the record-to-cell link is spatial: mapping a falsified record through a 2-km facility buffer keeps the direction but halves the magnitude, locating the most sensitive assumption in urban geography (facility location) rather than statistics. Fourth, the consequence is distributional and the remedy is municipal: directional contamination lowers measured heat inequality while moving budget away from the densest population quintile, and a combined risk-and-equity audit allocation recovers more misallocated funds than equal shares and more vulnerable population than risk-proportional allocation.

**What the paper contributes.**
1. **A price for falsified compliance records** from 53 coded public records: recorded payments of ¥170–¥18,576 per report in the price layer and ¥30–¥6,430 in the proceeds layer; recorded payments, not an estimated illicit premium.
2. **A city typology** of falsification sensitivity (13 cities; out-of-fold; 3 model classes; 30 draws; δ × rate sweep replicated on the five new cities): direction robust where the clean list contains vulnerable cells, magnitude setting-dependent, pre-condition city-dependent.
3. **Decision rule, mapping and scale**: multi-objective priority; facility-kernel mapping scenarios from OpenStreetMap industrial sites; 500 m vs 1 km grids.
4. **A detection–repair–budget chain**: a 10% residual-risk audit detects 32% of poisoned records with 99.8% precision; re-measurement correction recovers 20% of lost list positions; a 10% cross-city audit budget detects 468 records and recovers ¥0.76 million at assumed costs up to ¥200 per record.

**Observed evidence and scenario analysis are kept separate.** The records and their prices are observed; the pathway from a falsified record to a 1-km training label is a simulation-based scenario, and the manuscript says so throughout: no falsified compliance record was observed entering a planning model.

**Data and code.** De-identified records, codebooks, price tables, the traceability registry, 1-km cell tables for all 13 cities with scene identifiers, acquisition dates and provenance hashes (and 500-m grids for the five new cities), mapping inputs and all experiment code are openly available in the GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0); a DOI-bearing Zenodo archive of this release is reserved ([TODO: DOI]).

**Declarations.** The manuscript is not under consideration elsewhere. All authors approved the submission and declare no competing interests. The study uses public documents and public environmental data; no human participants were involved; institutional review was not required.

Yours sincerely,

Songze Zhu (corresponding author), on behalf of Yongjin Chen and Ziying Xue
People’s Public Security University of China, Beijing 100038, China
20196846@ppsuc.edu.cn
