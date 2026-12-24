# -*- coding: utf-8 -*-
"""Derive manuscript v2 tables/figures data from records_final.jsonl + prices.csv + anchors. No invented numbers."""
import os, json, csv, statistics as st
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
OUT = os.path.join(ROOT, "manuscript_v2", "tables"); os.makedirs(OUT, exist_ok=True)
FX = 7.1429  # 1 USD = 7.1429 CNY, 2025 annual average, NBS 2025 Statistical Communiqué (verified)
R = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]

# unit price points (RMB), derived from reported totals; explicit per-record mapping with formula
UNIT = [
 # record_id, city/label, asset_type, unit_price_rmb, quantity, quantity_unit, total_rmb, basis
 ("RED-REG-002", "Xiamen", "environmental_monitoring", 530000/205, 205, "false reports", 530000, "RMB 530,000 bank receipts / 205 false reports"),
 ("RED-REG-004", "Shenzhen", "environmental_monitoring", 340000/2000, 2000, "inspection reports (nearly 2,000)", 340000, "RMB 340,000 fees / ~2,000 reports"),
 ("RED-CRT-006", "Xi'an", "environmental_monitoring", 760000/222, 222, "false reports", 760000, "RMB 760,000+ illegal gains / 222 false reports"),
 ("RED-CRT-007", "Nanjing", "environmental_monitoring", 1579003/85, 85, "false reports", 1579003, "RMB 1,579,003 fees / 85 reports"),
 ("RED-REG-005", "Zhongshan", "environmental_monitoring", 86000, 1, "EIA-acceptance package", 86000, "RMB 86,000 contract price per package"),
 ("RED-CRT-011", "Peixian", "location_trace", 136000/70214, 70214, "vehicle track records", 136000, "RMB 136,000 illegal gains / 70,214 records"),
 ("RED-CRT-012", "Minqing", "location_trace", 2950/320, 320, "vehicle track records", 2950, "RMB 2,950 / 320+ records"),
 ("RED-CRT-010", "Shanghai Pudong", "location_trace", 1140000/1000, 1000, "base-station location records", 1140000, "RMB 1.14 million gains / 1,000+ records"),
 ("RED-SEC-001", "Classified maps (overseas buyer)", "gis_layer", 40000/7, 7, "classified terrain maps", 40000, "RMB 40,000 / 7 maps"),
 ("RED-ECM-001", "Furniture test report (press)", "other", 300, 1, "report", 300, "asking price RMB 300 per 'direct-output' report"),
 ("RED-ECM-001", "Furniture test report (press)", "other", 1000, 1, "report", 1000, "second broker quote RMB 1,000"),
 ("RED-ECM-001", "Furniture test report (press)", "other", 1400, 1, "report", 1400, "claimed agency quote RMB 1,400"),
 ("RED-ECM-002", "Formaldehyde qualification certificate", "other", 600, 1, "certificate set (3-year review)", 600, "RMB 600 per set incl. 3-year review"),
]
with open(os.path.join(OUT, "price_points_unit.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["record_id","label","asset_type","unit_price_rmb","unit_price_usd","quantity","quantity_unit","total_rmb","total_usd","basis"])
    for rid, lab, a, up, q, qu, tot, basis in UNIT:
        w.writerow([rid, lab, a, round(up, 2), round(up/FX, 2), q, qu, tot, round(tot/FX, 2), basis])

# Table 1: by asset type
rows = []
for a in ["environmental_monitoring", "location_trace", "gis_layer", "remote_sensing", "other"]:
    sub = [r for r in R if r["asset_type"] == a]
    ups = [u[3] for u in UNIT if u[2] == a and u[0] != "RED-REG-005"]
    srcs = sorted(set(r["source_type"] for r in sub))
    rows.append({
        "asset_type": a, "records": len(sub), "source_types": ";".join(srcs),
        "direct": sum(1 for r in sub if r["evidence_of_environmental_link"] == "direct"),
        "indirect_or_none": sum(1 for r in sub if r["evidence_of_environmental_link"] != "direct"),
        "multi_source": sum(1 for r in sub if r["cross_validation_status"] == "multi_source"),
        "single_source": sum(1 for r in sub if r["cross_validation_status"] == "single_source"),
        "unverified": sum(1 for r in sub if r["cross_validation_status"] == "unverified"),
        "n_unit_price_points": len(ups),
        "unit_price_median_rmb": round(st.median(ups), 1) if ups else "",
        "unit_price_range_rmb": ("%.1f-%.1f" % (min(ups), max(ups))) if ups else "",
        "example_records": ", ".join([r["record_id"] for r in sub][:4]),
    })
with open(os.path.join(OUT, "table1_by_asset_type.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps(rows, ensure_ascii=False, indent=1))

# legal satellite anchors
anch = json.load(open(os.path.join(ROOT, "data", "analysis", "price_anchors_legal.json"), encoding="utf-8"))
json.dump({"fx_usd_cny": FX, "fx_source": "NBS 2025 Statistical Communiqué: 1 USD = 7.1429 CNY (annual average)",
           "unit_points": [dict(zip(["record_id","label","asset_type","unit_price_rmb","quantity","quantity_unit","total_rmb","basis"], u)) for u in UNIT],
           "legal_satellite": anch}, open(os.path.join(OUT, "figure_data.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("legal anchors:", len(anch))
