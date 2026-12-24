# -*- coding: utf-8 -*-
"""Assemble per-record coding source packets from stored snapshots (verbatim excerpts only)."""
import os, re, json, glob
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
CORP = os.path.join(ROOT, "data", "corpus")
OUT = os.path.join(ROOT, "data", "records_src"); os.makedirs(OUT, exist_ok=True)
IDX = {r["doc_id"]: r for r in json.load(open(os.path.join(ROOT, "data", "corpus_index.json"), encoding="utf-8"))}

SPECS = [
 ("RED-CRT-001","court",["court__mee_linfen_2018_tongbao","court__people_linfen_2018","court__xinhua_linfen_2018"],["3000","好处费","53次","先河","判处","16人"],"山西临汾国控空气自动监测数据造假案（2017–2018）"),
 ("RED-CRT-002","procuratorate",["court__spp_jiading_202610","court__jcrb_meiyan_202610"],["夜间停采","外包","30万元","运维"],"上海嘉定：第三方运维机构伪造监测数据帮助偷排案"),
 ("RED-CRT-003","court",["court__yueyang_xie_2025"],["谢某","合同","参数","有期徒刑"],"岳阳楼区：运维专员篡改环境监测设备参数案"),
 ("RED-CRT-004","court",["court__wugang_henan_2023"],["弓某林","291","篡改","有期徒刑","温压流"],"舞钢：运维公司篡改自动监测数据案"),
 ("RED-CRT-005","court",["court__hebei_dacheng_2025"],["CEMS","37天","63664","八个月","行政处罚"],"大城：干扰CEMS 37天上传虚假数据案"),
 ("RED-CRT-006","court",["court__shaanxi_railway_case","court__spc_2024_env_cases"],["包合格","222","76万","3076","从业","六被告"],"西安某检测校准公司提供虚假证明文件案（222份假报告）"),
 ("RED-CRT-007","court",["court__jschina_nanjing_case","court__xdkb_nanjing_case"],["85份","157.9","1579003","100万","2年3个月","空抽"],"南京白某环境科技公司85份虚假检测报告案"),
 ("RED-CRT-008","court",["court__gmw_hunan_vehicle_2025"],["400余辆","OBD","三十万元","16万余元","作弊软件"],"湖南新化机动车检测公司出具虚假排放检验报告案"),
 ("RED-CRT-009","court",["court__sh_first_case_acef"],["沈某某","自来水管路","二年","缓刑","运维"],"上海首例：第三方运维负责人在进样管道加装自来水管路案"),
 ("RED-CRT-010","court",["court__gmw_pudong_114","court__shfzb_pudong_114"],["114万","1000余条","运维工程师","三年六个月","虚拟货币"],"上海浦东：通信公司运维工程师出售基站定位信息案"),
 ("RED-CRT-011","procuratorate",["court__jsjc_cheliang_202610"],["70214","500余万","800元","300元","13.6万","贴手"],"江苏沛县：行车轨迹黑色产业链案"),
 ("RED-CRT-012","court",["court__xinzhou_cheliang_2025","court__gmw_zhang_mq_2025"],["450元","2950","320余条"],"闽清：倒卖车辆行踪轨迹信息案"),
 ("RED-REG-001","regulator",["regulator__mee_2022_carbon_4inst","news__people_carbon_20220316"],["中碳能投","扭亏为盈","篡改","中创碳投","检测报告"],"生态环境部通报中碳能投等4机构碳排放报告数据弄虚作假（2022）"),
 ("RED-REG-002","regulator",["regulator__mee_2024_batch18"],["凯力信","205份","53万","75家","虚假谱图"],"厦门凯力信检测公司205份虚假监测报告案"),
 ("RED-REG-003","regulator",["regulator__mee_2024_batch18"],["从瑞","二年内","刑事","行政处罚"],"河北从瑞环保科技公司出具虚假环境监测报告案"),
 ("RED-REG-004","regulator",["regulator__gd_2026_batch3"],["龙岗","两千份","34万","CALID","机动车"],"深圳龙岗机动车检验机构虚假排放检验报告案"),
 ("RED-REG-005","regulator",["regulator__gd_2026_batch3"],["中山","86000","黄某","蒋某","验收"],"中山某五金加工厂环评验收全链条造假案"),
 ("RED-REG-006","regulator",["regulator__pds_carbon_penalty"],["德平","煤样","146","伪造","排放报告"],"平顶山德平热电厂碳排放报告伪造数据案"),
 ("RED-REG-007","regulator",["regulator__lvliang_carbon_penalty"],["中阳","焦粉","燕振荣","篡改","计量"],"吕梁中阳钢铁碳排放计量数据篡改案"),
 ("RED-REG-008","regulator",["regulator__huangshi_2026_batch7"],["武汉","16个样品","吸光度","推算"],"湖北2026第七批：武汉某检测公司监测数据推算造假案"),
 ("RED-REG-009","regulator",["regulator__huangshi_2026_batch7"],["襄阳","12份","CEMS","选择性"],"湖北2026第七批：襄阳某检测公司CEMS比对检测造假案"),
 ("RED-SEC-001","news",["security__gmw_shaxx_map_15yr","security__thepaper_shaxx_map"],["7幅","4万元","15年","涉密地形图"],"博士生沙某某向境外提供7幅涉密地形图案"),
 ("RED-SEC-002","news",["security__gdzf_202410_cehui","security__163_cehui_2024"],["智能驾驶","B公司","国家秘密","外包"],"境外A公司以汽车智能驾驶研究为掩护非法测绘案（2024）"),
 ("RED-SEC-003","news",["security__xinhua_20260113_cehui"],["学术交流","外包","无人机","商业研究","测绘"],"国家安全机关2026年1月：以学术交流为掩护非法测绘提示"),
 ("RED-SEC-004","news",["security__cpd_weather_202605","security__ifeng_weather_202605"],["王某","几百元","境外网站","军事敏感"],"王某私设气象站向境外上传军事敏感区气象数据案"),
 ("RED-SEC-005","news",["security__cpd_weather_202605"],["刘某","自动同步","境外气象组织"],"刘某使用境外气象App致采集数据自动外传案"),
 ("RED-SEC-006","news",["security__cnr_weather_20260129"],["A公司","农田","境外","中外合资","气象探测"],"A公司农田非法涉外气象探测站案（2026-01）"),
 ("RED-ECM-001","news",["ecommerce__xinkb_furniture_20260825","ecommerce__bjnews_epaper_20260826","news__sohu_furniture"],["300元","直出","1400","二手","改数据"],"新京报调查：二手/电商平台300元定制“直出”检测报告"),
 ("RED-ECM-002","news",["ecommerce__china_formaldehyde_cert_600"],["600元","资质证书","年审"],"网店600元售卖甲醛检测资质证书"),
 ("RED-DRK-007","darknet_index",["intl__zerozone_daily"],["中国卫星数据泄露","Frenshyny","Telegram"],"0.zone每日暗网情报：自称出售“中国卫星数据库”数据"),
 ("RED-DRK-008","darknet_index",["intl__dwcon_202607_report"],["K-Defense","SHP","mosad","地理空间"],"数世咨询2026-07月报：韩国K-Defense国家地理空间数据暗网挂售"),
 ("RED-TLG-001","telegram",["intl__telegram_iran_shapefile"],["GIS","شیپ","GeoLand","داده"],"Telegram公开频道@iran_shapefile（GIS/遥感/Shapefile数据）"),
 ("RED-TLG-002","telegram",["intl__telegram_gishusam"],["NDVI","LULC","LST","Remote Sensing","GIS"],"Telegram公开频道@gishusam（GIS/遥感制图服务）"),
 ("RED-INT-001","news",["intl__proskauer_kochava_2026"],["Kochava","sensitive location","hundreds of millions","10-year","prohibit"],"FTC v. Kochava 位置数据出售和解（2026-05）"),
 ("RED-INT-002","academic",["intl__arxiv_abs_2609"],["Cubiq","SafeGraph","broker","location","privacy"],"arXiv 2609.16232：商业位置数据经纪与空间隐私"),
]

