# -*- coding: utf-8 -*-
import os, csv, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
OUT = os.path.join(ROOT, "analysis"); os.makedirs(OUT, exist_ok=True)
FX = 7.1429
up = list(csv.DictReader(open(os.path.join(ROOT, "manuscript_v2", "tables", "price_points_unit.csv"), encoding="utf-8")))
anch = json.load(open(os.path.join(ROOT, "data", "analysis", "price_anchors_legal.json"), encoding="utf-8"))
t1 = list(csv.DictReader(open(os.path.join(ROOT, "manuscript_v2", "tables", "table1_by_asset_type.csv"), encoding="utf-8")))

L = []
L.append("# Pricing analysis — recorded price and value points in the illicit environmental compliance market")
L.append("")
L.append("Source files: `data/records_final.jsonl` (40 coded records), `data/analysis/prices.csv` (28 curated amounts), `data/analysis/price_anchors_legal.json` (legal vendor price list, 迈普思科技, 2026-09-18), `manuscript_v2/tables/price_points_unit.csv` (derived per-unit values).")
L.append("")
L.append("**Exchange rate.** USD conversions use 1 USD = 7.1429 CNY, the 2025 annual average reported in the National Bureau of Statistics 2025 Statistical Communiqué (`01_raw/news/ce_2025_stat_communique.html`).")
L.append("")
L.append("## 1. Unit prices (derived from reported totals; arithmetic is ours, not the sources')")
L.append("")
L.append("| Record | Case | Asset | Unit price (RMB) | Unit price (US$) | Quantity | Quantity unit | Total reported (RMB) | Basis |")
L.append("|---|---|---|---|---|---|---|---|---|")
for r in up:
    L.append("| %s | %s | %s | ¥%s | $%s | %s | %s | ¥%s | %s |" % (r["record_id"], r["label"], r["asset_type"], r["unit_price_rmb"], r["unit_price_usd"], r["quantity"], r["quantity_unit"], r["total_rmb"], r["basis"]))
L.append("")
L.append("Notes: Shenzhen quantity is reported as “近两千份” (nearly 2,000) and total as “34万余元”; we use 2,000 and 340,000 for the derived unit price and label it approximate. Minqing quantity is “320余条”; we use 320. Pudong quantity is “1000余条”; we use 1,000 as a lower-bound denominator, so ¥1,140/record is an upper-bound unit price. Peixian illegal gains cover 70,214 records for 214 vehicles and 272 installations.")
L.append("")
L.append("## 2. Price by asset type (Table 1 of the manuscript)")
L.append("")
L.append("| Asset type | Records | Direct | Multi-source | n unit price points | Median unit price (RMB) | Range (RMB) |")
L.append("|---|---|---|---|---|---|---|")
for r in t1:
    L.append("| %s | %s | %s | %s | %s | %s | %s |" % (r["asset_type"], r["records"], r["direct"], r["multi_source"], r["n_unit_price_points"], r["unit_price_median_rmb"] or "—", r["unit_price_range_rmb"] or "—"))
L.append("")
L.append("The Zhongshan EIA-acceptance package (¥86,000 per project, RED-REG-005) is a project fee, not a per-report price, and is excluded from the environmental_monitoring median.")
L.append("")
L.append("## 3. Compliance-report prices versus legal satellite imagery")
L.append("")
L.append("| Resolution / product | Archive (RMB/km²) | Tasking (RMB/km²) | Archive (US$/km²) | Tasking (US$/km²) |")
L.append("|---|---|---|---|---|")
for a in anch:
    # anchors carry raw_text; parse values manually from known list
    pass
rows = [("0.3 m","1,200–2,500","2,800–5,000",1200,2500,2800,5000),
        ("0.4 m","800–1,800","2,000–3,500",800,1800,2000,3500),
        ("0.5 m","500–1,200","2,000–3,500",500,1200,2000,3500)]
for name, ar, tk, al, ah, tl, th in rows:
    L.append("| %s | %s | %s | $%.0f–%.0f | $%.0f–$%.0f |" % (name, ar, tk, al/FX, ah/FX, tl/FX, th/FX))
L.append("")
L.append("Source: `ecommerce__mapsinfo_price_2026` (北京迈普思科技, “2026年卫星影像价格参考表”, 2026-09-18), `data/analysis/price_anchors_legal.json`. The compliant monitoring reports in our records (¥170–¥18,576) overlap the per-km² price band of 0.3–0.5 m satellite imagery (¥500–¥2,500).")
L.append("")
L.append("## 4. Other recorded amounts (not unit prices)")
L.append("")
p = list(csv.DictReader(open(os.path.join(ROOT, "data", "analysis", "prices.csv"), encoding="utf-8")))
L.append("| Record | Category | Amount (RMB) | Raw text | Note |")
L.append("|---|---|---|---|---|")
for x in p:
    lo = float(x["low_rmb"]); hi = float(x["high_rmb"])
    amt = ("¥{:,.0f}".format(lo)) if lo == hi else ("¥{:,.0f}–{:,.0f}".format(lo, hi))
    L.append("| %s | %s | %s | %s | %s |" % (x["record_id"], x["category"], amt, x["raw_text"], x["note"]))
