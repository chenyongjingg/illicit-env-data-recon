# -*- coding: utf-8 -*-
"""EXP-4: expansion of the compliance-record corpus (MEE batches 13 & 20, Fangchuang/Kena article, 12309 typical case)
and re-estimation of the per-unit price distribution + descriptive repeat-offence profile."""
import os, json, csv, statistics as st
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"); os.makedirs(OUT, exist_ok=True)
# unit points: (label, layer, unit_price, quantity, source)
BASE = [
 ("Shenzhen (RED-REG-004)", "price", 340000/2000, 2000, "main"),
 ("Xiamen (RED-REG-002)", "price", 530000/205, 205, "main"),
 ("Xi'an (RED-CRT-006)", "proceeds", 762000/222, 222, "main"),
 ("Nanjing (RED-CRT-007)", "price", 1579003/85, 85, "main"),
]
NEW = [
 ("Guangdong Guohuan (EXP-R01)", "price", 664900/80, 80, "expansion"),
 ("Bengbu Zeyu (EXP-R05)", "proceeds", 7700/71, 71, "expansion"),
 ("Kaifeng Guangyu (EXP-R06)", "proceeds", 221460/7382, 7382, "expansion"),
 ("Deyang Hengda (EXP-R07)", "proceeds", 1960/43, 43, "expansion"),
 ("Shanxi Fangchuang (EXP-R08)", "proceeds", 1106000/172, 172, "expansion"),
 ("Zhangzhou Mingjin (EXP-R04)", "price", 3000, 8, "expansion"),
]
rows = []
for lab, layer, up, q, src in BASE + NEW:
    rows.append(dict(label=lab, layer=layer, unit_price_rmb=round(up, 2), quantity=q, source=src))
with open(os.path.join(OUT, "unit_price_points_expanded.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
vals_all = [r["unit_price_rmb"] for r in rows]
vals_price = [r["unit_price_rmb"] for r in rows if r["layer"] == "price"]
vals_proc = [r["unit_price_rmb"] for r in rows if r["layer"] == "proceeds"]
vals_base = [r["unit_price_rmb"] for r in rows if r["source"] == "main"]
summary = {
 "n_unit_points_base4": len(vals_base), "median_base4": round(st.median(vals_base), 1), "range_base4": [min(vals_base), max(vals_base)],
 "n_unit_points_expanded10": len(vals_all), "median_expanded10": round(st.median(vals_all), 1), "range_expanded10": [min(vals_all), max(vals_all)],
 "price_layer_expanded5": sorted(round(v,1) for v in vals_price), "median_price_layer": round(st.median(vals_price), 1),
 "proceeds_layer_expanded5": sorted(round(v,1) for v in vals_proc), "median_proceeds_layer": round(st.median(vals_proc), 1),
 "log10_spread_expanded": round(max(vals_all)/min(vals_all), 1),
 "note": "Unit prices are amount / quantity reported in the source; layers: price = fees/receipts/contract price; proceeds = illegal gains confiscated or reported. Zhangzhou unit is per vehicle (3,000+ RMB) with 8 vehicles used; its quantity is vehicles, not reports.",
}
# repeat offence / case-level descriptive (main 40 records)
R = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]
from collections import Counter
rep = Counter(r.get("repeat_offense", "unknown") for r in R)
mon = [r for r in R if r["asset_type"] == "environmental_monitoring"]
import csv as _csv
_exp = list(_csv.DictReader(open(os.path.join(ROOT, "data", "expansion_records.csv"), encoding="utf-8")))
_new = [e for e in _exp if e["exp_id"] != "EXP-R09"]
summary["expansion_entries"] = len(_exp); summary["expansion_new_cases"] = len(_new); summary["total_records_base_plus_expansion"] = len(R) + len(_new)
summary["main_records"] = len(R); summary["main_monitoring_records"] = len(mon)
summary["repeat_offense_counts_main"] = dict(rep)
summary["prosecution_year_counts_monitoring"] = dict(Counter(r["prosecution_year"] for r in mon))
summary["enforcement_trigger_counts_monitoring"] = dict(Counter(r["enforcement_trigger"] for r in mon))
json.dump(summary, open(os.path.join(OUT, "exp4_summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1))
