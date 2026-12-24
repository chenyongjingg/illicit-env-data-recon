# -*- coding: utf-8 -*-
import os, re, json
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
s = json.load(open(os.path.join(HERE, "results", "snapshot2.json"), encoding="utf-8"))
b = json.load(open(os.path.join(ROOT, "04_analysis", "ahmia_results.json"), encoding="utf-8"))
Q15 = ["shapefile", "GIS data", "satellite imagery", "remote sensing", "location data", "phone location", "geolocation data",
       "NDVI", "land cover", "population data", "mobility data", "drone imagery", "LiDAR", "environmental data", "maps"]
def t10(items): return [re.sub(r"\s+", " ", i["title"])[:180] for i in items[:10]]
rows = []
for q in Q15:
    a = t10(b[q]["items"]); c = t10(s["ahmia"][q]["items"])
    rows.append(dict(query=q, n_baseline=b[q]["n"], n_second=s["ahmia"][q]["n"], top10_overlap=len(set(a) & set(c)), top10_n=min(len(a), len(c))))
df = pd.DataFrame(rows); df.to_csv(os.path.join(HERE, "results", "second_snapshot_comparison.csv"), index=False)
extra = ["China satellite data", "China GIS shapefile", "huanjing jiance", "weijian shuju", "位置 数据", "遥感 影像", "地图 数据", "环境监测数据"]
er = []
for q in extra:
    items = s["ahmia"][q]["items"]
    titles = " || ".join(t10(items))
    rel = [t for t in t10(items) if any(k in t.lower() for k in ["satellite", "shapefile", "gis", "remote sensing", "geospatial", "lidar", "ndvi", "map data"])]
    er.append(dict(query=q, n=s["ahmia"][q]["n"], n_relevant_in_top10=len(rel), sample_relevant=(" | ".join(rel))[:300], top1=t10(items)[0][:160] if items else ""))
ed = pd.DataFrame(er); ed.to_csv(os.path.join(HERE, "results", "extra_queries.csv"), index=False)
tg = {k: {"status": v.get("status"), "n_msgs": v.get("n_msgs")} for k, v in s["telegram"].items()}
out = {"n_queries_baseline": 15, "n_queries_second": 23, "n_match_counts_identical": int((df.n_baseline == df.n_second).sum()),
       "mean_top10_overlap": round(float(df.top10_overlap.mean()), 2), "n_queries_full_top10_overlap": int((df.top10_overlap == df.top10_n).sum()),
       "extra_queries_total_matches": {q: s["ahmia"][q]["n"] for q in extra}, "extra_relevant_in_top10": ed.set_index("query")["n_relevant_in_top10"].to_dict(),
       "telegram": tg, "second_fetched_at": s.get("fetched_at")}
json.dump(out, open(os.path.join(HERE, "results", "headline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1)); print(df.to_string(index=False))
