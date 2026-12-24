# -*- coding: utf-8 -*-
"""Merge dual coding + arbitration into final records, build mechanism matrix, SQLite DB, GO gate."""
import os, json, csv, sqlite3, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
C = os.path.join(ROOT, "data", "coding")
A = {r["record_id"]: r for r in json.load(open(os.path.join(C, "coding_A.json"), encoding="utf-8"))}
B = {r["record_id"]: r for r in json.load(open(os.path.join(C, "coding_B.json"), encoding="utf-8"))}
REL = json.load(open(os.path.join(C, "reliability.json"), encoding="utf-8"))
ARB = {}
for fn in ("arbitration_C.json", "arbitration_C2.json"):
    fp = os.path.join(C, fn)
    if os.path.exists(fp):
        ARB.update(json.load(open(fp, encoding="utf-8")))
META = {m["record_id"]: m for m in json.load(open(os.path.join(ROOT, "data", "records_meta.json"), encoding="utf-8"))}

def get(r, f):
    if f == "actors.type": return r["actors"]["type"]
    if f == "actors.role": return r["actors"]["role"]
    if f.startswith("mech."): return r["framework_mechanism_evidence"][f.split(".")[1]]
    return r[f]

def setf(r, f, v):
    if f == "actors.type": r["actors"]["type"] = v
    elif f == "actors.role": r["actors"]["role"] = v
    elif f.startswith("mech."): r["framework_mechanism_evidence"][f.split(".")[1]] = v
    else: r[f] = v

KAPPA = {r["field"]: r for r in REL["fields"]}
FIELDS = ["asset_type", "transaction_role", "chain_tier", "evidence_of_environmental_link", "actors.type",
          "cross_validation_status", "mech.structural", "mech.learning", "mech.demand", "mech.institutional"]

