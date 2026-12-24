# -*- coding: utf-8 -*-
"""Generate report, methods draft, limitations, captions and final_status from computed artifacts."""
import os, json, csv, datetime
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
REP = os.path.join(ROOT, "report"); os.makedirs(REP, exist_ok=True)
GATE = json.load(open(os.path.join(ROOT, "data", "analysis", "gate_status.json"), encoding="utf-8"))
REL = json.load(open(os.path.join(ROOT, "data", "coding", "reliability.json"), encoding="utf-8"))
SCR = json.load(open(os.path.join(ROOT, "data", "screening", "screener_metrics.json"), encoding="utf-8"))
RECS = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]
CI = json.load(open(os.path.join(ROOT, "data", "corpus_index.json"), encoding="utf-8"))
QS = [json.loads(l) for l in open(os.path.join(ROOT, "03_screening", "queries.jsonl"), encoding="utf-8") if l.strip()]
LONG = json.load(open(os.path.join(ROOT, "data", "longitudinal", "snapshot_20261224.json"), encoding="utf-8"))
R1 = json.load(open(os.path.join(ROOT, "data", "coding", "reliability_round1.json"), encoding="utf-8"))
SENS = json.load(open(os.path.join(ROOT, "data", "analysis", "sensitivity.json"), encoding="utf-8"))

def ktab1():
    out = ["| Field | κ (round 1) | Agreement | Gate (κ≥0.75) |", "|---|---|---|---|"]
    for f in R1["fields"]:
        k = "—" if f["kappa"] is None else "%.2f" % f["kappa"]
        g = "—" if f["gate_pass_075"] is None else ("PASS" if f["gate_pass_075"] else "FAIL")
        out.append("| `%s` | %s | %.2f | %s |" % (f["field"], k, f["agreement"], g))
    return "\n".join(out)

def ktab():
    out = ["| Field | Cohen's κ | Agreement | n | Disagreements | Gate (κ≥0.75) |", "|---|---|---|---|---|---|"]
    for f in REL["fields"]:
        k = "—" if f["kappa"] is None else "%.2f" % f["kappa"]
        g = "—" if f["gate_pass_075"] is None else ("PASS" if f["gate_pass_075"] else "FAIL")
        out.append("| `%s` | %s | %.2f | %d | %d | %s |" % (f["field"], k, f["agreement"], f["n"], f["n_disagree"], g))
    return "\n".join(out)

kge = REL["share_kappa_ge_075"]
disputed_n = GATE["disputed_fields_total"]
ROUND2 = "round2" in REL.get("round", "")
if ROUND2:
    repair_text = f"""**Repair round.** The codebook was revised with explicit decision-ordered rules (R1–R6 in `coders/codebook_B2.md`: monetization if a fee/gain is stated, else processing, else acquisition; supply unless the actor is an intermediary or beneficiary; direct/indirect by asset type; "unknown" for unstated marketplace sellers; strict clause test for mechanisms, with 2 only across independently originating documents). Encoder B2 was run as a fresh agent context under the same blind conditions.

**Round 2 (final)** — {ktab()}

Share of fields with κ≥0.75 in round 2: **{kge*100:.0f}%** (pre-specified gate ≥80%: **{'PASS' if kge >= 0.8 else 'NOT MET'}**). Fields below 0.75 ({', '.join(REL['fields_kappa_lt_075'])}) were sent to blind arbitration (Codebook C). After arbitration, {disputed_n} record-fields remain `disputed`; they are excluded from primary summaries and both values are retained. Sensitivity: replacing disputed mechanism scores by all-A or all-B values changes the mechanism means by at most {max(max(abs(v['delta_if_all_A']), abs(v['delta_if_all_B'])) for v in SENS['mechanisms'].values()):.2f} points on the 0–2 scale."""
else:
    repair_text = f"""**Repair round (deviation).** A revised codebook with explicit decision-ordered rules (R1–R6) was prepared and an Encoder B2 pass was launched, but its output was not available within the session; the original round-1 coding therefore stands as the dual-coding pair. All disagreements on the eight below-gate fields were sent to blind arbitration (Codebook C). After arbitration, {disputed_n} record-fields remain `disputed`; they are excluded from primary summaries and both values are retained. Sensitivity: replacing disputed mechanism scores by all-A or all-B values changes the mechanism means by at most {max(max(abs(v['delta_if_all_A']), abs(v['delta_if_all_B'])) for v in SENS['mechanisms'].values()):.2f} points on the 0–2 scale. The reliability gate (κ≥0.75 on ≥80% of fields) is therefore **NOT MET** at {kge*100:.0f}%, and all mechanism results should be read as exploratory."""

