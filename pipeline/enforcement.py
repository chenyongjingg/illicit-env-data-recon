# -*- coding: utf-8 -*-
import os, re, csv
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
CORP = os.path.join(ROOT, "data", "corpus")
def norm(s): return re.sub(r"\s+", " ", s).strip()
def check(q, doc):
    t = norm(open(os.path.join(CORP, doc + ".txt"), encoding="utf-8").read())
    return norm(q) in t
EV = [
 ("2017-01-01", "两高环境污染刑事案件司法解释施行：篡改伪造环境监测数据以破坏计算机信息系统罪论处（第十条）", "court__sh_first_case_acef", "《最高人民法院、最高人民检察院关于办理环境污染刑事案件适用法律若干问题的解释》第十条第二款规定"),
 ("2018-05-30", "临汾监测数据造假案一审判决：16人以破坏计算机信息系统罪获刑", "court__mee_linfen_2018_tongbao", "2018年5月30日，山西省晋中市榆次区人民法院以“破坏计算机信息系统罪”对涉案16人作出判决"),
 ("2021-03-01", "刑法修正案（十一）施行：提供虚假证明文件罪适用于承担环境监测职责的中介组织人员", "regulator__mee_2024_batch18", "根据《中华人民共和国刑法修正案（十一）》和《最高人民法院 最高人民检察院关于办理环境污染刑事案件适用法律若干问题的解释》的相关规定"),
 ("2022-03-14", "生态环境部通报中碳能投等4机构碳排放报告数据弄虚作假（31个工作组专项监督帮扶）", "regulator__mee_2022_carbon_4inst", "2021年10-12月，生态环境部组织31个工作组开展碳排放报告质量专项监督帮扶"),
 ("2022-01-01", "五部门自2022年起开展第三方环保服务机构弄虚作假问题专项整治", "regulator__mee_2025_presser", "2022年起，生态环境部联合最高人民法院、最高人民检察院、公安部、市场监管总局开展第三方环保服务机构弄虚作假问题专项整治"),
 ("2023-08-08", "法释〔2023〕7号：违法所得30万元以上作为提供虚假证明文件罪“情节严重”标准", "court__shaanxi_railway_case", "《最高人民法院、最高人民检察院关于办理污染环境刑事案件适用法律若干问题的解释》（法释〔2023〕7号，以下简称《解释》）第十条第一款"),
 ("2024-08-08", "生态环境部公布第十八批执法典型案例（第三方环保服务机构弄虚作假领域，6案）", "regulator__mee_2024_batch18", "2024年8月8日，生态环境部公布打击第三方机构弄虚作假领域的6个典型案例"),
 ("2026-10-19", "最高检、检察日报报道上海嘉定检察建议：逾百家机构中超四分之一曾因数据造假受行政处罚", "court__spp_jiading_202610", "辖区从事生态环境技术服务的机构逾百家，其中曾因数据造假等违法行为被给予行政处罚的占比超四分之一"),
 ("2026-11", "湖北2026年第七批典型案例集中公布5起监测机构弄虚作假案（仪器日志取证）", "regulator__huangshi_2026_batch7", "此次公布的典型案例共5起"),
]
rows = []
for d, e, doc, q in EV:
    ok = check(q, doc)
    rows.append({"date": d, "event": e, "source_doc": doc, "quote_in_snapshot": ok, "quote": q if ok else ""})
with open(os.path.join(ROOT, "data", "analysis", "enforcement_events.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("events:", len(rows), "verified:", sum(r["quote_in_snapshot"] for r in rows))
for r in rows:
    if not r["quote_in_snapshot"]: print("  NOT VERIFIED:", r["event"][:40])