L.append("")
L.append("## 5. Caveats")
L.append("")
L.append("- Derived per-unit values are arithmetic on reported totals; totals may include legitimate work (the Nanjing court treated the entire fee of a false report as illegal gain; the Xi'an figure is illegal gains).")
L.append("- Reported figures mix fee totals, illegal gains, penalties and damage valuations; penalties and damage valuations are labelled and not treated as prices.")
L.append("- Only four compliance per-report prices exist; the median (¥3,004) is descriptive, not an estimate of a population mean.")
open(os.path.join(OUT, "pricing_analysis.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

# negative result
ah = json.load(open(os.path.join(ROOT, "04_analysis", "ahmia_results.json"), encoding="utf-8"))
N = []
N.append("# Negative result — systematic search for an illicit environmental training-data market")
N.append("")
N.append("**Date:** 2026-12-24 (Asia/Shanghai). **Protocol:** `00_protocol/protocol.md`. **Status:** pre-registered search executed; no illicit market in environmental training data (canopy inventories, population grids, land-surface-temperature layers) was observed.")
N.append("")
N.append("## 1. What was searched")
N.append("")
N.append("### Ahmia public darknet index (index page only; no .onion host visited)")
N.append("")
N.append("15 queries; matches are capped at 100 by the index for broad terms.")
N.append("")
N.append("| Query | Matches | Relevant listings (asset) |")
N.append("|---|---|---|")
rel = {"shapefile": "ANPR camera site map shapefile (gis_layer, not environmental); two unrelated phpMyAdmin pages",
       "GIS data": "Parcel GIS map pull (gis_layer); otherwise unrelated",
       "satellite imagery": "“SATELLITE HACKER” service ads (not data); unrelated",
       "remote sensing": "none relevant",
       "location data": "30-day device location histories (location_trace, not environmental)",
       "phone location": "phone-location tracking service ads (location_trace)",
       "geolocation data": "IP/camera geolocation listings (location_trace)",
       "NDVI": "none relevant",
       "land cover": "none relevant",
       "population data": "none relevant (only generic card-data directories)",
       "mobility data": "none relevant",
       "drone imagery": "counter-drone hardware ads (not data)",
       "LiDAR": "none relevant",
       "environmental data": "none relevant",
       "maps": "vehicle emissions-defeat map files (other); no environmental datasets"}
for k, v in ah.items():
    N.append("| `%s` | %s | %s |" % (k, v.get("n", "err"), rel.get(k, "")))
N.append("")
N.append("Relevant Ahmia listings coded as records: RED-DRK-001 (ANPR camera site map), RED-DRK-002 (parcel GIS), RED-DRK-003/RED-DRK-004 (device location histories), RED-DRK-005 (DPF/EGR delete maps). None is an environmental-purpose dataset sale.")
N.append("")
N.append("### Telegram public previews (t.me/s/*, read-only, no account)")
N.append("")
N.append("- @iran_shapefile — 3.47K subscribers; offers Iranian provincial shapefiles/DEM via admin @GeoLand1 and lists open data portals (single source; price not stated).")
N.append("- @gishusam — 2.85K subscribers; sells GIS/remote-sensing analysis and mapping services (NDVI, LULC, LST), quoting on request.")
N.append("- Two channels only (planned 50+ not reached in-session); both are distribution/service channels, not an open marketplace for environmental training data.")
N.append("")
N.append("### Darknet-intelligence reports (secondary)")
N.append("")
N.append("- 0.zone daily intelligence (2025-12-18): seller “Frenshyny” claims a “Chinese satellite database” for sale, price unknown, contact via Telegram; 0.zone states it does not verify listings (coded RED-DRK-007, unverified).")
N.append("- 数世咨询/0.zone monthly report (2026-07): “K-Defense” Korean national geospatial building data (SHP+CSV) offered by “mosad”, price unknown (coded RED-DRK-008, unverified).")
N.append("")
N.append("### Chinese e-commerce public search pages")
N.append("")
N.append("- Taobao public search (4 queries: 卫星影像 定制 / 高分辨率影像 / 环境检测报告 / 手机信令数据) returned a JavaScript/login shell with no listings.")
N.append("- Xianyu (www.xianyu.com) unreachable from the host.")
N.append("- Substitute evidence: a two-outlet press investigation of “direct-output” furniture test reports (¥300–¥1,400 per report; RED-ECM-001) and a regulator/press case on formaldehyde-testing qualification certificates (¥600 per set; RED-ECM-002) — adjacent certification products, not environmental monitoring or training data.")
N.append("")
N.append("## 2. What was not observed")
N.append("")
N.append("- `canopy_tree`: 0 records. `population_grid`: 0 records.")
N.append("- `remote_sensing`: 1 record, an unverified darknet claim (RED-DRK-007), no price, no sample, no independent confirmation.")
N.append("- `gis_layer`: 8 records; 5 unverified darknet/Telegram listings, 1 classified-map sale to an overseas institution (RED-SEC-001), 2 illegal surveying/weather-station cases — none an environmental training-data market.")
N.append("- No record anywhere in the 40 coded records shows environmental training data sold to a planning agency or an environmental model.")
N.append("")
N.append("## 3. Interpretation")
N.append("")
N.append("The negative result is informative: the observed illicit activity concentrates at the compliance-record layer (falsified monitoring, carbon and emission-test reports), not at the environmental training-data layer. This is a scope condition of the claim: the threat documented here is to the integrity of compliance measurement, and the link to AI-assisted adaptation allocation remains a risk chain, not an observed market.")
open(os.path.join(OUT, "negative_result.md"), "w", encoding="utf-8").write("\n".join(N) + "\n")
print("written analysis notes")