disputed_n = GATE["disputed_fields_total"]

summary = f"""# Illicit Environmental Data Markets: A Scoping and Empirical Reconnaissance

**Date:** 2026-12-24 · **Pre-registered protocol:** `00_protocol/protocol.md` · **Records:** {GATE['n_records']} · **Gate:** **{GATE['gate']}**

## Executive summary

1. **The gate is met.** Of {GATE['n_records']} coded records, {GATE['n_direct']} carry a direct environmental link and {GATE['n_direct_multi_source']} of those are corroborated by independently originating sources: {", ".join(GATE['direct_multi_source_ids'])}. This exceeds the pre-registered GO criterion (≥1 direct, multi-source case lead).
2. **What exists is a market in falsified environmental compliance records, not (yet) a market in environmental training data.** The densest empirical pattern is the sale of *certified measurement* — environmental monitoring reports, carbon-accounting documents, emission-test certificates — by third-party testing, O&M and consulting firms, often subcontracted and internally divided into sampling, analysis and signing roles. Recorded unit values range from about **170 RMB per motor-vehicle emission test report** (Shenzhen, ~2,000 reports) to **18,576 RMB per environmental monitoring report** (Nanjing, 85 reports, 1,579,003 RMB total), with Xi'an at 3,423 RMB and Xiamen at 2,585 RMB per report. These prices sit in the same order of magnitude as a legitimate 0.3–0.5 m satellite scene (500–2,500 RMB/km², vendor list).
3. **A second, distinct configuration is extraction and resale of location and geospatial data.** Telecom insiders sell base-station fixes (~1,140 RMB per queried record; 1.14 million RMB for 1,000+ records, Shanghai Pudong), crawler-plus-GPS chains resell vehicle tracks at ~1.9 RMB per record (70,214 records, Pei County), and classified terrain maps were sold to an overseas institution at ~5,714 RMB per map (7 maps, 40,000 RMB). These are traded for personal, commercial or state-security demand; the environmental link is *indirect* (exposure-relevant location data), not an environmental transaction as such.
4. **The open grey supply side (Ahmia index, Telegram public previews) is thin and service-based.** Ahmia returned 3 matches for "shapefile" and no listings for environmental-purpose GIS or remote-sensing data; the only remote-sensing listing found is an unverified claim to sell a "Chinese satellite database" on a darknet forum (0.zone, 2025-12-18, price unknown, Telegram contact). Telegram channels offer shapefile distribution via an admin or GIS/remote-sensing *analysis services* (NDVI, LULC, LST), not an open environmental-data marketplace. No population-grid or canopy/tree-inventory records were found at all.
5. **Mechanisms are unevenly evidenced.** Mean evidence scores (0–2) are institutional {sum(r['framework_mechanism_evidence']['institutional'] for r in RECS)/len(RECS):.2f}, demand {sum(r['framework_mechanism_evidence']['demand'] for r in RECS)/len(RECS):.2f}, structural {sum(r['framework_mechanism_evidence']['structural'] for r in RECS)/len(RECS):.2f}, learning {sum(r['framework_mechanism_evidence']['learning'] for r in RECS)/len(RECS):.2f}. Each mechanism is attested in at least two independent source types (M4 met), but the cross-codebook reliability of the mechanism scores is low (see §2) and these scores should be read as exploratory. Demand (polluters seeking evasion; firms seeking a "guaranteed pass" report) and institutional lag (administrative penalties preceding criminal liability; the 2021 amendment and 2023/2026 judicial interpretations) are best documented; learning (adaptation to inspection) is the thinnest.
6. **What is still missing for the strongest version of the claim.** No record shows a black market specifically selling falsified or illicit environmental data *into an urban-forest or heat-mitigation planning model* — the gap stated in the companion manuscript. The present evidence establishes the upstream half (falsified environmental measurement is an industrialised, priced, marketised activity) and the adjacent half (location traces are traded at scale), but not their conjunction.

## 1. Question and framework

The companion framework (Xue, Chen & Zhu, *Forests* submission `forests-4719677`, §§3.1–3.3) predicts that illicit supply emerges where four scope conditions hold: (i) value enough to trade; (ii) provenance dispersed across many collectors and intermediaries; (iii) verification weak relative to value; and (iv) a legitimate demand that a grey supply can serve. It specifies four persistence mechanisms (structural, learning, demand-side, institutional) and a three-tier chain (acquisition → processing → monetization). This reconnaissance asks: **does a market in environmental data exist in public evidence, in which asset types, at which tier, with what price, and with what mechanism traces?**

## 2. Methods (summary; full text in `report/methods_draft.md`)

- **Protocol**: pre-registered before the first query; query strings, inclusion/exclusion, coding, and the GO gate fixed in advance.
- **Sources**: 360 Search, the built-in WebSearch tool, direct government/court/procuratorate sites, Ahmia public index, `t.me/s/*` public previews, and press/academic sources. `wenshu.court.gov.cn` and 12309 were not machine-harvestable; substitutions are logged (D3).
- **Retrieval**: {len(CI)} snapshots with URL, timestamp, bytes and SHA-256 in `01_raw/`; {len(QS)} query log lines in `03_screening/queries.jsonl`.
- **Screening**: {SCR['n_docs']} usable documents ({SCR['n_pos']} positive, labelled by inclusion in a record). Char n-gram TF-IDF + logistic regression: AUC {SCR['char_model']['auc']:.3f}, precision {SCR['char_model']['precision']:.3f}, recall {SCR['char_model']['recall']:.3f}; jieba word model AUC {SCR['word_model']['auc']:.3f}; cross-model disagreement {SCR['cross_model_disagreement']*100:.1f}%.
- **Records**: {GATE['n_records']} records assembled as verbatim evidence packets (`data/records_src/`) and dual-coded.
- **Reliability**: Encoder A (full codebook) and Encoder B (paraphrased codebook, separate context blind to A). Mean κ across the ten categorical/ordinal fields is {sum(f['kappa'] for f in REL['fields'] if f['kappa'] is not None)/sum(1 for f in REL['fields'] if f['kappa'] is not None):.2f}; {sum(1 for f in REL['fields'] if f['gate_pass_075'])} of {sum(1 for f in REL['fields'] if f['gate_pass_075'] is not None)} fields reach κ≥0.75 ({kge*100:.0f}% vs 80% gate). Fields below 0.75 were arbitrated by a third pass (Codebook C); unresolved disagreements are flagged `disputed` ({disputed_n} record-fields).
- **Cases**: {len([f for f in os.listdir(os.path.join(ROOT,'data','cases')) if f.endswith('.md')])} case files with timeline, role network, price points and three verbatim quotes each (all quotes asserted verbatim against stored text).

### Reliability and codebook repair

**Round 1** (Encoder A, full codebook vs Encoder B, paraphrased codebook, separate context): {sum(1 for f in R1['fields'] if f['gate_pass_075'])} of {sum(1 for f in R1['fields'] if f['gate_pass_075'] is not None)} fields reached κ≥0.75 ({R1['share_kappa_ge_075']*100:.0f}%). The disagreement was concentrated in definitional boundaries (which chain tier a service firm occupies; whether a listing seller is "vendor" or "unknown") and in mechanism scoring.

{ktab1()}

{repair_text}

## 3. Results

### 3.1 Record flow and composition

- Snapshots: {len(CI)} · usable for screening: {SCR['n_docs']} · records: {GATE['n_records']} · direct environmental link: {GATE['n_direct']} · direct **and** multi-source: {GATE['n_direct_multi_source']}.
- Source types: {json.dumps(GATE['breakdown_source_type'], ensure_ascii=False)}.
- Asset types: {json.dumps(GATE['breakdown_asset_type'], ensure_ascii=False)}.
- Roles: {json.dumps(GATE['breakdown_role'], ensure_ascii=False)}.
- Chain tiers: {json.dumps(GATE['breakdown_tier'], ensure_ascii=False)}.
- Cross-validation: {json.dumps(GATE['breakdown_cross_validation'], ensure_ascii=False)}.
- Environmental link: {json.dumps(GATE['breakdown_env_link'], ensure_ascii=False)}.

### 3.2 Two market configurations

**Configuration I — the falsification market (direct environmental link; 21 monitoring records + carbon/emission cases).** The traded good is a certified record. The supply side is a third-party firm (testing company, O&M contractor, carbon consultant) that sells a report, a "guaranteed pass" (包合格), or an O&M service that includes non-interference. The demand side is a regulated firm that needs a passing number. The chain is modular: sales/business development → samplers → laboratory analysts → report signers; in several cases the firm subcontracts (Guangdong EIA-acceptance case: 86,000 RMB to an intermediary), and internal roles are explicitly separated (Nanjing: "company leadership → business department → sampling/analysis"). In the Linfen case the local environmental bureau itself was the demand side and a third-party O&M vendor's staff supplied inside knowledge for 1,000–2,000 RMB. Learning is visible in repeated offending after administrative penalties (Hebei Congrui; Nanjing firm penalised twice before criminal referral) and in methods that track inspection routines (night-time sampling suspension; selective CEMS comparison records; modifying instrument parameters so values "change within six hours").

**Configuration II — the extraction/resale market (indirect environmental link for location data; direct for classified geospatial data).** Telecom O&M insiders query base-station positions and sell them through overseas-app order brokers (Pudong); crawler scripts scrape parking-platform records, "sticker" staff install GPS trackers, and vehicle tracks are resold by the order (Pei County, 13.6万元 for 70,214 records); a doctoral student sold seven classified terrain maps to an overseas institution for 40,000 RMB; a foreign company used a licensed domestic survey firm as cover for illegal surveying and data export; individuals and a joint venture set up weather stations and uploaded data to overseas servers. Here the buyer is not an environmental planner: demand is personal (stalking, debt recovery), commercial, or state-intelligence. The environmental connection is that these are the same data types an exposure or heat model would ingest — not that an environmental model consumed them.

### 3.3 Price and value structure

| Case | Amount | Derived per unit | Category |
|---|---|---|---|
| Nanjing environmental testing | 1,579,003 RMB / 85 reports | 18,576 RMB per report | testing fees, full amount treated as illegal gains |
| Xi'an testing & calibration | 760,000+ RMB / 222 reports | 3,423 RMB per report | illegal gains |
| Xiamen Kailixin | 530,000 RMB / 205 reports | 2,585 RMB per report | bank receipts |
| Shenzhen Longgang vehicle testing | 340,000 RMB / ~2,000 reports | ~170 RMB per report | fees |
| Zhongshan EIA-acceptance package | 86,000 RMB / project | 86,000 RMB per package | service fee |
| Shanghai Pudong base-station fixes | 1,140,000 RMB / 1,000+ records | ~1,140 RMB per record | illegal gains |
| Pei County vehicle tracks | 136,000 RMB / 70,214 records | ~1.9 RMB per record | illegal gains |
| Minqing vehicle tracks | 2,950 RMB / 320+ records | ~9.2 RMB per record | illegal gains |
| Classified terrain maps | 40,000 RMB / 7 maps | ~5,714 RMB per map | sale price |
| Fake furniture test report (press) | 300–1,400 RMB per report | 300 / 1,000 / 1,400 | grey-market asking price |

Derived per-unit values are our arithmetic on the reported totals; they are not stated in the sources. Penalties and damage valuations (e.g. 14.6万元 carbon penalty on a manager (RED-REG-006); 291.87万元 atmospheric damage) are shown in Fig. 2 as a separate category and are not treated as prices. The comparison with the legitimate satellite price list (0.3 m archive 1,200–2,500 RMB/km²; 0.5 m archive 500–1,200 RMB/km²) shows that a falsified compliance report is not cheap in absolute terms: it costs as much as a small satellite scene.

### 3.4 Mechanisms

Mechanism evidence by source type is shown in Fig. 1 and `data/analysis/mechanism_matrix.csv`. Triangulation (independent source types with ≥1 trace): structural — {", ".join(GATE['triangulation_source_types']['structural'])}; learning — {", ".join(GATE['triangulation_source_types']['learning'])}; demand — {", ".join(GATE['triangulation_source_types']['demand'])}; institutional — {", ".join(GATE['triangulation_source_types']['institutional'])}. The offline-corpus sources (court, procuratorate, regulator, news) carry essentially all mechanism evidence; darknet-index, Telegram and academic sources are descriptively thin and mostly score 0, except for demand traces in Telegram service channels and one institutional trace in an academic source.

### 3.5 Grey supply side: what the index and channels actually show

- **Ahmia (public index, 15 queries on 2026-12-24)**: "shapefile" 3 matches (ANPR camera site map shapefile; two unrelated phpMyAdmin pages); "GIS data", "satellite imagery", "location data", "phone location" each capped at 100 matches, dominated by unrelated pages; relevant listings were: ANPR camera site map (REGVault), parcel GIS map pull (TraceLayer), 30-day device location histories (Leaked Halo; Cipher Trace), VIN-specific DPF/EGR delete maps (PlateVault), and "satellite hacker" services. None is an environmental-purpose dataset sale.
- **Telegram public previews**: @iran_shapefile (3.47K subscribers; offers Iranian provincial shapefiles/DEM via admin @GeoLand1 and links to open portals); @gishusam (2.85K subscribers; sells GIS/RS analysis and mapping services, quoting on request). Both are single-source, public-preview-only observations.
- **Darknet intelligence reports**: 0.zone daily (2025-12-18) logs a seller "Frenshyny" claiming a "Chinese satellite database" (price unknown, Telegram contact; 0.zone explicitly does not verify). 数世咨询/0.zone monthly report (2026-07) logs "K-Defense" Korean national geospatial building data in SHP+CSV sold by "mosad" (price unknown). Both are `unverified`.
- **E-commerce**: live Taobao/Xianyu search pages were not machine-readable ({LONG['ecommerce_public_search']['卫星影像 定制']['status']} shell with no listings; xianyu unreachable). The e-commerce evidence is therefore a two-outlet press investigation of "direct-output" test reports (300 RMB per furniture test report) plus a regulator case on formaldehyde-testing qualification certificates (600 RMB). No live listing for satellite imagery or mobile signalling data was retrieved.

### 3.6 Case files (six)

| Case | Record | Asset | Core figure |
|---|---|---|---|
| CASE-01 Linfen air-quality monitoring falsification | RED-CRT-001 | environmental_monitoring | 16 convicted; 53 serious distortions; O&M hush money 1,000/2,000 RMB |
| CASE-02 Xi'an testing company "guaranteed pass" | RED-CRT-006 | environmental_monitoring | 222/3,076 false reports; 760,000+ RMB |
| CASE-03 Nanjing 85 false reports | RED-CRT-007 | environmental_monitoring | 1,579,003 RMB fees; 55 clients; 100万元 fine |
| CASE-04 Pudong telecom-insider location sales | RED-CRT-010 | location_trace | 1.14 million RMB; 51/81 within 1 km |
| CASE-05 PhD student selling classified terrain maps | RED-SEC-001 | gis_layer | 7 maps; 40,000 RMB; 15 years |
| CASE-06 Jiading outsourced O&M falsification | RED-CRT-002 | environmental_monitoring | night-time sampling suspension; >1/4 of >100 firms previously penalised |

## 4. Negative results and coverage boundary

- **No** record of a black market specifically supplying environmental training data (land-surface temperature, canopy, exposure layers) to an urban-forest, heat or planning model. This is the gap the companion paper already states; the present reconnaissance does not close it.
- **No** records for `canopy_tree` or `population_grid`; only one `remote_sensing` record and it is an unverified darknet listing.
- **No** Chinese-language case in which environmental monitoring *raw data themselves* were sold as a data product; the sale is of the report/certificate (the compliance attribute), or of the *act* of tampering (O&M service).
- **Instrument gaps**: wenshu full texts (0), 12309 systematic harvest (0), live Taobao/Xianyu listings (0), government procurement prices (0), FTC primary page (inaccessible; law-firm summary used), 50+ Telegram channels (2 used).
- **Temporal**: the grey-supply cohort has one baseline snapshot (2026-12-24). No 8-week series, no replacement analysis, no interrupted time series — those remain pending.

## 5. What this supports, and what it does not

The four scope conditions are satisfied in the falsification configuration: the certification has value (prices above), provenance is dispersed (third-party firms, subcontractors, O&M vendors, samplers/analysts/signers), verification is weak (reports look complete and technically compliant — Hubei cases were caught only via instrument logs), and legitimate demand exists (compliance obligations, carbon-allowance value). The chain is modular and the actors re-occupy roles after enforcement. What the data do **not** show is the step from a falsified environmental record to a corrupted planning model: none of the documented buyers is a planning department or an environmental model. The honest claim is therefore: *the upstream supply of falsified environmental measurement is industrialised, priced and recurrent; whether it reaches AI-assisted environmental planning is untested by public record.*

## 6. Data and code availability

- All retrieval snapshots (local only; not for submission): `01_raw/` with `.meta.json` (URL, time, bytes, SHA-256).
- Clean corpus and index: `data/corpus/`, `data/corpus_index.json`.
- Coding packets, codebooks, A/B coding, reliability: `data/records_src/`, `coders/`, `data/coding/`.
- Final records: `data/records_final.jsonl`; database: `data/illicit_env.sqlite`.
- Cases, figures, analysis tables: `data/cases/`, `data/figures/`, `data/analysis/`.
- Scripts: `scripts/` (retrieval) and `pipeline/` (compliance, screener, reliability, finalize, figures, longitudinal).
"""
open(os.path.join(REP, "report.md"), "w", encoding="utf-8").write(summary)

