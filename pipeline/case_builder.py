# -*- coding: utf-8 -*-
"""Build case files: timeline + role network + price points + 3 verbatim quotes (all quote strings verified in corpus)."""
import os, re, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
CORP = os.path.join(ROOT, "data", "corpus")
OUT = os.path.join(ROOT, "data", "cases"); os.makedirs(OUT, exist_ok=True)

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

def find_quote(q, docs):
    for d in docs:
        t = norm(open(os.path.join(CORP, d + ".txt"), encoding="utf-8").read())
        if norm(q) in t:
            return d
    raise AssertionError("quote not found verbatim: " + q[:60])

CASES = [
 {"case_id": "CASE-01", "record_id": "RED-CRT-001", "title": "Linfen air-quality monitoring falsification (Shanxi, 2017-2018)",
  "asset": "environmental_monitoring", "docs": ["court__mee_linfen_2018_tongbao", "court__people_linfen_2018", "court__xinhua_linfen_2018"],
  "timeline": [("2017-03", "Linfen EPB director instructs office and hired staff to interfere with 6 national air-monitoring stations"),
               ("2017-04 to 2018-03", "Stations interfered >100 times; data seriously distorted 53 times"),
               ("2018-03-28", "National monitoring centre flags anomalies; MEE inspection finds sampling systems tampered; case transferred to police"),
               ("2018-05-30", "Yuci District Court (Jinzhong) convicts 16 people of destroying computer information systems"),
               ("2018-08", "MEE and Shanxi government publicly summon Linfen mayor; 先河 contract for 25 stations in Shanxi terminated, deposit forfeited")],
  "roles": [("Official (demand/initiator)", "Linfen EPB director Zhang Wenqing", "insider"),
            ("Organiser", "Office head Zhang Ye; hired station worker Zhang Yongpeng", "insider"),
            ("Field operators", "11 recruited staff, paid RMB 3,000/person/month, coordinated via WeChat group", "insider"),
            ("Third-party O&M", "Hebei Xianhe (先河) O&M staff Cui Yongyong, Zhang An — received 1,000 / 2,000 RMB hush money", "vendor")],
  "prices": [("RMB 1,000 / 2,000", "hush money to two third-party O&M staff"),
             ("RMB 3,000 per person per month", "payment to recruited field operators"),
             ("RMB 16,000", "payment to remotely block surveillance video (failed)")],
  "quotes": ["2017年4月至2018年3月，临汾市6个国控站点共受到干扰上百次，监测数据严重失真53次。",
             "先河公司驻临汾运维人员崔勇勇、张安分别收取好处费1000、2000元,为张永鹏等人作案通风报信，提供便利。",
             "张永鹏以每人每月3000元拉拢李皇涛、景国柱、陆钟山、许冬等11人参与，传授作案手段、提供作案工具，并建立名为“兄弟”的微信群统一指挥。"],
  "network": {"nodes": ["EPB director", "Office head", "Hired station worker", "11 field operators", "3rd-party O&M staff", "Pollution source"],
              "edges": [["EPB director", "Office head"], ["EPB director", "Hired station worker"], ["Hired station worker", "11 field operators"], ["Hired station worker", "3rd-party O&M staff"], ["3rd-party O&M staff", "Hired station worker"]]}},

 {"case_id": "CASE-02", "record_id": "RED-CRT-006", "title": "Xi'an testing company 'guaranteed pass' false monitoring reports (2021-2024)",
  "asset": "environmental_monitoring", "docs": ["court__shaanxi_railway_case", "court__spc_2024_env_cases"],
  "timeline": [("2021-03", "Start of falsification: false sampling, fabricated raw records, altered analyses"),
               ("2021-03 to case", "3,076 monitoring reports issued; 222 confirmed false, covering 44 clients in 5 cities"),
               ("2024-09-18", "Xi'an Railway Transport Court judgment (2024) 陕7102刑初18号; company fined RMB 200,000; six managers sentenced 9-14 months + occupational ban"),
               ("2025-02-20", "Entered the People's Court Case Database (2025-11-1-174-001)"),
               ("2025-03", "Case cited in the SPC work report")],
  "roles": [("Testing company (supply)", "Xi'an testing & calibration company; '包合格' business model", "vendor"),
            ("Management", "Actual controller Shi, plus sampling/technical/quality/lab heads (6 defendants)", "insider"),
            ("Clients (demand)", "44 commissioning units across energy, chemical, steel, auto repair, hospitals, restaurants", "vendor")],
  "prices": [("RMB 760,000+ illegal gains", "from 222 false reports"),
             ("RMB 200,000 fine", "on the company; RMB 10,000-50,000 fines on six individuals"),
             ("222 of 3,076 reports false", "reports issued since 2021-03")],
  "quotes": ["自2021年3月起至案发，西安某检测校准有限公司在开展环境监测业务过程中弄虚作假，共出具各类监测报告3076份。",
             "经调查核实，其中222份监测报告在采样、实验分析等环节存在弄虚作假行为，属于虚假监测报告。",
             "报告显示，某公司以“包合格”承揽环境监测业务，出具虚假报告222份，获利76万余元，陕西法院以提供虚假证明文件罪对该公司和责任人员定罪判刑，并发出司法建议促推治理。"],
  "network": {"nodes": ["Commissioning firms (44)", "Testing company", "Controller", "Sampling lead", "Technical/quality leads"],
              "edges": [["Commissioning firms (44)", "Testing company"], ["Testing company", "Controller"], ["Controller", "Sampling lead"], ["Controller", "Technical/quality leads"]]}},

 {"case_id": "CASE-03", "record_id": "RED-CRT-007", "title": "Nanjing environmental testing company: 85 false reports across 55 clients (2023)",
  "asset": "environmental_monitoring", "docs": ["court__jschina_nanjing_case", "court__xdkb_nanjing_case"],
  "timeline": [("2021-11 / 2022-09", "Company twice administratively punished for false certification documents"),
               ("2023-01 to 2023-07", "85 false reports issued to 55 clients (45 of them key regulated units); total testing fees RMB 1,579,003"),
               ("2023-07", "MEE inspection finds leads; case transferred to police; qualification certificate revoked 2024-08"),
               ("2024 (end)", "Xuanwu District Court first instance: company fined RMB 1,000,000; three managers sentenced 2y3m to 1y6m"),
               ("2025-03-13", "Nanjing Intermediate Court (environmental resources tribunal) rejects appeal, judgment effective")],
  "roles": [("Testing company (supply)", "Environmental technology group; multi-department falsification ('空抽' sampling, back-calculated data)", "vendor"),
            ("Managers", "Cao (controller), Qian (business head), Zheng — sentenced to prison", "insider"),
            ("Samplers", "Staff instructed to fabricate; not criminally prosecuted", "insider"),
            ("Clients (demand)", "55 commissioning firms, 45 key regulated units", "vendor")],
  "prices": [("RMB 1,579,003", "total testing fees of the 85 false reports, treated in full as illegal gains"),
             ("RMB 1,000,000 fine", "on company; RMB 120,000-300,000 fines on three managers"),
             ("85 reports / 55 firms", "Jan-Jul 2023")],
  "quotes": ["经查实，2023年1月至7月，白某环境科技公司向55家委托企业出具的85份检验检测报告均存在弄虚作假问题，其中45家企业还是本地环境监管重点单位。",
             "甚至公然在办公室里“空抽”采样，给企业出具“合格”的监测数据。",
             "经查实，该环境科技公司2023年1月至7月期间，向委托企业出具的几十份检测报告均存在弄虚作假的问题，检测总费用合计1579003元。"],
  "network": {"nodes": ["Commissioning firms (55)", "Testing company", "Controller Cao", "Business head Qian", "Sampling/analysis staff"],
              "edges": [["Commissioning firms (55)", "Testing company"], ["Testing company", "Controller Cao"], ["Controller Cao", "Business head Qian"], ["Business head Qian", "Sampling/analysis staff"]]}},

 {"case_id": "CASE-04", "record_id": "RED-CRT-010", "title": "Shanghai Pudong: telecom insider selling base-station location traces (2024-2025)",
  "asset": "location_trace", "docs": ["court__gmw_pudong_114", "court__shfzb_pudong_114"],
  "timeline": [("2024-10", "Zhang and Huang take orders via overseas messaging software; instruct telecom O&M engineer Li to query base-station positioning"),
               ("2025-05", "Suspects arrested"),
               ("2025-09-24 / 26", "Prosecution for infringing citizens' personal information; attached civil public-interest suit"),
               ("2025-12-22 / 23", "Civil mediation; criminal judgment: 3y6m to 1y imprisonment, fines RMB 40,000-500,000"),
               ("validation", "81 phone numbers checked; 51 within 1 km of actual location; >1,000 location records queried")],
  "roles": [("Order brokers", "Zhang, Huang — take orders via overseas software, crypto settlement", "broker"),
            ("Insider", "Li — O&M engineer at a telecom company, queries base-station location by job access", "insider"),
            ("Relay", "Yang — passes results, earns RMB 30,000+", "broker"),
            ("Upstream buyers", "Unnamed upstream illicit actors", "unknown")],
  "prices": [("RMB 1,140,000+", "joint illegal gains of Li, Huang, Zhang"),
             ("RMB 30,000+", "Yang's gains"),
             ("1,000+ location records", "queried; 51/81 tested within 1 km accuracy")],
  "quotes": ["2024年10月起，张某与黄某通过境外软件承接“订单”，指使在某通信公司担任运维工程师的李某利用职务之便违规查询指定手机号码的基站定位信息。",
             "李某反馈包含经纬度、地图点位、具体时间的查询结果，由杨某在其中传递信息，最终出售给上游不法分子。",
             "对此，办理此案的检察官引导公安机关对涉及上海的81个涉案手机号码进行位置信息核查，其中51个手机号码的位置查询结果与实际位置误差不超过1公里。"],
  "network": {"nodes": ["Upstream buyers", "Zhang/Huang (brokers)", "Telecom O&M engineer Li (insider)", "Yang (relay)"],
              "edges": [["Upstream buyers", "Zhang/Huang (brokers)"], ["Zhang/Huang (brokers)", "Telecom O&M engineer Li (insider)"], ["Telecom O&M engineer Li (insider)", "Yang (relay)"], ["Yang (relay)", "Upstream buyers"]]}},

 {"case_id": "CASE-05", "record_id": "RED-SEC-001", "title": "PhD student selling seven classified terrain maps to an overseas institution (2004, disclosed 2025)",
  "asset": "gis_layer", "docs": ["security__gmw_shaxx_map_15yr", "security__thepaper_shaxx_map"],
  "timeline": [("2004-07", "Provincial tourism bureau signs tourism-development aid project with overseas R institution"),
               ("2004 onwards", "R staff repeatedly request classified terrain maps and promise payment; Sha scans 7 maps and emails them"),
               ("disclosure 2025-11", "State Secrets Bureau discloses case: RMB 40,000 gain; 15-year sentence, 5-year deprivation of political rights, RMB 50,000 property confiscated")],
  "roles": [("Overseas demand", "R institution staff Teng and Qian — request maps, promise payment", "unknown"),
            ("Supplier (insider)", "PhD student Sha — scans and transmits 7 classified terrain maps, hand-draws military target locations", "insider")],
  "prices": [("RMB 40,000", "payment received for 7 classified terrain maps"),
             ("RMB 50,000", "personal property confiscated; 15 years imprisonment")],
  "quotes": ["其间，境外R机构工作人员藤某某、前某某多次向沙某某索要涉密地形图并承诺给予报酬，沙某某未能经得住金钱诱惑，私自扫描了7幅涉密地形图，发送至藤某某、前某某的个人邮箱，获利4万元。",
             "最终，沙某某因为境外刺探、非法提供国家秘密罪，被判处有期徒刑15年，剥夺政治权利5年，并处没收个人财产人民币5万元。",
             "2004年7月，A省旅游局与境外R机构签署旅游开发援助项目。"],
  "network": {"nodes": ["Overseas R institution (demand)", "Teng/Qian", "PhD student Sha (supplier)"],
              "edges": [["Overseas R institution (demand)", "Teng/Qian"], ["Teng/Qian", "PhD student Sha (supplier)"]]}},

 {"case_id": "CASE-06", "record_id": "RED-CRT-002", "title": "Shanghai Jiading: outsourced O&M firms falsify data to conceal discharge (2024-2026)",
  "asset": "environmental_monitoring", "docs": ["court__spp_jiading_202610", "court__jcrb_meiyan_202610"],
  "timeline": [("2024", "Two third-party firms falsify monitoring data, using night-time sampling suspension, to help a key polluting firm discharge ammonia-nitrogen wastewater into the Yangtze"),
               ("post-2024", "Two field O&M staff convicted of environmental pollution crime; firm and two third-party firms each fined >RMB 300,000"),
               ("2026-10", "SPP and Procuratorate Daily report the case; Jiading Procuratorate issues social governance procuratorial recommendation"),
               ("2026-10", "Survey of 700+ administrative penalty documents: of >100 environmental technical service firms in the district, >1/4 had been penalised for data falsification")],
  "roles": [("Polluting firm (demand)", "Municipal key regulated enterprise outsourcing wastewater treatment and online monitoring O&M separately", "vendor"),
            ("Third-party firms (supply)", "Two environmental technical service firms — falsified data, night-time sampling suspension", "vendor"),
            ("Field O&M staff", "Two staff convicted of environmental pollution crime", "insider")],
  "prices": [("> RMB 300,000 each", "administrative fines on the polluting firm and the two third-party firms (not a transaction price)"),
             (">1/4 of >100 firms", "had prior administrative penalties for data falsification")],
  "quotes": ["2024年，这两家生态环境技术服务机构伪造监测数据，通过夜间停采等方式帮助该企业偷排，导致大量氨氮超标废水直排长江流域。",
             "两名第三方机构现场运维人员因犯污染环境罪被刑事处罚；",
             "辖区从事生态环境技术服务的机构逾百家，其中曾因数据造假等违法行为被给予行政处罚的占比超四分之一"],
  "network": {"nodes": ["Polluting firm (demand)", "Third-party wastewater firm", "Third-party monitoring O&M firm", "Field O&M staff", "Regulator/Procuratorate"],
              "edges": [["Polluting firm (demand)", "Third-party wastewater firm"], ["Polluting firm (demand)", "Third-party monitoring O&M firm"], ["Third-party monitoring O&M firm", "Field O&M staff"], ["Regulator/Procuratorate", "Third-party monitoring O&M firm"]]}},
 {"case_id": "CASE-07", "record_id": "RED-REG-004", "title": "Shenzhen Longgang: motor-vehicle emission testing certificates at scale (~2,000 reports, 2023-2024)",
  "asset": "environmental_monitoring", "docs": ["regulator__gd_2026_batch3"],
  "timeline": [("2023-02 to 2024-11", "Testing company issues motor-vehicle inspection reports in which nearly 2,000 vehicles of different makes/models share the same OBD CALID code"),
               ("2025-02", "Longgang bureau inspection reviews historical inspection records and identifies the CALID anomaly"),
               ("2025-02 onwards", "Case filed; leads transferred to public security (criminal investigation accepted)"),
               ("2026 (batch 3)", "Guangdong Department of Ecology and Environment publishes the case among third-party service institution typical cases")],
  "roles": [("Testing company (supply)", "Motor vehicle testing company issuing inspection reports", "vendor"),
            ("Vehicle owners / repair intermediaries (demand)", "Vehicles that would not pass the OBD check", "unknown"),
            ("Regulator", "Shenzhen Ecology and Environment Bureau, Longgang Administration; Guangdong DEP", "insider")],
  "prices": [("RMB 340,000+", "total fees for nearly 2,000 inspection reports (derived ~170 RMB per report)"),
             ("~2,000 reports", "Nov 2023-Nov 2024; same CALID across different vehicles"),
             ("No fine amount stated in this case", "case transferred to public security for criminal investigation")],
  "quotes": ["2025年2月，深圳市生态环境局龙岗管理局执法人员前往某汽车检测有限公司进行执法检查，经现场调取该公司历史检验记录，发现该公司在2023年2月至2024年11月期间出具的机动车检验报告中，存在近两千份不同品牌、型号机动车OBD控制单元CALID代码相同；",
             "根据日报表、财务台账清单核算，近两千份检验（测）报告收费金额为34万余元。",
             "本案坚持“线上筛查+线下核验”，以CALID“网红码”、异车同码等异常数据比对锁定机构与车辆范围；"],
  "network": {"nodes": ["Vehicles needing OBD pass (demand)", "Testing company (supply)", "OBD/CALID anomaly", "Regulator"],
              "edges": [["Vehicles needing OBD pass (demand)", "Testing company (supply)"], ["Testing company (supply)", "OBD/CALID anomaly"], ["Regulator", "OBD/CALID anomaly"], ["Regulator", "Testing company (supply)"]]}},

 {"case_id": "CASE-08", "record_id": "RED-REG-002", "title": "Xiamen Kailixin: 205 false monitoring reports for 75 polluting units (2022-2024)",
  "asset": "environmental_monitoring", "docs": ["regulator__mee_2024_batch18"],
  "timeline": [("2022-01 to 2024-03", "Company issues 205 false monitoring reports to 75 polluting units across 5 cities in Fujian; bank receipts > RMB 530,000"),
               ("2023-09", "Zhangzhou inspectors find sampling time on a self-monitoring report does not match plant video; no sampling performed"),
               ("2024-03-27", "Province-wide screening of sales staff and coverage prompts a special task force; surprise inspection finds altered lab data, false spectra, shortened sampling, fabricated records and times"),
               ("2024-08-08", "MEE publishes the case in the 18th batch of typical enforcement cases against third-party service institutions")],
  "roles": [("Testing company (supply)", "Xiamen Kailixin Testing Technology Co. — lab data altered, false spectra, fabricated sampling records", "vendor"),
            ("Polluting units (demand)", "75 regulated discharge units across 5 cities", "vendor"),
            ("Regulator", "Zhangzhou and Xiamen ecology and environment bureaus; Fujian enforcement corps", "insider")],
  "prices": [("RMB 530,000+", "bank receipts identified (derived ~2,585 RMB per report)"),
             ("205 false reports / 75 firms", "Jan 2022-Mar 2024"),
             ("Criminal referral threshold", "illegal gains > RMB 300,000 under the 2023 interpretation")],
  "quotes": ["经查，凯力信公司存在修改实验室分析数据、使用虚假谱图、缩短采样时长、篡改采样原始记录、伪造时间等多种造假痕迹，2022年1月至2024年3月期间，共向全省5个地市75家排污单位出具虚假监测报告205份，初步查到银行回执金额53万余元，初步判断符合“违法所得三十万元以上的”刑事责任追究条件。",
             "2023年9月，漳州市生态环境局执法人员对某企业进行现场检查发现，该企业委托厦门凯力信检测技术有限公司（以下简称凯力信公司）开展的自行监测报告采样时间和厂区监控视频显示时间不符，存在未实施采样、伪造监测数据的违法行为，随即调查取证并依法实施行政处罚。",
             "福建省生态环境保护综合执法总队收到相关信息后，从全省范围摸排凯力信公司业务员数量、业务覆盖范围等情况，初步判断存在业务能力与业务量不匹配问题，遂将有关线索移交至厦门市生态环境局开展专案查办。"],
  "network": {"nodes": ["75 polluting units (demand)", "Kailixin testing company (supply)", "Sales staff", "Sampling/analysis staff", "Regulator"],
              "edges": [["75 polluting units (demand)", "Kailixin testing company (supply)"], ["Kailixin testing company (supply)", "Sales staff"], ["Kailixin testing company (supply)", "Sampling/analysis staff"], ["Regulator", "Kailixin testing company (supply)"]]}},

 {"case_id": "CASE-09", "record_id": "RED-CRT-011", "title": "Pei County: vehicle-track black market chain (crawler + GPS 'stickers', 2025-2026)",
  "asset": "location_trace", "docs": ["court__jsjc_cheliang_202610"],
  "timeline": [("2025-05", "A tow-truck driver in Pingliang reports a suspicious order; police trace a chain: overseas tasking, crawler scraping of parking-platform data, GPS 'stickers', and resale of vehicle tracks"),
               ("2025-05-13", "Zou arrested while recruiting 'stickers' in Gansu/Ningxia"),
               ("2026-10-12", "Jiangsu Procuratorate Network reports the case: 272 vehicles fitted with GPS, 214 vehicles with 70,214 track records, illegal gains RMB 136,000")],
  "roles": [("Overseas principals (demand)", "Clients posting vehicle-location tasks via overseas chat software under the guise of debt recovery", "unknown"),
            ("Technical staff", "Wan — writes crawler scripts and buys proxy IPs to scrape parking-platform systems", "broker"),
            ("Agents", "Chen, Wang, Zou — take orders, dispatch GPS installation, resell track data", "broker"),
            ("'Stickers' (installers)", "Couriers and delivery riders paid RMB 300 per installation", "broker")],
  "prices": [("RMB 800-900 per order", "GPS installation task"),
             ("RMB 300 per order", "paid to 'stickers' for installing a tracker"),
             ("RMB 136,000", "Zou's illegal gains from 70,214 records (derived ~1.9 RMB per record)"),
             ("5,000,000+ raw records", "before de-duplication; 70,214 valid records for 214 vehicles")],
  "quotes": ["此后，他通过境外聊天软件从陈某、王某等人处接受GPS定位器安装任务、商议交易价格、回传现场资料、结算收益，每单收取800元至900元不等。",
             "为了提高效率，邹某采购了大量GPS定位器，以每单300元的价格，在全国范围招募外卖员、快递员充当线下“贴手”，通过当面交付或邮寄的方式将定位器交给“贴手”，并指使其在目标车辆上秘密安装。",
             "经查，邹某承接王某、陈某等人的业务，指使“贴手”安装GPS定位器272辆车，获取214辆车辆行车轨迹70214条，违法所得13.6万元；"],
  "network": {"nodes": ["Overseas principals (demand)", "Crawler engineer Wan", "Agents Chen/Wang/Zou", "Stickers (couriers)", "Parking platforms"],
              "edges": [["Overseas principals (demand)", "Agents Chen/Wang/Zou"], ["Crawler engineer Wan", "Parking platforms"], ["Crawler engineer Wan", "Agents Chen/Wang/Zou"], ["Agents Chen/Wang/Zou", "Stickers (couriers)"], ["Stickers (couriers)", "Vehicles"]]}},
]

