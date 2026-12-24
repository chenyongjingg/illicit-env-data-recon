# Human coding manual (final) — environmental compliance-record market

Version 1.0 (2026-12-24). For the planned human double-coding of the 40 evidence packets (`data/records_src/RED-*.txt`).
The manual is frozen before coding starts. Coders receive the manual, the packet files, and nothing else.
They must NOT see LLM codings (`data/coding/coding_A.json`, `coding_B*.json`, `arbitration_*.json`), the arbitration reasons, or the price analysis.

## 1. Task
For each evidence packet, read the verbatim excerpts and assign the 10 fields below. Code only what the packet's text supports. If the text is silent, choose the conservative option (`unknown` for actor type; `none_stated` for price). There are no "correct answers" to guess; we measure agreement.

## 2. Fields and categories

### F1 `asset_type` — what data asset is traded, falsified or acquired
- `environmental_monitoring`: monitoring records, emission/carbon reports, environmental test/inspection reports, CEMS/online-monitor measurements.
- `gis_layer`: maps, surveying/geospatial data, shapefiles, parcel/building GIS, terrain maps.
- `remote_sensing`: satellite imagery or satellite-derived data.
- `location_trace`: mobile-phone base-station fixes, device/vehicle tracks, location histories, ANPR camera locations.
- `population_grid`, `canopy_tree`: gridded population; tree/canopy inventories.
- `other`: none of the above (e.g. furniture test reports, qualification certificates, emission-defeat software).

### F2 `transaction_role` — role of the central actor (decide in this order)
1. `full_chain` — the record describes, at comparable detail, both a party that initiates/orders/benefits and a party that executes/sells, with no single central actor.
2. `brokerage` — the central actor only matches, relays, resells or passes data between others (接单、传递、转售、中介、代理).
3. `demand` — the central actor is the beneficiary who seeks the falsification/data and does not itself sell it.
4. `supply` — otherwise: the party that falsifies, produces or sells the service/data (including a vendor acting at a client's request).

### F3 `chain_tier` — decide in this order
1. `monetization` — a fee, price, contract amount, billing or illegal gain is stated for the falsified product/service/data.
2. `processing` — no fee stated, but records/reports/parameters/samples are altered, fabricated or back-calculated inside a service or job.
3. `acquisition` — only interference at collection (sampling, sensor) with no fee for data and no report fabrication.

### F4 `evidence_of_environmental_link`
- `direct` — asset is `environmental_monitoring`, `gis_layer`, `remote_sensing`, `canopy_tree` or `population_grid`.
- `indirect` — `location_trace`, or an adjacent testing/certification/emissions-control product.
- `none` — not a data product.

### F5 `price_or_quantity` — verbatim string
Copy exact amounts and counts with units. Penalties label `（罚款，非交易价）`; damage valuations label `（损害额，非交易价）`. If no figure: `none_stated`. Never estimate or convert.

### F6 `actors.type`
- `insider` — employee/official of the data-owning or regulated organisation, or of the central firm's own staff.
- `vendor` — a third-party firm (testing, O&M, consulting, data-broker company) or its principal.
- `broker` — an intermediary/reseller agent that is not the producing firm.
- `unknown` — marketplace/darknet seller about whom nothing is stated (NEVER assume from a listing alone).

### F7 `actors.role` — free text, ≤60 characters, describes what the actor does.

### F8 `cross_validation_status`
- `unverified` — listing/index snippet only, or an intelligence-vendor entry with no official/adjudicated confirmation.
- `single_source` — all documents trace to one originating release (syndicated or reprinted copies).
- `multi_source` — at least two documents from different originating institutions.

### F9–F12 mechanism scores (0/1/2 each)
Score **1** only if the packet contains an explicit clause for that mechanism; otherwise 0. Score **2** only if two or more documents from different originating institutions independently show it; a single document can never give 2.
- `structural`: separable roles/tiers, subcontracting, division of labour (业务部门→采样→分析→签发, 外包, 层层转包).
- `learning`: adaptation to inspection/enforcement, repeat offending after sanction, method changes over time (二年内再次, 屡罚屡犯, 规避检查).
- `demand`: an explicit client/buyer need that the supply serves (为帮助某公司逃避监管, 为迎合客户要求, 为节省成本, 购买/接单/索要).
- `institutional`: legal lag, jurisdiction gap, attribution difficulty, or sanction only after the fact (行刑衔接, 移送公安, 行政处罚后仍再犯, 数据出境, 法律适用争议, 新法/司法解释).

## 3. Procedure
1. Training: coders jointly code 8 training packets (5 from the corpus + 3 synthetic practice packets) with the trainer, discuss, and re-read the manual. Training packets are excluded from the reliability sample.
2. Blind double coding: two coders independently code all 40 packets in a spreadsheet (`coding_sheet_template.csv`). Coders do not discuss during coding and do not see LLM codings.
3. Each coder records `coder_id`, `record_id`, `timestamp_start`, `timestamp_end`, `confidence` (1–3) and all fields.
4. Adjudication: disagreements on any field are sent to a third adjudicator (a domain expert, not one of the two coders), who sees the packet and the two labels and either chooses one or marks `disputed`. At least 20% of agreements are also adjudicated as an accuracy audit.
5. Reliability: `kappa_human_llm.py` computes per-field Cohen's κ (linear-weighted for ordinal mechanism scores) and exact agreement for free-text fields, for human–human and human–LLM (Coder A, Coder B2, final consensus) pairs. Pre-specified acceptance: ≥80% of fields with κ ≥ 0.75. If below, report exploratory.

## 4. Sample size
40 records × 10 fields. With n = 40, a κ of 0.75 has a 95% CI of roughly ±0.25 when prevalence is skewed; this is acknowledged. Reliability is a screening check, not a precise estimate.

## 5. What counts as a disagreement
- Category differences on F1–F4, F6, F8, F9–F12.
- Free-text differences are not treated as disagreements for κ; they are compared qualitatively.

## 6. Ethics
Coding uses publicly available documents; coders are paid or credited as research assistants; no personal data are recorded beyond what is already public and anonymised.
