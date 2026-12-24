# Codebook A — Encoder A (full version, temperature 0)

You are coding records for a scoping study of markets in environmental data. Each record packet (`data/records_src/RED-*.txt`) contains verbatim evidence excerpts from one or more retrieved public sources. Code ONLY what the packet's text supports. Do not use outside knowledge. When the text is silent, choose the most conservative option and record `"none_stated"` for price.

Output one JSON object per record with EXACTLY these keys:

| key | allowed values | rule |
|---|---|---|
| `record_id` | string | copy from packet |
| `asset_type` | `remote_sensing`, `gis_layer`, `environmental_monitoring`, `location_trace`, `population_grid`, `canopy_tree`, `other` | what data asset is traded, falsified, or acquired. Monitoring records, emission/carbon reports, environmental test/inspection reports, and site or CEMS measurements → `environmental_monitoring`. Maps, surveying/geospatial data, shapefiles, parcel/building GIS, terrain maps → `gis_layer`. Satellite imagery/data → `remote_sensing`. Mobile-phone base-station positioning, device/vehicle tracks → `location_trace`. Everything else → `other`. |
| `transaction_role` | `supply`, `demand`, `brokerage`, `full_chain` | role of the actor the record centres on. `supply` = the party that produces, falsifies, or sells the data/service; `demand` = the party seeking the data or seeking falsification; `brokerage` = intermediary matching or relaying between parties; `full_chain` = record documents multiple roles with no single centre (e.g., an organised chain from acquisition to sale). |
| `chain_tier` | `acquisition`, `processing`, `monetization` | tier at which the asset is obtained, altered/packaged, or sold/priced. Tampering at the sampling or sensor level = `acquisition`. Fabricating or altering records/reports before sale = `processing`. Selling/pricing the data or report = `monetization`. If several, pick the tier where the money or the charged conduct sits. |
| `evidence_of_environmental_link` | `none`, `indirect`, `direct` | `direct` = the traded/falsified asset is itself an environmental measurement or geospatial/environmental dataset (monitoring record, carbon/emission report, environmental test report, survey map/geospatial data, meteorological record, satellite data). `indirect` = the asset is location/mobility/other data whose documented use could enter environmental analysis, or an adjacent testing product, without an environmental transaction purpose in the record. `none` = no environmental pathway. |
| `price_or_quantity` | string | verbatim amount(s), with unit, exactly as stated (e.g. `"违法所得76万余元；222份虚假报告"`). If no amount/quantity is stated write `"none_stated"`. Do NOT estimate or convert. Fines/penalties may be recorded but label them as such; if only a penalty exists and no transaction amount, still record it with the label and the coder note is not available here, so append `（罚款，非交易价）`. |
| `actors.type` | `insider`, `broker`, `vendor`, `unknown` | `insider` = employee/official of the data-owning or regulated organisation (polluter's staff, bureau staff, telecom engineer). `broker` = intermediary or reseller. `vendor` = third-party service/testing/O&M/consulting/technology firm or data broker company. `unknown` = not stated. |
| `actors.role` | string (≤60 chars, Chinese or English) | one-line description of who does what, from the text. |
| `cross_validation_status` | `unverified`, `single_source`, `multi_source` | `unverified` = listing/snippet only, no adjudicated or official confirmation; `single_source` = one originating source (or syndicated copies of one release); `multi_source` = ≥2 independently originating documents (e.g. regulator release + court/press report; or two independent outlets with distinct wording). Count the DOC blocks in the packet. |
| `structural` | 0, 1, 2 | evidence that the illicit activity is organised as a modular chain with separable tiers/roles (acquisition–processing–monetization, subcontracting, division of labour). 0 = absent; 1 = trace in the packet; 2 = trace corroborated across ≥2 independent docs in the packet. |
| `learning` | 0, 1, 2 | evidence that actors adapt to enforcement/inspection routines over time (iteration, counter-detection, repeated offending after punishment, changing methods). Same 0/1/2 rule. |
| `demand` | 0, 1, 2 | evidence of a client/buyer demand that the illicit supply serves (polluter wanting evasion, firm wanting a pass report, buyer of location data, foreign entity wanting data). Same 0/1/2 rule. |
| `institutional` | 0, 1, 2 | evidence of legal/regulatory lag, jurisdictional gaps, attribution difficulty, or sanctioning after the fact (e.g. conduct predating a legal category, cross-jurisdiction transfer, "行刑衔接", repeated administrative penalties before criminal liability). Same 0/1/2 rule. |

Rules:
- 2 requires two or more DOC blocks in the packet independently showing the trace; a single document can never yield more than 1.
- If the packet's evidence is a bare listing (darknet index, marketplace snippet), mechanisms are 0 unless the listing text itself states the mechanism.
- Return JSON only.
