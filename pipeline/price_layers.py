# -*- coding: utf-8 -*-
"""Layered price dataset + sensitivity analysis (Phase 2.3)."""
import os, csv, json, statistics as st
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
src = list(csv.DictReader(open(os.path.join(ROOT, "data", "analysis", "prices.csv"), encoding="utf-8")))
LAYER = {
 "sale_price": "price", "testing_fees": "price", "billing_amount": "price", "service_fee": "price",
 "illegal_gains": "proceeds", "illicit_payment": "proceeds",
 "penalty": "penalty", "damage": "damage", "equipment_price": "equipment", "benchmark_price": "benchmark",
}
rows = []
for r in src:
    layer = LAYER.get(r["category"], "other")
    rows.append(dict(record_id=r["record_id"], asset_type=r["asset_type"], category_original=r["category"], layer=layer,
                     amount_low=r["low_rmb"], amount_high=r["high_rmb"], unit=r["unit"], raw_text=r["raw_text"], note=r["note"]))
with open(os.path.join(ROOT, "data", "price_layers.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# unit-price points by layer (recompute from amounts and documented denominators)
up = [
 # record, asset, layer, unit_price, low, high, denominator, denominator_note
 ("RED-REG-004","environmental_monitoring","price",340000/2000,340000/2100,340000/1900,"~2,000 reports","source: 近两千份; range for 1,900-2,100"),
 ("RED-REG-002","environmental_monitoring","price",530000/205,530000/205,530000/164,"205 false reports","530,000 is bank receipts (a lower bound on fees); if receipts cover 80% of fees, total fees = 530,000/0.8 and unit price = (530,000/0.8)/205"),
 ("RED-CRT-006","environmental_monitoring","proceeds",762000/222,762000/222,762000/222,"222 false reports","illegal gains 76.2万元 (refined from 76万余元 by the MEE article, EXP-R09)"),
 ("RED-CRT-007","environmental_monitoring","price",1579003/85,1579003/85,1579003/85,"85 false reports","fees; court treated full fee as illegal gains"),
 ("RED-REG-005","environmental_monitoring","price",86000,86000,86000,"1 EIA-acceptance package","project fee, not per report"),
 ("RED-CRT-011","location_trace","proceeds",136000/70214,136000/70214,136000/70214,"70,214 track records","illegal gains"),
 ("RED-CRT-012","location_trace","proceeds",2950/320,2950/320,2950/370,"320+ track records","illegal gains"),
 ("RED-CRT-010","location_trace","proceeds",1140000/1000,1140000/1999,1140000/1000,"1,000+ location records","1,000 is a lower bound denominator -> 1,140 is an upper bound"),
 ("RED-SEC-001","gis_layer","proceeds",40000/7,40000/7,40000/7,"7 classified maps","proceeds; single sale, not a market price"),
 ("RED-ECM-001","other","price",300,300,300,"1 report","asking price, press investigation"),
 ("RED-ECM-001","other","price",1000,1000,1000,"1 report","second broker quote"),
 ("RED-ECM-001","other","price",1400,1400,1400,"1 report","claimed agency quote"),
 ("RED-ECM-002","other","price",600,600,600,"1 certificate set","asking price"),
]
with open(os.path.join(ROOT, "data", "price_layers_unit.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["record_id","asset_type","layer","unit_price_base","unit_price_low","unit_price_high","denominator","denominator_note"])
    for r in up: w.writerow([r[0],r[1],r[2],round(r[3],2),round(r[4],2),round(r[5],2),r[6],r[7]])

t1 = [r for r in up if r[1]=="environmental_monitoring" and r[0]!="RED-REG-005"]
base = [r[3] for r in t1]
def loo(xs):
    out = {}
    for i, r in enumerate(t1):
        rest = [x for j, x in enumerate(xs) if j != i]
        out[r[0]] = round(st.median(rest), 1)
    return out
pure = [r[3] for r in t1 if r[2]=="price"]
proceeds = [r[3] for r in t1 if r[2]=="proceeds"]
sens = {
 "mixed_four_base": [round(x,1) for x in base], "mixed_four_median": round(st.median(base),1),
 "mixed_four_leave_one_out_median": loo(base),
 "price_only_three": [round(x,1) for x in pure], "price_only_median": round(st.median(pure),1),
 "proceeds_only": [round(x,1) for x in proceeds],
 "shenzhen_denominator_1900_2000_2100": [round(340000/1900,1), round(340000/2000,1), round(340000/2100,1)],
 "xiamen_fee_per_report_if_receipts_cover_100_80_50pct_of_fees": [round(530000/205,1), round(530000/(205*0.8),1), round(530000/(205*0.5),1)],
 "pudong_denominator_1000_to_1999": [round(1140000/1000,1), round(1140000/1999,1)],
 "ordering_robust": "Shenzhen is the lowest and Nanjing the highest under all variants; whether Xiamen exceeds Xi'an depends on which share of fees the bank receipts cover (at 50% coverage Xiamen 5,171 > Xi'an 3,432).",
}
json.dump(sens, open(os.path.join(ROOT, "analysis", "price_layer_sensitivity.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(sens, ensure_ascii=False, indent=1))