def excerpt(doc_id, kws, budget=2600):
    p = os.path.join(CORP, doc_id + ".txt")
    if not os.path.exists(p):
        return "[MISSING DOC %s]\n" % doc_id
    t = re.sub(r"\s+", " ", open(p, encoding="utf-8").read()).strip()
    sents = re.split(r"(?<=[。！？；.!?;])", t)
    picked, seen = [], set()
    for i, s in enumerate(sents):
        if any(k in s for k in kws) and 6 < len(s) < 420 and s not in seen:
            seen.add(s); picked.append(s.strip())
    txt = " ".join(picked)
    if len(txt) < 500:
        txt = t[:budget]
    return txt[:budget]

meta = []
for rid, st, docs, kws, title in SPECS:
    parts = []
    urls = []
    for d in docs:
        info = IDX.get(d, {})
        urls.append(info.get("url", ""))
        parts.append("### DOC: %s\nURL: %s\n%s" % (d, info.get("url", ""), excerpt(d, kws)))
    # ahmia/darknet snippets handled separately
    body = "\n\n".join(parts)
    txt = ("RECORD_ID: %s\nSOURCE_TYPE: %s\nTITLE: %s\nRETRIEVAL_DATE: 2026-12-24\nDOCS: %s\nSOURCE_URLS: %s\n\n--- EVIDENCE EXCERPTS (verbatim) ---\n%s\n" %
           (rid, st, title, ", ".join(docs), " | ".join(urls), body))
    open(os.path.join(OUT, rid + ".txt"), "w", encoding="utf-8").write(txt)
    meta.append({"record_id": rid, "source_type": st, "title": title, "docs": docs, "urls": urls})