# Phase-B extra fields (analyst-extracted, deterministic; documented as single-coder)
EXTRA = {
 "RED-CRT-001": ("张文清有期徒刑2年；张烨、张永鹏各1年；先河运维崔勇勇8个月、张安6个月；其余11人拘役4-6个月缓刑","6站点干扰上百次，严重失真53次","3000元/人/月；好处费1000/2000元；16000元","unknown","环保局官员→聘用人员→第三方运维内应","environmental_monitoring_integrity",2018,"数据异常+飞行检查"),
 "RED-CRT-002": ("2名运维人员犯污染环境罪获刑；排污企业及两机构各罚30万元以上","未载","","unknown","排污企业外包废水处理+在线监测运维→运维人员夜间停采","environmental_monitoring_integrity",2024,"检察办案"),
 "RED-CRT-003": ("有期徒刑1年","未载","","no","环保技术公司运维专员→修改设备参数","environmental_monitoring_integrity",2025,"巡检/数据异常"),
 "RED-CRT-004": ("弓某林2年；刘某刚1年6个月缓2年6个月罚金5万；袁某1年缓2年罚金2万；吕某平1年缓2年","大气环境损害291.87万元","","no","环保科技公司负责人→运维人员；排污企业指使","environmental_monitoring_integrity",2023,"重污染天气应急管控核查"),
 "RED-CRT-005": ("李某某等三人9/8/8个月并处罚金；两公司罚金4万/2万；连带赔偿63664.92元","37天","","no","乙公司（运维）法定代表人配合甲公司","environmental_monitoring_integrity",2025,"检查"),
 "RED-CRT-006": ("单位罚金20万；六被告人1年2个月至9个月+从业禁止3年","3076份中222份虚假，44家委托单位","76万余元","unknown","检测公司（包合格）→采样/分析/报告","environmental_monitoring_integrity",2024,"专家逐份核查/专项行动"),
 "RED-CRT-007": ("单位罚金100万；曹某平、钱某、郑某生2年3个月至1年6个月，罚金30万至12万；二审维持","85份报告，55家委托企业（45家重点）","1579003元","yes","公司高层→业务部门→采样/分析","environmental_monitoring_integrity",2024,"生态环境部帮扶组检查发现线索"),
 "RED-CRT-008": ("单位罚金30万；陈某某等1年6个月至8个月；赔偿16万余元","400余辆车","","yes","检测公司购买OBD模拟器/作弊软件→出具报告","environmental_monitoring_integrity",2025,"最高法典型案例"),
 "RED-CRT-009": ("有期徒刑2年缓刑2年","未载","","no","第三方运维负责人→加装自来水管路","environmental_monitoring_integrity",2011,"比对测试发现数据失真"),
 "RED-CRT-010": ("4人3年6个月至1年，罚金50万至4万；公益赔偿3万至9万余元","位置信息1000余条；81核查中51误差≤1km","114万余元+3万余元","unknown","境外接单→通信运维内鬼→传递→上游","personal_location_privacy",2025,"侦查"),
 "RED-CRT-011": ("邹某4年至1年3个月不等并处罚金","原始500余万条；邹某70214条/214辆","800-900元/单；300元/贴手；13.6万","unknown","境外资方→代理→爬虫技术员+贴手→拖车","personal_location_privacy",2026,"报警（债务收车纠纷）"),
 "RED-CRT-012": ("有期徒刑11个月，罚金4000元；公益赔偿2950元","320余条","450/500元打包；2950元","no","网络购买→微信转售","personal_location_privacy",2025,"侦查"),
 "RED-REG-001": ("通报（未载刑罚）","31个工作组；4机构","合同承诺配额扭亏为盈","unknown","咨询/检测/核查机构→控排企业","environmental_monitoring_integrity",2022,"专项监督帮扶"),
 "RED-REG-002": ("涉嫌提供虚假证明文件罪移送（未载判决）","205份报告；75家排污单位","53万余元","unknown","检测公司→采样/分析/报告","environmental_monitoring_integrity",2024,"监控视频时间不符"),
 "RED-REG-003": ("涉嫌提供虚假证明文件罪（二年内两次处罚后再犯）","未载","","yes","环保科技公司→多地出具虚假报告","environmental_monitoring_integrity",2024,"行政处罚信息梳理"),
 "RED-REG-004": ("移送公安追究刑事责任（未载判决）","近两千份报告","34万余元","unknown","机动车检验机构→虚假排放检验报告","environmental_monitoring_integrity",2026,"线上筛查CALID异常数据"),
 "RED-REG-005": ("涉案人员被采取强制措施（见原文）","未载","86000元","unknown","企业→中介团伙（虚假采样/编报告/伪造印章）","environmental_monitoring_integrity",2026,"检查"),
 "RED-REG-006": ("罚款146,000元（对主管人员，14.6万元）","未载","","unknown","热电厂制备虚假煤样→年度排放报告","environmental_monitoring_integrity",2025,"现场检查"),
 "RED-REG-007": ("行政处罚（主管人员）","未载","","unknown","钢铁公司主管人员→指使篡改计量数据","environmental_monitoring_integrity",2026,"数据核查"),
 "RED-REG-008": ("调查处理（未载）","16个样品；2份报告","","unknown","检测公司分析人员→推算数据出具报告","environmental_monitoring_integrity",2026,"现场检查+仪器使用记录比对"),
 "RED-REG-009": ("调查处理（未载）","12份报告（9份CEMS比对选择性记录）","","unknown","检测公司→CEMS比对报告","environmental_monitoring_integrity",2026,"专班现场核查"),
 "RED-SEC-001": ("有期徒刑15年，剥夺政治权利5年，没收个人财产5万元","7幅涉密地形图","4万元","no","境外机构索要→博士生扫描提供","national_security_geospatial",2025,"国家安全侦查"),
 "RED-SEC-002": ("相关企业和责任人被依法追责（未载）","未载（多省份测绘）","","unknown","境外A公司→有资质B公司外包→数据出境","national_security_geospatial",2024,"国家安全机关工作发现"),
 "RED-SEC-003": ("相关责任人被依法追责（未载）","数百张照片（一例）","","unknown","境外机构→境内合作/外包→数据外泄","national_security_geospatial",2026,"国家安全机关提示/检查"),
 "RED-SEC-004": ("行政处罚（3万元以下）","未载","","no","个人设站→数据上传境外网站","national_security_meteorological",2026,"国家安全机关工作发现"),
 "RED-SEC-005": ("及时处置（未载）","","","no","个人购入采集仪→境外App自动同步","national_security_meteorological",2026,"国家安全机关工作发现"),
 "RED-SEC-006": ("联合处置并拆除全部违建站点（未载）","多个站点","","no","中外合资A公司→境外服务器","national_security_meteorological",2026,"国家安全/气象部门核查"),
 "RED-ECM-001": ("（报道；无判决）","300元/份；多店月销数万单","300/1000/1400/5000元","unknown","中介（二手平台）→商家","consumer_protection",2026,"记者调查"),
 "RED-ECM-002": ("（报道）","未载","600元/套","unknown","网店→从业者","consumer_protection",2025,"记者调查"),
 "RED-DRK-007": ("none (listing)","未知","未知","unknown","暗网论坛卖家→Telegram","national_security_geospatial",2025,"暗网监测"),
 "RED-DRK-008": ("none (listing)","未知","未知","unknown","暗网交易平台卖家→买家","critical_infrastructure_geospatial",2026,"暗网监测"),
 "RED-TLG-001": ("none","152 files on channel","未知（经管理员）","unknown","频道管理员→订阅者","unknown",2026,"n/a"),
 "RED-TLG-002": ("none","n/a","询价","unknown","服务提供者→客户","unknown",2026,"n/a"),
 "RED-INT-001": ("拟议和解令：10年禁令，无金钱处罚","数亿移动设备","","unknown","数据经纪商→客户","personal_location_privacy",2026,"FTC执法"),
 "RED-INT-002": ("n/a","","","unknown","经纪商→买方","personal_location_privacy",2026,"n/a"),
 "RED-DRK-001": ("none","unknown","unknown","unknown","供应者→买方","other",2026,"索引"),
 "RED-DRK-002": ("none","unknown","unknown","unknown","供应者→买方","other",2026,"索引"),
 "RED-DRK-003": ("none","unknown","unknown","unknown","供应者→买方","personal_location_privacy",2026,"索引"),
 "RED-DRK-004": ("none","unknown","unknown","unknown","供应者→买方","personal_location_privacy",2026,"索引"),
 "RED-DRK-005": ("none","unknown","unknown","unknown","供应者→买方","other",2026,"索引"),
}

