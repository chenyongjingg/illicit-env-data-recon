# -*- coding: utf-8 -*-
"""EXP-39 (SA Phase 2, re-specified per red team SA1): link-by-link Tier-1 evidence audit of the
"record fraud as supply-chain crime" frame, plus verbatim crime-script stages for three cases.

Tier-1 fields only: record_id, source_type, asset_type, enforcement_trigger (verbatim string), repeat_offense.
Tier-2 interpretive fields (transaction_role, chain_tier, actors.type, framework_mechanism_evidence) are NOT used.
The compliance-case universe is the 18 base records with asset_type environmental_monitoring and source_type in
{court, procuratorate, regulator} (the three weather-data records are excluded) plus the 13 expansion cases.

Trigger coding rule (mechanical, applied to the verbatim trigger string; the raw string is kept beside the code):
  1. external_signal            if the string names an independent data signal: 数据异常 / 比对 / 视频 / CALID / 仪器使用记录 / 数据核查 / 监控视频
  2. inspection_or_campaign     else if it contains 检查 / 核查 / 帮扶 / 专项行动 / 应急管控 / 巡
  3. case_selection_or_other    otherwise (检察办案, 典型案例, 行政处罚信息梳理, ...)
Outputs: results/exp39_node_audit.csv, results/exp39_summary.json, results/exp39_crime_script.csv
"""
import os, json, re
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
recs = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8")]
ex = pd.read_csv(os.path.join(ROOT, "data", "expansion_records.csv"))
EXT = ["数据异常", "比对", "视频", "CALID", "仪器使用记录", "数据核查", "监控视频"]
INS = ["检查", "核查", "帮扶", "专项行动", "应急管控", "巡"]
def code_trigger(s):
    s = str(s)
    if any(k in s for k in EXT): return "external_signal"
    if any(k in s for k in INS): return "inspection_or_campaign"
    return "case_selection_or_other"
base_comp = [r for r in recs if r["asset_type"] == "environmental_monitoring" and r["source_type"] in ("court", "procuratorate", "regulator")]
assert len(base_comp) == 18, len(base_comp)
rows = []
for r in base_comp:
    rows.append(dict(record_id=r["record_id"], source_type=r["source_type"], enforcement_trigger=r["enforcement_trigger"], trigger_class=code_trigger(r["enforcement_trigger"]),
                     repeat_offense=r["repeat_offense"], has_sentence_outcome=bool(str(r.get("sentence_outcome", "")).strip() not in ("", "None", "nan")),
                     asset_type=r["asset_type"]))