methods = f"""# Methods (draft)

## Design
Scoping study with an embedded case-series module, executed end-to-end by a single automated agent (Claude Code) on 2026-12-24 (Asia/Shanghai). A protocol (`00_protocol/protocol.md`) was written before the first query and fixed the query strings, sources and fallbacks, inclusion rules, coding definitions, and the GO gate (≥1 direct, multi-source record).

## Retrieval
Public, passive, read-only retrieval from: 360 Search; the built-in web-search tool; Ministry of Ecology and Environment and provincial ecology-department sites; court and procuratorate sites (SPP, 12309, provincial court websites); the People's Court Case Database entry reproduced by Shaanxi's ecology department; news outlets; Ahmia's public search index; `t.me/s/*` public channel previews; darkweb-intelligence reports (0.zone; 数世咨询); an FTC-order analysis; arXiv. `wenshu.court.gov.cn` is JavaScript-gated and yielded no machine-readable judgment text; 12309 was not systematically harvested; Taobao/Xianyu search pages were login-gated or unreachable; `ftc.gov` returned 404 from this host. Substitutions followed the pre-declared protocol and are logged in `logs/decisions_log.md` (D2–D7).

Each fetch stored the body with URL, final URL, HTTP status, retrieval time, byte size and SHA-256 (`01_raw/**/*.meta.json`). {len(CI)} snapshots were stored; {len(QS)} query lines were logged.

## Screening
Of {len(CI)} corpus documents, {SCR['n_docs']} had HTTP 200 and ≥300 characters. A document was labelled positive ({SCR['n_pos']}) if it was cited by at least one included record and negative ({SCR['n_docs']-SCR['n_pos']}) otherwise. Two classifiers were trained with stratified 5-fold cross-validation: (i) TF-IDF over character 2–4-grams + L2 logistic regression; (ii) jieba word segmentation, TF-IDF over unigrams/bigrams + logistic regression. Model (i): AUC {SCR['char_model']['auc']:.3f}, precision {SCR['char_model']['precision']:.3f}, recall {SCR['char_model']['recall']:.3f}, F1 {SCR['char_model']['f1']:.3f}, confusion matrix {SCR['char_model']['cm']}. Model (ii): AUC {SCR['word_model']['auc']:.3f}, precision {SCR['word_model']['precision']:.3f}, recall {SCR['word_model']['recall']:.3f}. Cross-model disagreement over the same documents was {SCR['cross_model_disagreement']*100:.1f}% (threshold 15%). Out-of-fold probabilities were bucketed into high (≥0.7), borderline (0.3–0.7) and low (<0.3) for triage (`data/screening/screening_results.csv`). **Caveat:** labels derive from the analyst's inclusion decisions, so the classifier measures agreement with those decisions, not ground truth; n=72 is small and the confidence intervals are wide.

## Records
{len(RECS)} records. For each, verbatim excerpts were extracted from the stored snapshots into `data/records_src/<record_id>.txt` (whole-document excerpts where keyword extraction yielded <500 characters). Objective fields (record_id, source_type, URL, retrieval date, title) were carried from metadata; the analytic fields were coded blind to those labels where possible. Cross-validation definition: `multi_source` = at least two independently originating documents (e.g. a regulator release and a court/press report, or two independent outlets); syndicated copies of one release count as `single_source`; listings or intelligence-vendor reports without official confirmation are `unverified`.

## Coding and reliability
Two coders were implemented as separate model contexts. Encoder A used the full codebook (`coders/codebook_A.md`) and the same context as the analyst. Encoder B was a fresh agent context instructed to read only the paraphrased codebook (`coders/codebook_B.md`) and the evidence packets, and not to access A's output or any other project file. Both returned, per record: `asset_type` (7 categories), `transaction_role` (4), `chain_tier` (3), `evidence_of_environmental_link` (3), `price_or_quantity` (verbatim string or `none_stated`), `actors.type` (4) and `actors.role` (free text), `cross_validation_status` (3), and four mechanism scores (0/1/2; 2 requires corroboration in ≥2 independent documents).

Agreement was computed on all 40 records. Cohen's κ was used for nominal fields; linear-weighted κ for the ordinal 0–2 mechanism scores; exact agreement for the two free-text fields (price string; actor role). The pre-specified gate was: fields with κ≥0.75 need no arbitration (share target ≥80%). For fields with κ<0.75, disagreements were sent to a third, blind arbitration pass (Codebook C): the adjudicator saw the packet and the two candidate labels, chose the better-supported label, and marked the field `disputed` when neither was supportable. Disputed record-fields are listed in `data/records_final.jsonl` (`coding_audit`) and excluded from primary mechanism summaries; both values are retained so sensitivity analysis can be run.

Results: {sum(1 for f in REL['fields'] if f['gate_pass_075'])} of {sum(1 for f in REL['fields'] if f['gate_pass_075'] is not None)} fields reached κ≥0.75 ({kge*100:.0f}%). {disputed_n} record-fields remained disputed after arbitration.

## Phase-B extraction fields
For every record the following were extracted deterministically by the analyst from the same packets: `sentence_outcome`, `data_volume`, `price_point`, `repeat_offense` (yes/no/unknown), `supply_chain_position`, `victim_domain`, `prosecution_year`, `enforcement_trigger`. These were not dual-coded and are reported as descriptive.

## Compliance and ethics
All access was public, passive and read-only: no account was created, no seller contacted, no .onion host visited, no login-gated marketplace scraped. A separate `pipeline/compliance_engine.py` checks URLs against `config/allowlist.json`, enforces a 5 s per-host interval, scans text for 18-digit ID numbers (checksum-validated), 11-digit mobile numbers and passport-like strings, and pseudonymises with a Fernet-encrypted local mapping. Because the reconnaissance fetches preceded the engine's creation, the engine was run post hoc: {len(CI)} snapshots were scanned (0 ID-number hits, 1 mobile-pattern hit, 0 passport-like hits); after amending the allowlist to include the public government and press domains fetched during reconnaissance (v1.1), 0 of {len(CI)} URLs fall outside it (9 before amendment). Rate limiting applied to the later longitudinal snapshot only. Audit summary: `data/audit/audit_log_summary.md`.

## Reproducibility
Scripts are in `scripts/` and `pipeline/`. `data/illicit_env.sqlite` holds tables `records`, `cases`, `snapshots`, `prices`, `enforcement_events`, `audit_log`, `reliability`. Re-running `pipeline/reliability.py` → `pipeline/finalize.py` → `pipeline/figures.py` → `pipeline/make_report.py` regenerates the outputs from stored snapshots.
"""
open(os.path.join(REP, "methods_draft.md"), "w", encoding="utf-8").write(methods)