out_index = []
for c in CASES:
    for q in c["quotes"]:
        c.setdefault("quote_sources", []).append(find_quote(q, c["docs"]))
    md = ["# %s — %s" % (c["case_id"], c["title"]), "",
          "- Record: `%s` | asset: `%s` | corpus docs: %s" % (c["record_id"], c["asset"], ", ".join(c["docs"])),
          "- Retrieval date of sources: 2026-12-24", "", "## Timeline", "", "| Date | Event |", "|---|---|"]
    for d, e in c["timeline"]:
        md.append("| %s | %s |" % (d, e))
    md += ["", "## Role network", "", "| Role | Actor | Type |", "|---|---|---|"]
    for r, a, t in c["roles"]:
        md.append("| %s | %s | %s |" % (r, a, t))
    md += ["", "Edges: " + "; ".join("%s -> %s" % (a, b) for a, b in c["network"]["edges"]), "",
           "## Price points", "", "| Amount / quantity | What it is |", "|---|---|"]
    for p, w in c["prices"]:
        md.append("| %s | %s |" % (p, w))
    md += ["", "## Evidence anchors (verbatim)", ""]
    for i, (q, s) in enumerate(zip(c["quotes"], c["quote_sources"]), 1):
        md.append("%d. “%s”  — `%s`" % (i, q, s))
    md += ["", "## Verification", "", "- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).", ""]
    open(os.path.join(OUT, c["case_id"] + ".md"), "w", encoding="utf-8").write("\n".join(md))
    json.dump(c, open(os.path.join(OUT, c["case_id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    out_index.append({"case_id": c["case_id"], "record_id": c["record_id"], "title": c["title"], "asset": c["asset"]})
json.dump(out_index, open(os.path.join(OUT, "_index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cases built:", len(out_index))
