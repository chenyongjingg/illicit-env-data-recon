# Arbitration task (Encoder C)

Inputs you may read:
- `coders/codebook_C.md` (arbitration rules)
- `data/coding/arbitration_input.json` (items: record_id -> field -> {"A": value, "B": value})
- the corresponding packet `data/records_src/<record_id>.txt` for each record in the items (read only these packets; do not read coding_A.json, coding_B.json, coding_B2.json, reliability files, or records_meta.json)

For every item, read the packet and decide which candidate is better supported by the packet text, or mark it disputed if neither is supportable. Output one JSON object to `data/coding/arbitration_C.json` keyed as `"<record_id>|<field>"` with value:
{"choice": <one of the two candidate values>, "disputed": false|true, "reason": "<max 30 words, cite the deciding clause or state why neither fits>"}

Field key names used in arbitration_input.json are exactly: transaction_role, chain_tier, evidence_of_environmental_link, actors.type, mech.structural, mech.learning, mech.demand, mech.institutional (use the same strings in the output keys, e.g. "RED-CRT-001|chain_tier").
Rules: choose the value whose codebook definition (as written in codebook_C and the definitions given in the item) matches the packet's central actor and the explicit clause in the text. Be consistent across records. Never invent facts. Reply with: number of items decided, number disputed, path written.

## Value definitions (use these to adjudicate)
- transaction_role: supply = party that falsifies/produces/sells the service or data (including a vendor acting at a client's request); demand = beneficiary who seeks it and does not sell; brokerage = intermediary matching/relaying/reselling; full_chain = record documents both an initiating beneficiary and an executing seller with comparable detail, no single central actor.
- chain_tier: monetization = a fee, price, contract amount, billing or illegal gain is stated for the product/service/data; processing = no fee stated but records/reports/parameters/samples are altered, fabricated or back-calculated inside a service or job; acquisition = only interference at collection (sampling/sensor) with no fee for data and no report fabrication.
- evidence_of_environmental_link: direct = environmental_monitoring, gis_layer, remote_sensing, canopy_tree, population_grid; indirect = location_trace, or a testing/certification/emissions-control product; none = not a data product.
- actors.type: insider = employee/official of the data-owning or regulated organisation or of the central firm's own staff; vendor = third-party firm or its principal; broker = intermediary/reseller agent not the producing firm; unknown = marketplace seller with nothing stated.
- Other fields (asset_type, cross_validation_status) are above the gate and are not arbitrated.
- mech.* scores: 0 = no explicit clause; 1 = clause in one originating document; 2 = clause in ≥2 DOC blocks from different originating institutions (same-origin reposts count once).