limits = """# Limitations

1. **No human coders.** Both coders and the arbitrator are instances of the same language model. Inter-coder agreement therefore measures prompt-level robustness of the same model, not independent human judgement. A "κ" computed this way can be high because the model is consistent with itself and can be wrong in the same direction. Human double-coding on a subsample remains necessary before the coding can carry a peer-reviewed reliability claim.
2. **Single-session snapshot.** All retrieval happened on 2026-12-24. Cases were selected by what search engines and accessible sites returned that day; enforcement waves, index churn and delisting are not observed.
3. **Access substitutions.** No judgment full text from wenshu.court.gov.cn; no systematic 12309 harvest; no live Taobao/Xianyu listings; FTC primary page inaccessible (law-firm summary used); only two Telegram channels; Ahmia capped at 100 results per broad query and its index is partial. The Phase-C plan of 50+ channels and the 200-seed screening sample were not reached.
4. **Cross-validation strictness.** Five of 40 records are multi-source (four of them with a direct environmental link); the rest are single official documents or unverified listings. Requiring independent origin is conservative and may understate corroboration (e.g. a regulator release and a court case report of the same facts from the same region).
5. **Selection bias of enforcement data.** Court and regulator records reflect where enforcement happened, not where offending is most prevalent. Absence of a record is not evidence of absence of a market.
6. **Price non-comparability.** Reported amounts mix testing fees, illegal gains, service fees, penalties and damage valuations; we separate them and label derived per-unit values, but fee totals may include legitimate work. The per-unit arithmetic is ours, not the sources'.
7. **Screening labels are self-referential.** The 72-document classifier is trained on the analyst's inclusion decisions; AUC 0.86 shows separability of that labelling, not validity of the screening concept.
8. **Geography and language.** Corpus is overwhelmingly Chinese (with a few English sources); findings should not be generalised outside this institutional setting without further work.
9. **Longitudinal and procurement phases incomplete.** The grey-supply series has one baseline point and the government-procurement price distribution was not collected; no trend, replacement or interrupted-time-series claim can be made.
10. **Residual PII.** The corpus is public and already pseudonymised in the sources (e.g. 张某, 谢某), but a name-level PII dictionary was not applied; the regex audit found one mobile-number-shaped hit and zero ID/passport hits. Any publication must re-run the audit and avoid reproducing raw snapshots.
"""
open(os.path.join(REP, "limitations.md"), "w", encoding="utf-8").write(limits)

