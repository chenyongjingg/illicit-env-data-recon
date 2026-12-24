# Coding manual B (alternate wording)

Task: read each evidence packet and assign the categories below. Base every decision strictly on words present in the packet. No outside facts.

## 1. What kind of data is involved? (`asset_type`)
- `environmental_monitoring` — readings or paperwork about pollution, emissions, carbon, water/air/noise, environmental lab or inspection reports, CEMS/online monitor records.
- `gis_layer` — maps and spatial layers: shapefiles, parcels, buildings, terrain maps, surveying/geospatial datasets.
- `remote_sensing` — satellite imagery or satellite-derived data.
- `location_trace` — phone base-station fixes, device or vehicle movement histories.
- `population_grid` — gridded population data.
- `canopy_tree` — tree/canopy inventories.
- `other` — none of the above.

## 2. Who is the record about? (`transaction_role`)
- `supply` — the seller, fabricator, or service provider.
- `demand` — the buyer or the party who wants the data or wants it altered.
- `brokerage` — a middleman relaying, matching, or reselling between others.
- `full_chain` — several roles at once, no single central actor.

## 3. Where in the chain does the conduct/money sit? (`chain_tier`)
- `acquisition` — at the point of collection/sampling/sensor.
- `processing` — when records/reports are altered or manufactured before sale/hand-over.
- `monetization` — when the data or report is sold, priced, or paid for.

## 4. Environmental connection (`evidence_of_environmental_link`)
- `direct` — the thing traded or faked is itself an environmental measurement/dataset, or a geospatial/survey/environmental dataset.
- `indirect` — a related asset (e.g. location/mobility, adjacent testing credential) that has no environmental purpose stated in the record.
- `none` — no environmental link visible.

## 5. Money and volume (`price_or_quantity`)
Copy the exact figures and units that appear (illegal gains, report counts, fees, penalties with the label `（罚款，非交易价）` if it is a penalty). If nothing is given: `"none_stated"`. Never infer.

## 6. Actor (`actors`)
- `type`: `insider` (staff/official inside the data-owning or regulated body), `broker` (middleman/reseller), `vendor` (third-party firm — testing, O&M, consulting, data broker), `unknown`.
- `role`: ≤60 characters describing what the actor does.

## 7. Corroboration (`cross_validation_status`)
- `unverified` — only a listing/snippet, not confirmed officially or judicially.
- `single_source` — one originating release (syndicated copies count as one).
- `multi_source` — two or more independently originating documents in the packet.

## 8. Mechanisms (0 / 1 / 2 each)
- `structural`: separable tiers/roles, subcontracting, division of labour.
- `learning`: adapting to inspections/enforcement, repeat offending after sanctions, changing tactics.
- `demand`: a client/buyer whose need the illicit supply serves.
- `institutional`: legal lag, jurisdictional gaps, attribution difficulty, sanction only after the fact.

Scoring: 0 = nothing in the packet; 1 = present in one evidence block; 2 = present in two or more independent blocks. Bare marketplace listings score 0 unless the listing says otherwise.

Return JSON only, keys: record_id, asset_type, transaction_role, chain_tier, evidence_of_environmental_link, price_or_quantity, actors{type,role}, cross_validation_status, framework_mechanism_evidence{structural,learning,demand,institutional}.