au = pd.DataFrame(rows).sort_values("record_id")
au.to_csv(os.path.join(RES, "exp39_node_audit.csv"), index=False, lineterminator="\n")
from collections import Counter
trig = Counter(au.trigger_class); rep18 = Counter(au.repeat_offense); rep40 = Counter(str(r["repeat_offense"]) for r in recs)
ext_yes = int(((au.trigger_class == "external_signal") & (au.repeat_offense == "yes")).sum())
summary = {
 "universe": {"base_records": len(recs), "expansion_entries": int(len(ex)), "expansion_new_cases": 13, "compliance_base_records": len(base_comp),
              "excluded_base_records": len(recs) - len(base_comp), "excluded_note": "3 weather-data acquisition records + 19 other asset types (location trace, GIS layer, remote sensing, other, darknet/telegram/news/academic)"},
 "trigger_coding": {"rule": "external_signal keywords %s; inspection/campaign %s; else case_selection_or_other" % (EXT, INS),
                    "counts_18": dict(trig), "share_external": round(trig.get("external_signal", 0) / len(au), 3),
                    "records_by_class": {k: sorted(au[au.trigger_class == k].record_id.tolist()) for k in ["external_signal", "inspection_or_campaign", "case_selection_or_other"]}},
 "repeat_offense": {"compliance_18": dict(rep18), "base_40": dict(rep40), "note": "Tier-1 field repeat_offense; unknown is reported, not imputed"},
 "expansion_layer": {"fields_present": [c for c in ex.columns], "has_trigger_field": False, "has_repeat_field": False,
                     "quote_verified": int((ex["quote_verified"].astype(str).str.lower() == "true").sum()) if "quote_verified" in ex.columns else None,
                     "note": "the expansion table carries verbatim quotes, volume, amount and layer, but no structured enforcement-trigger or repeat-offence field; triggers and repeats are therefore not coded for the 13 expansion cases"},
 "sentence_outcome_present": int(au.has_sentence_outcome.sum()),
 "frame_nodes_tier1_status": {
   "legitimate_demand": "no Tier-1 record-level field (case narratives only) -> interpretation",
   "third_party_supply": "Tier-1 source_type + verbatim actor strings in case text; transaction_role/chain_tier are Tier-2",
   "technically_complete_fabrication": "verbatim conduct in case text (Tier-1 quotes)",
   "external_detection": "Tier-1 enforcement_trigger coded: %d of 18 name an external data signal; %d inspection/campaign; %d case selection/other" % (trig.get("external_signal", 0), trig.get("inspection_or_campaign", 0), trig.get("case_selection_or_other", 0)),
   "repeat_and_institutional_lag": "Tier-1 repeat_offense: yes %d / no %d / unknown %d of 18; legal amendment dates from primary instruments" % (rep18.get("yes", 0), rep18.get("no", 0), rep18.get("unknown", 0)),
   "public_models_inherit_contamination": "no Tier-1 record; simulation scenario only (EXP-28/29/34)"},
}
json.dump(summary, open(os.path.join(RES, "exp39_summary.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: summary[k] for k in ["trigger_coding", "repeat_offense"]}, ensure_ascii=False, indent=1))

# ---------- verbatim crime-script stages (three cases) ----------
def packet_text(rec):
    return open(os.path.join(ROOT, "data", "records_src", rec + ".txt"), encoding="utf-8").read()
def docs(rec):
    t = packet_text(rec); out = {}
    for m in re.finditer(r"### DOC: (\S+)\nURL: (\S+)", t):
        start = m.end(); nxt = t.find("### DOC:", start); out[m.group(1)] = (m.group(2), t[start: nxt if nxt > 0 else len(t)])
    return out
SCRIPT = {
 "RED-REG-004": {"label": "Shenzhen Longgang (vehicle-emission certificate, scale market)", "stages": [
   ("service_and_technical_execution", "regulator__gd_2026_batch3", "在2023年2月至2024年11月期间出具的机动车检验报告中，存在近两千份不同品牌、型号机动车OBD控制单元CALID代码相同"),
   ("payment", "regulator__gd_2026_batch3", "近两千份检验（测）报告收费金额为34万余元"),
   ("external_discovery", "regulator__gd_2026_batch3", "本案坚持“线上筛查+线下核验”，以CALID“网红码”、异车同码等异常数据比对锁定机构与车辆范围"),
   ("outcome_referral", "regulator__gd_2026_batch3", "龙岗管理局已将问题线索移交至公安机关，公安机关已受理并依法立案侦查")]},
 "RED-CRT-007": {"label": "Nanjing (environmental monitoring reports; full-chain fabrication, repeat offending)", "stages": [
   ("demand_and_acceptance", "court__xdkb_nanjing_case", "曹某平要求业务“能收尽收”，全然不顾公司的业务承接能力和采样人手数量"),
   ("sampling", "court__jschina_nanjing_case", "无组织废气检测曾长期在办公地点“空抽”采样"),
   ("analysis", "court__jschina_nanjing_case", "在没有样品的情况下，自己就被授意直接写分析报告，根据合格的结果倒推，再伪造填写数据"),
   ("sign_off", "court__jschina_nanjing_case", "伪造的采样记录需要其他部门人员在采样员处签字，在遭到拒绝后公司副总经理钱某就会出面协调，动员大家配合签字"),
   ("payment", "court__xdkb_nanjing_case", "检测总费用合计1579003元"),
   ("concealment", "court__xdkb_nanjing_case", "通过解散工作群、删除采样聊天记录等手段试图遮掩违法行为"),
   ("repeat_offending", "court__xdkb_nanjing_case", "早在2021年11月、2022年9月，该公司就因提供虚假证明文件，先后两次被当地生态环境部门予以行政处罚"),
   ("external_discovery", "court__xdkb_nanjing_case", "2023年7月，生态环境部在检查中发现该公司存在其他提供虚假检测报告的情况，遂将线索移交当地生态环境局"),
   ("outcome", "court__xdkb_nanjing_case", "玄武法院作出一审判决：曹某平、钱某、郑某生犯提供虚假证明文件罪，分别被判处2年3个月至1年6个月不等刑期")]},
 "RED-CRT-001": {"label": "Linfen (contrast: public demand, insider interference with national monitoring stations)", "stages": [
   ("demand_inside_government", "court__people_linfen_2018", "临汾市环保局原局长张文清授意局办公室主任张烨和监测站聘用人员张永鹏，组织指使许冬等人故意实施破坏环境空气自动监测数据行为"),
   ("recruitment_payment", "court__mee_linfen_2018_tongbao", "张永鹏以每人每月3000元拉拢李皇涛、景国柱、陆钟山、许冬等11人参与"),
   ("technical_execution", "court__people_linfen_2018", "通过堵塞采样头、向监测设备洒水等方式，对全市6个国控空气自动监测站实施干扰近百次，导致监测数据严重失真达53次"),
   ("insider_in_operator", "court__mee_linfen_2018_tongbao", "先河公司驻临汾运维人员崔勇勇、张安分别收取好处费1000、2000元,为张永鹏等人作案通风报信，提供便利"),
   ("prior_warning", "court__people_linfen_2018", "2017年1月19日，临汾市政府因大气环境质量持续恶化、二氧化硫浓度长时间“爆表”问题被原环境保护部约谈"),
   ("external_discovery", "court__people_linfen_2018", "2018年3月底生态环境部组织检查发现，临汾市6个国控空气自动监测站部分监测数据异常，采样系统受到人为干扰"),
   ("outcome", "court__mee_linfen_2018_tongbao", "以“破坏计算机信息系统罪”对涉案16人作出判决:判处张文清有期徒刑两年")]},
}
rows = []; bad = []
for rec, spec in SCRIPT.items():
    d = docs(rec)
    for stage, doc, quote in spec["stages"]:
        url, text = d.get(doc, ("", ""))
        ok = quote in text.replace("\n", "")
        if not ok:
            # fallback: search packet as whole (whitespace-normalised)
            ok = quote in packet_text(rec).replace("\n", "")
        if not ok: bad.append((rec, stage, doc, quote[:30]))
        rows.append(dict(record_id=rec, case_label=spec["label"], stage=stage, doc=doc, url=url, quote=quote, verified_substring=bool(ok)))
cs = pd.DataFrame(rows); cs.to_csv(os.path.join(RES, "exp39_crime_script.csv"), index=False, lineterminator="\n")
print("crime script rows:", len(cs), "verified:", int(cs.verified_substring.sum()), "bad:", bad)
