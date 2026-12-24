# -*- coding: utf-8 -*-
import os, json, csv
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
ED = os.path.join(ROOT, "manuscript_v2", "extended_data"); os.makedirs(ED, exist_ok=True)
# ED Table 1: prices
up = list(csv.DictReader(open(os.path.join(ROOT, "manuscript_v2", "tables", "price_points_unit.csv"), encoding="utf-8")))
L = ["# Extended Data Table 1 | Unit price points and other recorded amounts", "",
     "## A. Derived unit prices (amount ÷ quantity; derived by the authors)", "",
     "| Record | Case | Asset | Unit price (¥) | Unit price (US$) | Quantity | Quantity unit | Total (¥) | Basis |", "|---|---|---|---|---|---|---|---|---|"]
for r in up:
    L.append("| {record_id} | {label} | {asset_type} | {unit_price_rmb} | {unit_price_usd} | {quantity} | {quantity_unit} | {total_rmb} | {basis} |".format(**r))
L += ["", "## B. All curated amounts (including penalties, damage valuations and non-unit values)", "",
      "| Record | Category | Low (¥) | High (¥) | Unit | Raw text | Note |", "|---|---|---|---|---|---|---|"]
for x in csv.DictReader(open(os.path.join(ROOT, "data", "analysis", "prices.csv"), encoding="utf-8")):
    L.append("| {record_id} | {category} | {low_rmb} | {high_rmb} | {unit} | {raw_text} | {note} |".format(**x))
open(os.path.join(ED, "ED_Table1_prices.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
import shutil
shutil.copy(os.path.join(ROOT, "manuscript_v2", "tables", "price_points_unit.csv"), os.path.join(ED, "ED_Table1_unit_prices.csv"))
shutil.copy(os.path.join(ROOT, "data", "analysis", "prices.csv"), os.path.join(ED, "ED_Table1_all_amounts.csv"))

# ED Table 2: search queries
qs = [json.loads(l) for l in open(os.path.join(ROOT, "03_screening", "queries.jsonl"), encoding="utf-8") if l.strip()]
L = ["# Extended Data Table 2 | Search queries executed (retrieval date 2026-12-24)", "",
     "Engine log (`03_screening/queries.jsonl`); web-search-tool queries are listed in the protocol. Ahmia queries: shapefile; GIS data; satellite imagery; remote sensing; location data; phone location; geolocation data; NDVI; land cover; population data; mobility data; drone imagery; LiDAR; environmental data; maps.", "",
     "| Engine | Source channel | Query | Hits | Time |", "|---|---|---|---|---|"]
for q in qs:
    if q.get("engine") == "ahmia":
        continue
    L.append("| %s | %s | `%s` | %s | %s |" % (q["engine"], q["source"], q["query"].replace("|", "/"), q["n_hits"], q["ts"]))
open(os.path.join(ED, "ED_Table2_search_queries.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

# ED Table 3: negative-result channels
L = ["# Extended Data Table 3 | Channels searched for an environmental training-data market and outcomes", "",
     "| Channel | Query / item | Outcome | Records coded |", "|---|---|---|---|",
     "| Ahmia public index | `shapefile` | 3 matches: ANPR camera site map shapefile; 2 unrelated database pages | RED-DRK-001 (indirect) |",
     "| Ahmia public index | `GIS data`, `maps` | 100-match cap; parcel GIS map pull, DPF/EGR delete maps; no environmental dataset | RED-DRK-002, RED-DRK-005 |",
     "| Ahmia public index | `satellite imagery` | 100-match cap; satellite-hacking service ads; no imagery sale | none |",
     "| Ahmia public index | `location data`, `phone location`, `geolocation data` | 100-match cap; 30-day device location histories, tracking service ads | RED-DRK-003, RED-DRK-004 |",
     "| Ahmia public index | `NDVI`, `LiDAR`, `remote sensing`, `land cover`, `population data`, `mobility data`, `drone imagery`, `environmental data` | no environmental-purpose dataset listing | none |",
     "| Telegram public preview | @iran_shapefile (3.47K subscribers) | shapefile/DEM distribution via admin; open-data links | RED-TLG-001 |",
     "| Telegram public preview | @gishusam (2.85K subscribers) | GIS/RS analysis services (NDVI, LULC, LST), quote on request | RED-TLG-002 |",
     "| Darknet intelligence report (0.zone, 2025-12-18) | claimed “Chinese satellite database” | unverified; price and proof via Telegram | RED-DRK-007 |",
     "| Darknet intelligence report (2026-07) | Korean K-Defense geospatial building data (SHP+CSV) | unverified; price unknown | RED-DRK-008 |",
     "| Taobao public search | 4 queries (卫星影像 定制; 高分辨率影像; 环境检测报告; 手机信令数据) | JavaScript/login shell; no listings retrievable | 0 |",
     "| Xianyu public site | homepage | unreachable from host | 0 |",
     "| Press investigation (substitute) | “direct-output” furniture test reports | ¥300–¥1,400 per report | RED-ECM-001 (adjacent, not environmental) |",
     "| Press/regulator (substitute) | formaldehyde-testing qualification certificates | ¥600 per set | RED-ECM-002 (adjacent, not environmental) |",
     "", "Coded corpus result: `canopy_tree` 0 records; `population_grid` 0 records; `remote_sensing` 1 unverified record. No record shows environmental training data sold to a planning agency or environmental model."]
open(os.path.join(ED, "ED_Table3_negative_channels.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

# ED Table 4: full record list
R = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]
L = ["# Extended Data Table 4 | Full coded record list (40 records, de-identified)", "",
     "| ID | Source | Asset | Role | Tier | Environmental link | Cross-validation | Price / quantity (verbatim) | Mech. (S/L/D/I) | Outcome | Year |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in R:
    m = r["framework_mechanism_evidence"]
    L.append("| {rid} | {st} | {a} | {ro} | {ti} | {el} | {cv} | {p} | {s}/{l}/{d}/{i} | {o} | {y} |".format(
        rid=r["record_id"], st=r["source_type"], a=r["asset_type"], ro=r["transaction_role"], ti=r["chain_tier"],
        el=r["evidence_of_environmental_link"], cv=r["cross_validation_status"], p=r["price_or_quantity"].replace("|", "/"),
        s=m["structural"], l=m["learning"], d=m["demand"], i=m["institutional"],
        o=r["sentence_outcome"].replace("|", "/"), y=r["prosecution_year"]))
open(os.path.join(ED, "ED_Table4_records.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
with open(os.path.join(ED, "ED_Table4_records.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["record_id","source_type","asset_type","transaction_role","chain_tier","evidence_of_environmental_link","cross_validation_status","price_or_quantity","structural","learning","demand","institutional","sentence_outcome","data_volume","repeat_offense","supply_chain_position","victim_domain","prosecution_year","enforcement_trigger"])
    for r in R:
        m = r["framework_mechanism_evidence"]
        w.writerow([r["record_id"],r["source_type"],r["asset_type"],r["transaction_role"],r["chain_tier"],r["evidence_of_environmental_link"],r["cross_validation_status"],r["price_or_quantity"],m["structural"],m["learning"],m["demand"],m["institutional"],r["sentence_outcome"],r["data_volume"],r["repeat_offense"],r["supply_chain_position"],r["victim_domain"],r["prosecution_year"],r["enforcement_trigger"]])
print("ED written:", sorted(os.listdir(ED)))
