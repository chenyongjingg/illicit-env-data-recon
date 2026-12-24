# Scoping Protocol — Illicit Environmental Data Market Reconnaissance

**Version:** 1.0 (pre-registered before first search; 2026-12-24, Asia/Shanghai)
**Status:** Feasibility scoping, not a full empirical study.
**Companion to:** Xue, Chen & Zhu, *Data Integrity and Thermal Equity in Urban Forest Management* (Forests submission `forests-4719677`), Sections 3.1–3.3 (four scope conditions; four mechanisms: structural, learning, demand-side, institutional; three-tier chain: acquisition → processing → monetization).

## 1. Question

Does a market (illicit or grey) for **environmental data** exist in public evidence, and can ≥1 case lead be cross-validated strongly enough to justify full coding?

Operationalised sub-questions:
1. Which asset types are traded or falsified for consideration?
2. At which chain tier and in which transaction role?
3. How direct is the environmental link (none / indirect / direct)?
4. Is there evidence of price or quantity?
5. Which of the four framework mechanisms leave a textual trace?

## 2. Decision gate

- **GO** if ≥1 record with `evidence_of_environmental_link = direct` reaches `cross_validation_status = multi_source`.
- **WEAK GO** if ≥1 `direct` record reaches `single_source` and ≥1 independent second source partially corroborates it.
- **NEGATIVE** if no `direct` record is found in the public channels searched.
A negative result is reported as a negative result, with the coverage boundary stated explicitly (what was searched, what was inaccessible, and how it was substituted).

## 3. Sources and fallbacks (decided in advance)

| # | Planned source | Primary access | Pre-declared equivalent substitute if primary fails |
|---|---|---|---|
| S1 | 中国裁判文书网 wenshu.court.gov.cn | public site / API | 12309 中国检察网起诉书; 人民法院案例库; search-engine-indexed judgment texts reproduced by news/legal portals |
| S2 | 人民检察院案件信息公开网 / 12309 | www.12309.gov.cn | 最高检 spp.gov.cn typical-case releases; provincial procuratorate releases |
| S3 | 生态环境部 + provincial 生态环境厅 typical-case compilations (2016–2025) | www.mee.gov.cn direct | 市场监管总局 / 公安部 / 最高法 / 最高检 releases; 国家安全部 releases republished by press |
| S4 | Telegram public preview (t.me/s/*), read-only | via local proxy | search-engine index of t.me/s pages; no account, no joining, no interaction |
| S5 | Darknet index (Ahmia search) | ahmia.fi | none — if unreachable, report as inaccessible |
| S6 | E-commerce public side channel (Taobao / Xianyu search pages) | public search page | press reports and regulator notices documenting such listings; search-engine index |
| S7 | Academic + news (Google Scholar, CNKI, 人民网/财新/澎湃/央视 coverage) | via proxy / direct | Bing / DuckDuckGo |

All access is **public, passive, read-only**. No account registration on marketplaces, no interaction with sellers, no visit to any .onion host.

## 4. Query strings (fixed in advance; additions logged with date)

Chinese: `出售 数据`、`买卖 信息`、`非法获取 数据`、`侵犯公民个人信息`、`卫星影像`、`遥感数据`、`监测数据 出售`、`环境监测 篡改`、`生态数据`、`位置信息 贩卖`、`轨迹 出售`、`基站数据`
Combined with legal/domain anchors: `破坏计算机信息系统罪 环境监测`、`提供虚假证明文件罪 环境监测`、`第三方运维 监测数据 造假`、`碳排放 数据 造假`、`提供虚假环境检测报告`、`非法测绘 地理信息 数据`、`非法采集 气象数据`、`手机信令 出售`、`基站定位 信息 出售`、`车辆轨迹 信息 出售`、`环境监测数据 买卖`.

English: `satellite imagery sale`, `shapefile sale`, `GIS layer sale`, `location data broker`, `mobile phone location data sale`, `illicit data market environmental`, `data black market China personal information`, `dark web geospatial data`.

## 5. Inclusion / exclusion

Include if the retrieved text documents: (a) a transaction, attempted transaction, offering, or marketed service involving data; or (b) an adjudicated or administratively determined case of falsifying, trading, or unlawfully acquiring data; AND (c) the asset is one of: remote-sensing product, GIS layer, environmental-monitoring record/report, location trace, population grid, canopy/tree inventory, other environmental record.

Exclude: generic personal-information cases with no location/environmental relevance; opinion pieces without case facts; duplicate reports of the same case (merged into one record; each source listed in notes and counted toward cross-validation).

## 6. Coding rules (fixed fields)

- `record_id`: `RED-<source prefix>-<nnn>`.
- `source_type`: court | procuratorate | regulator | telegram | darknet_index | ecommerce | news | academic. If a case is known from a news report of a judgment, `source_type = news` and the judgment is noted in `notes`.
- `asset_type`: remote_sensing | gis_layer | environmental_monitoring | location_trace | population_grid | canopy_tree | other.
- `transaction_role`: supply | demand | brokerage | full_chain — role of the actor the record centres on.
- `chain_tier`: acquisition | processing | monetization — the tier at which the environmental data asset changes hands or is altered for money.
- `evidence_of_environmental_link`: none | indirect | direct.
  - direct = the traded/falsified asset is itself an environmental measurement (monitoring record, emission/carbon report, environmental test report, Remote sensing/GIS/eco data);
  - indirect = the asset is location/mobility/population data whose documented use is exposure/planning, or an adjacent data type without an environmental transaction purpose in the record;
  - none = no environmental pathway in the record.
- `price_or_quantity`: verbatim amount (RMB/USD) and unit when stated; otherwise empty with reason in notes. Never estimated.
- `actors`: `role` free text (who does what); `type`: insider | broker | vendor | unknown.
- `cross_validation_status`: unverified (listing/snippet only, full text unavailable) | single_source (one full-text source) | multi_source (≥2 independent sources: e.g., regulator release + court/press; or adjudicated case reported by ≥2 independent outlets).
- `framework_mechanism_evidence`: each of structural / learning / demand / institutional ∈ {0, 1, 2}: 0 = no textual trace; 1 = trace in one source; 2 = trace corroborated by ≥2 independent sources. The supporting quote is placed in `notes`.
- `notes`: evidence quote (verbatim, in original language), source dates, case names, cross-validation detail, exclusions.

## 7. Retrieval integrity

Every fetched page is stored under `01_raw/` with a `.meta.json` carrying URL, final URL, HTTP status, retrieval time (Asia/Shanghai), byte size and SHA-256. Every query is logged in `03_screening/queries.jsonl`. Screening decisions are logged in `03_screening/screening_log.csv`. Numbers quoted in the report must trace to a stored snapshot.