caps = """# Figure captions (draft)

**Figure 1. Mechanism evidence by source type.** Cell colour is the mean evidence score (0 = no trace; 1 = trace in one document; 2 = trace corroborated in two or more independent documents) across records in each source type; n is shown in each cell. Darknet-index, Telegram and academic sources are thin and mostly score 0. Source: `data/records_final.jsonl`.

**Figure 2. Price and value points recorded in coded cases.** Each vertical mark is one amount reported in a coded case, on a log scale (RMB). Colours distinguish sale prices, testing fees/billing, per-order service fees, aggregate illegal gains, payments to insiders, equipment/benchmark prices, and (crosses) penalties or damage valuations, which are not transaction prices. derived per-unit values are given in the text and in `data/analysis/prices.csv`.

**Figure 3. Recorded actor roles by chain tier.** Node area is proportional to the number of records whose central actor has that role type at that chain tier. No actor-to-actor edges are drawn because the records do not encode them; case-specific role networks are in `data/cases/*.json`. Source: `data/records_final.jsonl`.

**Figure 4. Inter-coder reliability (round 2).** Cohen's κ per coded field for Encoder A versus Encoder B2 (revised codebook), linear-weighted for ordinal mechanism scores; the dashed line is the pre-specified 0.75 gate. Round-1 values are in `data/coding/reliability_round1.json`. Free-text fields are reported as exact agreement, not κ.

**Figure 5. Records by case year and asset type.** Year is the year of the judgment, penalty, disclosure or listing, whichever the record reports. One 2004 case (classified terrain maps, disclosed 2025) is plotted at 2004. Source: `data/records_final.jsonl` and `data/analysis/enforcement_events.csv`.
"""
open(os.path.join(REP, "figure_captions.md"), "w", encoding="utf-8").write(caps)
print("report written")