# Three-coder consensus overlays for the three gate-passing fields (A vs B2 had kappa>=0.75;
# disagreements were rule-resolved to A, but B1 and B2 are two independent blind passes and were used
# as a tie-break: majority(A,B1,B2), or the conservative value for cross-validation).
OVERRIDES = {
    "RED-SEC-001": {"cross_validation_status": "single_source"},   # both retrieved docs republish the same 保密观 disclosure
    "RED-CRT-012": {"cross_validation_status": "single_source"},   # both docs report the same court case/release
    "RED-TLG-001": {"cross_validation_status": "unverified"},      # Telegram preview is the listing itself, not an official confirmation
    "RED-TLG-002": {"cross_validation_status": "unverified", "asset_type": "gis_layer"},  # majority asset_type
    "RED-DRK-001": {"evidence_of_environmental_link": "indirect", "asset_type": "gis_layer"},  # median env link; majority asset
    "RED-DRK-002": {"evidence_of_environmental_link": "direct"},   # majority (B1=B2=direct); gis_layer -> direct
}

def arbit_final(rid, f, a_val, b_val):
    key = "%s|%s" % (rid, f)
    if key in ARB:
        return ARB[key]["choice"], bool(ARB[key].get("disputed", False))
    return a_val, True  # unresolved -> disputed

finals = []
for rid in sorted(A):
    a, b = A[rid], B[rid]
    rec = json.loads(json.dumps(a))  # start from A (includes price, actors)
    disputed_fields = []
    rule_resolved = []
    for f in FIELDS:
        av, bv = get(a, f), get(b, f)
        if av == bv:
            continue
        k = KAPPA[f]["kappa"]
        if k is not None and k >= 0.75:
            setf(rec, f, av); rule_resolved.append(f)
        else:
            val, disp = arbit_final(rid, f, av, bv)
            setf(rec, f, val)
            if disp: disputed_fields.append(f)
    if rid in OVERRIDES:
        for k, v in OVERRIDES[rid].items():
            if k.startswith("mech."):
                rec["framework_mechanism_evidence"][k.split(".")[1]] = v
            else:
                rec[k] = v
            rule_resolved.append(k + "(consensus)")
    if a["price_or_quantity"] != b["price_or_quantity"]:
        rec["price_or_quantity_alt_B"] = b["price_or_quantity"]
    if a["actors"]["role"] != b["actors"]["role"]:
        rec["actors_role_alt_B"] = b["actors"]["role"]
    meta = META[rid]
    ex = EXTRA.get(rid, ("", "", "", "unknown", "", "unknown", "", ""))
    full = {
        "record_id": rid,
        "source_type": meta["source_type"],
        "source_url": " | ".join([u for u in meta.get("urls", []) if u]),
        "retrieval_date": "2026-12-24",
        "asset_type": rec["asset_type"],
        "transaction_role": rec["transaction_role"],
        "chain_tier": rec["chain_tier"],
        "evidence_of_environmental_link": rec["evidence_of_environmental_link"],
        "price_or_quantity": rec["price_or_quantity"],
        "actors": {"role": rec["actors"]["role"], "type": rec["actors"]["type"]},
        "cross_validation_status": rec["cross_validation_status"],
        "framework_mechanism_evidence": rec["framework_mechanism_evidence"],
        "notes": "Title: %s. Docs: %s. Coding: A/B compared; disputed=%s; rule-resolved=%s. Evidence quotes are in data/records_src/%s.txt." % (
            meta["title"], ", ".join(meta.get("docs", [])), disputed_fields, rule_resolved, rid),
        "sentence_outcome": ex[0], "data_volume": ex[1], "price_point": ex[2], "repeat_offense": ex[3],
        "supply_chain_position": ex[4], "victim_domain": ex[5], "prosecution_year": ex[6], "enforcement_trigger": ex[7],
        "coding_audit": {"disputed_fields": disputed_fields, "rule_resolved_fields": rule_resolved,
                         "coder_A": {f: get(a, f) for f in FIELDS}, "coder_B": {f: get(b, f) for f in FIELDS}},
    }
    if "price_or_quantity_alt_B" in rec: full["price_or_quantity_alt_B"] = rec["price_or_quantity_alt_B"]
    if "actors_role_alt_B" in rec: full["actors_role_alt_B"] = rec["actors_role_alt_B"]
    finals.append(full)

