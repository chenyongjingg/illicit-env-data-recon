# Coding manual D (third prompt variant, checklist order)

Task: for each evidence packet, fill the checklist below using only the packet's verbatim text. Work independently; do not read other coding outputs.

CHECKLIST (in this order):

1. `asset_type` — tick one: remote_sensing / gis_layer / environmental_monitoring / location_trace / population_grid / canopy_tree / other.
   Guidance: lab or inspection reports on air/water/soil/noise/emissions/carbon → environmental_monitoring; maps, shapefiles, parcels, terrain → gis_layer; satellite products → remote_sensing; phone/vehicle position records or camera-location lists → location_trace; population rasters → population_grid; tree/canopy inventories → canopy_tree.

2. `transaction_role` — tick one: supply / demand / brokerage / full_chain.
   Ask: who is the record about? The seller or falsifier → supply; the beneficiary who wants it done → demand; a middleman relaying or reselling → brokerage; both initiating and executing sides described in comparable detail → full_chain.

3. `chain_tier` — tick one: acquisition / processing / monetization.
   First ask whether a fee, price, contract or illegal gain is stated → if yes, monetization. Otherwise, if records/reports/parameters were altered or fabricated → processing. Otherwise, if only sampling or sensor interference → acquisition.

4. `evidence_of_environmental_link` — tick one: none / indirect / direct.
   Environmental monitoring, geospatial, remote sensing, canopy or population data → direct. Location traces, or adjacent certification/testing products → indirect. Not a data product → none.

5. `price_or_quantity` — copy the numbers exactly as written, with units. Fines write `（罚款，非交易价）`, damage values `（损害额，非交易价）`. Nothing stated → `none_stated`.

6. `actors.type` — tick one: insider / broker / vendor / unknown.
   Staff or official inside the data owner or regulated body → insider; third-party firm or its principal → vendor; intermediary/reseller → broker; a listing seller with no description → unknown.

7. `actors.role` — one short phrase (≤60 characters).

8. `cross_validation_status` — tick one: unverified / single_source / multi_source.
   Listing or index snippet only → unverified; one originating release (including reprints) → single_source; two or more independently originating institutions → multi_source.

9. `framework_mechanism_evidence` — four integers 0/1/2:
   - structural: separate roles/tiers, subcontracting, division of labour.
   - learning: adjusting to inspections, repeat offending after sanction, methods changing.
   - demand: a stated client/buyer need served by the supply.
   - institutional: legal lag, jurisdiction gap, after-the-fact sanction, new law/interpretation.
   Score 1 only if a clause states it; 2 only if two documents from different originating institutions show it; otherwise 0.

Output JSON only, one array of objects with keys: record_id, asset_type, transaction_role, chain_tier, evidence_of_environmental_link, price_or_quantity, actors{type,role}, cross_validation_status, framework_mechanism_evidence{structural,learning,demand,institutional}.
