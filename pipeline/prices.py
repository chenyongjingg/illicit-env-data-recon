# -*- coding: utf-8 -*-
"""Curated price/quantity extraction from coded records (amounts are verbatim from records; derived per-unit values labelled)."""
import csv, os, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
rows = [
 # record_id, asset_type, category, low_rmb, high_rmb, unit, raw_text, note
 ("RED-CRT-001","environmental_monitoring","illicit_payment",1000,2000,"per person (hush money)","好处费1000元、2000元","two third-party O&M staff"),
 ("RED-CRT-001","environmental_monitoring","illicit_payment",3000,3000,"per person per month","每人每月3000元","11 recruited field operators"),
 ("RED-CRT-001","environmental_monitoring","illicit_payment",16000,16000,"lump sum","16000元指使屏蔽监控","video blocking attempt (failed)"),
 ("RED-CRT-006","environmental_monitoring","illegal_gains",760000,760000,"total","获利76万余元","222 false reports; derived ~3,423 RMB/report"),
 ("RED-CRT-007","environmental_monitoring","testing_fees",1579003,1579003,"total","检测总费用合计1579003元","85 false reports; derived ~18,576 RMB/report"),
 ("RED-CRT-010","location_trace","illegal_gains",1140000,1140000,"total (3 persons)","共同获利114万余元","1000+ location records"),
 ("RED-CRT-010","location_trace","illegal_gains",30000,30000,"total (relay)","杨某获利3万余元","relay"),
 ("RED-CRT-011","location_trace","service_fee",800,900,"per order","每单收取800元至900元不等","GPS installation order"),
 ("RED-CRT-011","location_trace","service_fee",300,300,"per order (sticker)","每单300元的价格","recruiting 'sticker' personnel"),
 ("RED-CRT-011","location_trace","illegal_gains",136000,136000,"total","违法所得13.6万元","70,214 vehicle track records"),
 ("RED-CRT-012","location_trace","sale_price",450,500,"per package","以450元、500元的价格，打包售卖","two WeChat buyers"),
 ("RED-CRT-012","location_trace","illegal_gains",2950,2950,"total","非法获利人民币2950元","320+ records"),
 ("RED-REG-002","environmental_monitoring","billing_amount",530000,530000,"total (bank receipts)","银行回执金额53万余元","205 false reports; derived ~2,585 RMB/report"),
 ("RED-REG-004","environmental_monitoring","testing_fees",340000,340000,"total","近两千份检验（测）报告收费金额为34万余元","motor vehicle emission tests"),
 ("RED-REG-005","environmental_monitoring","service_fee",86000,86000,"per project","以人民币86000元的价格委托中介","EIA acceptance falsification package"),
 ("RED-SEC-001","gis_layer","sale_price",40000,40000,"total (7 maps)","获利4万元","7 classified terrain maps; derived ~5,714 RMB/map"),
 ("RED-SEC-004","environmental_monitoring","equipment_price",300,900,"device","售价仅几百元的家用气象站","equipment, not data"),
 ("RED-ECM-001","other","sale_price",300,300,"per report","“直出”报告300元一份","fake furniture test report"),
 ("RED-ECM-001","other","sale_price",1000,1000,"per report","1000元一份","second broker quote"),
 ("RED-ECM-001","other","sale_price",1400,1400,"per report","“必维”直出报告1400元一份","claimed agency quote"),
 ("RED-ECM-001","other","benchmark_price",5000,5000,"per report","真实气候箱法送样实测约5000元","legitimate test benchmark"),
 ("RED-ECM-002","other","sale_price",600,600,"per set (3-yr review)","一套费用600元，包含三年年审","qualification certificate"),
 # penalties / damages kept as separate category (not transaction prices)
 ("RED-CRT-004","environmental_monitoring","damage",2918718.6,2918718.6,"total","大气环境损害价值为291.87186万元","damage valuation, not price"),
 ("RED-CRT-005","environmental_monitoring","damage",63664.92,63664.92,"total","生态环境损害赔偿人民币63664.92元","damage"),
 ("RED-CRT-008","environmental_monitoring","damage",160000,160000,"total","生态环境损害赔偿金16万余元","damage"),
 ("RED-CRT-006","environmental_monitoring","penalty",200000,200000,"company fine","罚金人民币二十万元","penalty"),
 ("RED-CRT-007","environmental_monitoring","penalty",1000000,1000000,"company fine","罚金100万元","penalty"),
 ("RED-REG-006","environmental_monitoring","penalty",146000,146000,"personal fine","罚款壹拾肆万陆千元整","penalty on manager: RMB 146,000 (14.6万元)"),
]
with open(os.path.join(ROOT, "data", "analysis", "prices.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["record_id","asset_type","category","low_rmb","high_rmb","unit","raw_text","note"]); w.writerows(rows)
# legitimate price anchors from vendor page (not a covert record)
anchors = [
 ("remote_sensing","0.3 m archive","1200-2500 RMB/km2","存量数据 1,200-2,500元/平方公里","ecommerce__mapsinfo_price_2026"),
 ("remote_sensing","0.3 m tasking","2800-5000 RMB/km2","编程拍摄 2,800-5,000元/平方公里","ecommerce__mapsinfo_price_2026"),
 ("remote_sensing","0.4 m archive","800-1800 RMB/km2","存档数据 800-1,800元/平方公里","ecommerce__mapsinfo_price_2026"),
 ("remote_sensing","0.5 m archive","500-1200 RMB/km2","存档数据 500-1,200元/平方公里","ecommerce__mapsinfo_price_2026"),
 ("remote_sensing","0.5 m tasking","2000-3500 RMB/km2","编程拍摄 2,000-3,500元/平方公里","ecommerce__mapsinfo_price_2026"),
]
json.dump([dict(zip(["asset_type","product","price","raw_text","source_doc"], a)) for a in anchors],
          open(os.path.join(ROOT, "data", "analysis", "price_anchors_legal.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("prices:", len(rows), "| legal anchors:", len(anchors))
