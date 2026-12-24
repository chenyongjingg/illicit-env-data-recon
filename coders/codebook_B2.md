# Coding manual B2 (revised after round-1 disagreements; same task, explicit tie-break rules)

Read each evidence packet and assign the fields below. Use only words in the packet. No outside facts.
Output JSON only, keys: record_id, asset_type, transaction_role, chain_tier, evidence_of_environmental_link, price_or_quantity, actors{type,role}, cross_validation_status, framework_mechanism_evidence{structural,learning,demand,institutional}.

## asset_type (same as before)
environmental_monitoring = pollution/emission/carbon/water/air/noise readings, lab or inspection reports, CEMS/online-monitor records. gis_layer = maps, shapefiles, parcels, buildings, terrain/survey data. remote_sensing = satellite imagery/data. location_trace = phone base-station fixes, device/vehicle tracks, location histories, ANPR camera locations. population_grid, canopy_tree. other = none of these (e.g. furniture test reports, qualification certificates, emissions-defeat software).

## HARD RULES (apply before anything else)

### R1. chain_tier — decide in this order
1. **monetization** if the record states that the falsified product/service, or the data itself, is **sold, priced, billed, contracted for a fee, or yields illegal gains** (look for 元, 收费, 费用, 合同价, 获利, 违法所得, 售价, 报价, 每单).
2. Else **processing** if the record describes altering, fabricating, forging or back-calculating records, reports, parameters or samples inside a service or job (篡改参数, 伪造报告, 编造数据, 空抽, 夜间停采).
3. Else **acquisition** if the record only describes interfering at collection (堵塞采样头, 加装管路, 旋转探头) with no fee/price for the data and no report fabrication.

### R2. transaction_role — decide in this order
1. **full_chain** if the record describes, at comparable detail, both a party that initiates/orders/benefits and a party that executes/sells (e.g. polluter ordering + O&M firm executing + intermediary), with no single central actor.
2. **brokerage** if the central actor only matches, relays, resells or passes data between others (接单, 传递, 转售, 中介, 代理).
3. **demand** if the central actor is the beneficiary who seeks the falsification/data and does not itself sell it.
4. **supply** otherwise (the party that falsifies, produces or sells the service/data — including a vendor that acts at a client's request).

### R3. evidence_of_environmental_link — by asset type
- environmental_monitoring, gis_layer, remote_sensing, canopy_tree, population_grid → **direct**.
- location_trace → **indirect** (exposure-relevant but no environmental purpose stated).
- other → **indirect** if it is a testing/certification product or emissions-control product; **none** if it is not a data product.

### R4. actors.type
- **insider** = employee or official of the data-owning/regulated organisation OR of the firm that is the central subject's own staff acting from inside (e.g. an O&M engineer, a company manager, a bureau official).
- **vendor** = a third-party firm (testing, O&M, consulting, data-broker company) as an organisation or its principal.
- **broker** = an intermediary/reseller individual or agent that is not the producing firm.
- **unknown** = a marketplace/darknet seller about whom nothing is stated (NEVER assume vendor or broker from a listing alone).

### R5. cross_validation_status
- **unverified** = listing or index snippet only, or an intelligence-vendor entry not confirmed by an official/adjudicated source.
- **single_source** = all DOC blocks trace to one originating release (syndicated or reprinted copies).
- **multi_source** = at least two DOC blocks from different originating institutions (e.g. ministry release + independent press report; two independent outlets).

### R6. Mechanisms (0/1/2 each) — strict clause test
Score **1** only if the packet contains an explicit clause for that mechanism; otherwise 0. Score **2** only if two or more DOC blocks **from different originating institutions** independently show it; a single DOC block can never give 2.
- structural: separable roles/tiers, subcontracting, division of labour (e.g. "业务部门→采样→分析→签发", 外包, 层层转包, 代工).
- learning: adaptation to inspection/enforcement, repeated offending after a sanction, method changes over time (e.g. 二年内再次, 屡罚屡犯, 规避检查, 改变手法).
- demand: an explicit client/buyer need that the supply serves (e.g. 为帮助某公司逃避监管, 为迎合客户对数据的要求, 为节省成本, 购买/接单/索要).
- institutional: legal lag, jurisdiction gap, attribution difficulty, or sanction only after the fact (e.g. 行刑衔接, 移送公安, 行政处罚后仍再犯, 数据出境, 法律适用争议, 新法/司法解释).

## price_or_quantity
Copy exact figures with units. If none: "none_stated". Penalties/fines labelled `（罚款，非交易价）`; damage valuations labelled `（损害额，非交易价）`.

## actors.role
≤60 characters describing what the actor does.