# Ahmia-derived records: evidence text is the Ahmia result line itself
AHM = {
 "RED-DRK-001": ("ANPR Camera Site Map Export | REGVault Intelligence", "Camera site granularity in shapefile.", "https://ahmia.fi/search/?q=shapefile"),
 "RED-DRK-002": ("Parcel GIS Map Pull | TraceLayer", "Acreage, boundary and structure footprints from GIS.", "https://ahmia.fi/search/?q=GIS+data"),
 "RED-DRK-003": ("Location history 30 days · Location · Leaked Halo", "Location history 30 days: Thirty days of saved location points with timestamps and place names. Sample day sent as proof. Location...", "https://ahmia.fi/search/?q=location+data"),
 "RED-DRK-004": ("Location history · Location · Cipher Trace", "Location history: Thirty day position log from the device, mapped points with times. Sample day before final payment, replacements inside...", "https://ahmia.fi/search/?q=location+data"),
 "RED-DRK-005": ("DPF and EGR Delete Maps | PlateVault", "VIN-specific remap files for emissions compliance workarounds.", "https://ahmia.fi/search/?q=maps"),
}
for rid, (title, desc, url) in AHM.items():
    txt = ("RECORD_ID: %s\nSOURCE_TYPE: darknet_index\nTITLE: %s\nRETRIEVAL_DATE: 2026-12-24\nDOCS: ahmia.fi search index\nSOURCE_URLS: %s\n\n--- EVIDENCE EXCERPTS (verbatim listing text returned by Ahmia index) ---\n%s — %s\n" %
           (rid, title, url, title, desc))
    open(os.path.join(OUT, rid + ".txt"), "w", encoding="utf-8").write(txt)
    meta.append({"record_id": rid, "source_type": "darknet_index", "title": title, "docs": ["ahmia"], "urls": [url]})

json.dump(meta, open(os.path.join(ROOT, "data", "records_meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("records:", len(meta))
for m in meta:
    n = len(open(os.path.join(OUT, m["record_id"] + ".txt"), encoding="utf-8").read())
    print("  %-13s %-14s %5d chars" % (m["record_id"], m["source_type"], n))