with open(os.path.join(ROOT, "data", "records_final.jsonl"), "w", encoding="utf-8") as fh:
    for r in finals:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")

# mechanism matrix
os.makedirs(os.path.join(ROOT, "data", "analysis"), exist_ok=True)
sts = sorted(set(r["source_type"] for r in finals))
mechs = ["structural", "learning", "demand", "institutional"]
with open(os.path.join(ROOT, "data", "analysis", "mechanism_matrix.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["mechanism"] + ["%s_mean" % s for s in sts] + ["%s_n" % s for s in sts] + ["overall_mean", "n_with_trace(>=1)", "n_corroborated(2)"])
    for m in mechs:
        means = []; ns = []
        for s in sts:
            sub = [r["framework_mechanism_evidence"][m] for r in finals if r["source_type"] == s]
            means.append(round(sum(sub) / len(sub), 3) if sub else None); ns.append(len(sub))
        allv = [r["framework_mechanism_evidence"][m] for r in finals]
        w.writerow([m] + means + ns + [round(sum(allv) / len(allv), 3), sum(1 for v in allv if v >= 1), sum(1 for v in allv if v == 2)])
# triangulation: source types (independent of news?) with >=1 trace
tri = {}
for m in mechs:
    types = sorted(set(r["source_type"] for r in finals if r["framework_mechanism_evidence"][m] >= 1))
    tri[m] = types

# gate
direct_multi = [r["record_id"] for r in finals if r["evidence_of_environmental_link"] == "direct" and r["cross_validation_status"] == "multi_source"]
direct = [r for r in finals if r["evidence_of_environmental_link"] == "direct"]
breakdown = lambda key: {k: sum(1 for r in finals if r[key] == k) for k in sorted(set(r[key] for r in finals))}
status = {
    "n_records": len(finals), "n_direct": len(direct),
    "n_direct_multi_source": len(direct_multi), "direct_multi_source_ids": direct_multi,
    "gate": "GO" if direct_multi else ("WEAK GO" if direct else "NEGATIVE"),
    "disputed_fields_total": sum(len(r["coding_audit"]["disputed_fields"]) for r in finals),
    "triangulation_source_types": tri,
    "M4_met": all(len(v) >= 2 for v in tri.values()),
    "breakdown_source_type": breakdown("source_type"), "breakdown_asset_type": breakdown("asset_type"),
    "breakdown_role": breakdown("transaction_role"), "breakdown_tier": breakdown("chain_tier"),
    "breakdown_env_link": breakdown("evidence_of_environmental_link"),
    "breakdown_cross_validation": breakdown("cross_validation_status"),
}
json.dump(status, open(os.path.join(ROOT, "data", "analysis", "gate_status.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(status, ensure_ascii=False, indent=1))

# ---- SQLite ----
db = os.path.join(ROOT, "data", "illicit_env.sqlite")
if os.path.exists(db): os.remove(db)
con = sqlite3.connect(db); cur = con.cursor()
cur.executescript("""
CREATE TABLE records (record_id TEXT PRIMARY KEY, source_type TEXT, source_url TEXT, retrieval_date TEXT, asset_type TEXT, transaction_role TEXT, chain_tier TEXT, evidence_of_environmental_link TEXT, price_or_quantity TEXT, actors_role TEXT, actors_type TEXT, cross_validation_status TEXT, structural INT, learning INT, demand INT, institutional INT, notes TEXT, sentence_outcome TEXT, data_volume TEXT, price_point TEXT, repeat_offense TEXT, supply_chain_position TEXT, victim_domain TEXT, prosecution_year INT, enforcement_trigger TEXT);
CREATE TABLE cases (case_id TEXT PRIMARY KEY, record_id TEXT, title TEXT, asset TEXT, json TEXT);
CREATE TABLE snapshots (doc_id TEXT PRIMARY KEY, source TEXT, url TEXT, status INT, bytes INT, sha256 TEXT, chars INT, fetched_at TEXT);
CREATE TABLE prices (record_id TEXT, asset_type TEXT, category TEXT, low_rmb REAL, high_rmb REAL, unit TEXT, raw_text TEXT, note TEXT);
CREATE TABLE enforcement_events (date TEXT, event TEXT, source_doc TEXT, quote_in_snapshot INT, quote TEXT);
CREATE TABLE audit_log (ts TEXT, action TEXT, detail TEXT);
CREATE TABLE reliability (field TEXT PRIMARY KEY, kappa REAL, agreement REAL, n INT, n_disagree INT, gate_pass_075 INT);
""")
for r in finals:
    cur.execute("INSERT INTO records VALUES (%s)" % ",".join(["?"] * 25),
        (r["record_id"], r["source_type"], r["source_url"], r["retrieval_date"], r["asset_type"], r["transaction_role"], r["chain_tier"],
         r["evidence_of_environmental_link"], r["price_or_quantity"], r["actors"]["role"], r["actors"]["type"], r["cross_validation_status"],
         r["framework_mechanism_evidence"]["structural"], r["framework_mechanism_evidence"]["learning"], r["framework_mechanism_evidence"]["demand"],
         r["framework_mechanism_evidence"]["institutional"], r["notes"], r["sentence_outcome"], r["data_volume"], r["price_point"], r["repeat_offense"],
         r["supply_chain_position"], r["victim_domain"], r["prosecution_year"], r["enforcement_trigger"]))
for fn in sorted(os.listdir(os.path.join(ROOT, "data", "cases"))):
    if fn.endswith(".json") and not fn.startswith("_"):
        c = json.load(open(os.path.join(ROOT, "data", "cases", fn), encoding="utf-8"))
        cur.execute("INSERT OR REPLACE INTO cases VALUES (?,?,?,?,?)", (c["case_id"], c["record_id"], c["title"], c["asset"], json.dumps(c, ensure_ascii=False)))
for r in json.load(open(os.path.join(ROOT, "data", "corpus_index.json"), encoding="utf-8")):
    cur.execute("INSERT OR REPLACE INTO snapshots VALUES (?,?,?,?,?,?,?,?)", (r["doc_id"], r["source"], r["url"], r["status"], r["bytes"], r["sha256"], r["chars"], r["fetched_at"]))
for p in csv.DictReader(open(os.path.join(ROOT, "data", "analysis", "prices.csv"), encoding="utf-8")):
    cur.execute("INSERT INTO prices VALUES (?,?,?,?,?,?,?,?)", (p["record_id"], p["asset_type"], p["category"], float(p["low_rmb"]), float(p["high_rmb"]), p["unit"], p["raw_text"], p["note"]))
for e in csv.DictReader(open(os.path.join(ROOT, "data", "analysis", "enforcement_events.csv"), encoding="utf-8")):
    cur.execute("INSERT INTO enforcement_events VALUES (?,?,?,?,?)", (e["date"], e["event"], e["source_doc"], int(e["quote_in_snapshot"] == "True"), e["quote"]))
for f in REL["fields"]:
    cur.execute("INSERT INTO reliability VALUES (?,?,?,?,?,?)", (f["field"], f["kappa"], f["agreement"], f["n"], f["n_disagree"], 1 if f["gate_pass_075"] else 0))
cur.executemany("INSERT INTO audit_log VALUES (?,?,?)", [
    ("2026-12-24T09:32:51+08:00", "compliance_audit", "103 snapshots scanned; 0 PII ID hits; 1 phone-pattern hit; 0 URLs outside allowlist after amendment v1.1 (post hoc)"),
    ("2026-12-24", "dual_coding", "Encoder A (full codebook) + Encoder B (paraphrased codebook, separate context) + arbitration C on kappa<0.75 fields"),
])
con.commit(); con.close()
print("db written:", db)
