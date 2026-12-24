# Cover letter — Nature Communications

**To:** The Editors, *Nature Communications*
**Date:** 24 December 2026
**Re:** Article submission — “Pricing environmental compliance: data fraud and the integrity of climate-adaptation investment”

Dear Editors,

We submit the above manuscript for consideration as an Article in *Nature Communications*. It reports a record-level price schedule for falsified environmental compliance records and connects that market evidence to its consequences for adaptation priority lists, to a computable audit countermeasure and to an explicit cost–recovery boundary. The work sits where climate adaptation, environmental governance, criminology, public administration and machine learning meet.

**The problem.** Climate-adaptation funds go where environmental records—monitoring reports, certificates and carbon accounts—say they should. Those records are produced by regulated firms and their contractors and can be falsified and bought, so the allocation that depends on them inherits the market. Monitoring and measurement, reporting and verification (MRV) research has described manipulation and its incentives, and machine-learning work verifies reported emissions or studies poisoning of forecasts; what is missing is what falsified records cost, what directional contamination does to adaptation priority lists, and what an audit can recover.

**Three contributions, each answering a gap.**

1. **Unit-price evidence.** From 53 coded public records (40 base records—27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records—plus 13 new expansion cases, so 40 Chinese cases in total), we derive unit prices from ¥170 to ¥18,576 per report in the price layer and from ¥30 to ¥6,430 in the proceeds layer. Every reported case number is anchored to a quoted span of a stored snapshot and checked against the data file (58/58 traceable). The same records give a qualitative account of the supply chain—separated sales, sampling, analysis and sign-off roles, repeat offending, and detection that comes from external cross-checks rather than from the record.
2. **Distributional consequence.** In the primary out-of-fold experiment on Landsat 8 and GHSL data (3 cities, 3 model classes, 30 draws), directional “compliance-pass” contamination of 10% of training labels removed more vulnerable neighbourhoods from a top-decile priority list than random contamination in 9 of 9 city–model configurations (pooled difference 40.6 percentage points, 95% CI 30.6–50.5; magnitudes vary by setting). Out-of-fold matched-dose controls separate targeting from direction (non-vulnerable targets 3.9%, random-sign 20.0%, directional 55.5%), and the asymmetry survives spatial-block validation, larger blocks (10–20 km) with training–test buffers, clustered contamination and a full shift–rate sweep.
3. **A computable audit countermeasure and its cost–recovery boundary.** At the same audit budget a residual-risk audit detected about four times as many poisoned records as random audit (32.9% versus 8.0% at 10% coverage, PPV 99.8%), although its yield falls under clustered contamination (23.6%). With assumption-based costs (¥50–¥500 per re-measured record; not observed audit fees), net recovery at 10% coverage falls from +¥458 to +¥8 per ¥10,000 across that range—a feasibility-boundary scenario, not an estimate of operating net benefit. We also report a bounded negative result: in the channels accessible to our protocol, two same-day snapshots found no evidence of a market in environmental training data.

**Data and code.** De-identified records, codebooks, price tables, the traceability registry, the three-city 1-km derived tables with derivation notes, all experiment code and a one-command rebuild script are openly available in the GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0); the Science Data Bank record 10.57760/sciencedb.01dcm is a supplementary deposit recorded there as restricted; a DOI-bearing Zenodo archive of the same release is reserved (DOI to be inserted in the Data availability text).

**Declarations.** The manuscript is not under consideration elsewhere. All authors approved the submission and declare no competing interests. The study uses public documents and public environmental data; no human participants were involved; no hidden-service host was visited and no seller was contacted. AI use and the coding protocol are disclosed in the Methods, and the pre-registered negative-result search protocol is described there. Five main figures, four Extended Data figures and 27 Extended Data tables accompany the text.

Yours sincerely,

Songze Zhu (corresponding author), on behalf of Yongjin Chen and Ziying Xue
People’s Public Security University of China, Beijing 100038, China
20196846@ppsuc.edu.cn
