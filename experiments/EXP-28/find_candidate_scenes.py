# -*- coding: utf-8 -*-
"""Phase 0 (Nature Cities) — candidate new-city sites and Landsat C2 L2 scene search via Planetary Computer STAC.

For each candidate 0.5 x 0.3 degree box (same size as the existing Nanjing/Beijing/Shanghai boxes) this script
queries the public STAC endpoint (no token needed for search) over the same seasonal window as the archived
three-city pipeline (2021-04-01..2021-10-31, and a 2022 window as fallback), ranks scenes exactly as the
archived fetch_inputs.py does (full footprint coverage first, then lowest eo:cloud_cover), and checks that the
GHSL R2023A 30 arc-second tile exists at the JRC portal (HTTP HEAD, no download).
Outputs: experiments/EXP-28/results/site_search.json
"""
import json, math, os, sys, urllib.request, ssl
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)
STAC = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
GHS_BASE = ("https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/"
            "{product}_GLOBE_R2023A/{product}_E2020_GLOBE_R2023A_4326_30ss/V1-0/tiles/{product}_E2020_GLOBE_R2023A_4326_30ss_V1_0_{tile}.zip")
BANDS = {"lwir11": "ST_B10", "red": "SR_B4", "nir08": "SR_B5", "qa_pixel": "QA_PIXEL"}
PROXY = "http://127.0.0.1:7897"

CANDIDATES = {
 "phoenix":   dict(bbox=(-112.25, 33.30, -111.75, 33.60), country="USA",   koppen="BWh", note="hot desert, sprawling low-density, low green supply"),
 "delhi":     dict(bbox=(76.95, 28.52, 77.45, 28.82),   country="India", koppen="BSh", note="semi-arid, very high density, high vulnerability"),
 "singapore": dict(bbox=(103.57, 1.17, 104.07, 1.47),   country="Singapore", koppen="Af", note="tropical rainforest, compact high-density, high green"),
 "athens":    dict(bbox=(23.50, 37.88, 24.00, 38.18),   country="Greece", koppen="Csa", note="hot-summer Mediterranean, mid-density"),
 "seville":   dict(bbox=(-6.10, 37.30, -5.60, 37.60),   country="Spain", koppen="Csa", note="hot-summer Mediterranean, continental heat"),
 "berlin":    dict(bbox=(13.20, 52.40, 13.70, 52.70),   country="Germany", koppen="Cfb", note="temperate oceanic, lower heat, high green"),
 "cairo":     dict(bbox=(31.10, 29.95, 31.60, 30.25),   country="Egypt", koppen="BWh", note="hot desert, dense, Nile floodplain"),
 "mexicocity":dict(bbox=(-99.30, 19.30, -98.80, 19.60), country="Mexico", koppen="Cwb", note="highland subtropical, large megacity"),
}

def opener(proxy=None):
    h = [urllib.request.ProxyHandler({"http": proxy, "https": proxy})] if proxy else []
    return urllib.request.build_opener(*h)

def utm_zone(bbox):
    lon = 0.5 * (bbox[0] + bbox[2]); return int(math.floor((lon + 180.0) / 6.0)) + 1

def ghs_tile(bbox):
    lon = 0.5 * (bbox[0] + bbox[2]); lat = 0.5 * (bbox[1] + bbox[3])
    col = int(math.floor((lon - 109.99) / 10.0)) + 30
    row = int(math.floor((89.0995 - lat) / 10.0)) + 1
    return "R{}_C{}".format(row, col)

def search(bbox, start, end, proxy=None):
    pad = 0.02
    qb = [bbox[0]-pad, bbox[1]-pad, bbox[2]+pad, bbox[3]+pad]
    body = {"collections": ["landsat-c2-l2"], "bbox": qb, "datetime": "{}T00:00:00Z/{}T23:59:59Z".format(start, end), "limit": 200}
    req = urllib.request.Request(STAC, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with opener(proxy).open(req, timeout=120) as r:
        feats = json.load(r).get("features", [])
    feats = [f for f in feats if all(k in f.get("assets", {}) for k in BANDS)]
    from shapely.geometry import box, shape as to_shape
    target = box(*qb); out = []
    for f in feats:
        geom = f.get("geometry"); cov = to_shape(geom).intersection(target).area / target.area if geom else 0.0
        out.append(dict(id=f["id"], platform=f["properties"].get("platform"), date=(f["properties"].get("datetime") or "")[:10],
                        cloud=round(float(f["properties"].get("eo:cloud_cover", 100.0)), 2), coverage=round(cov, 4),
                        collection=f.get("collection"), wrs_path=f["properties"].get("landsat:wrs_path"), wrs_row=f["properties"].get("landsat:wrs_row")))
    return out, qb

def head_ok(url, proxy=None):
    try:
        req = urllib.request.Request(url, method="HEAD")
        with opener(proxy).open(req, timeout=60) as r: return r.status, r.headers.get("Content-Length")
    except Exception as e:
        return "ERR: " + str(e)[:100], None

def main():
    res = {}
    for name, c in CANDIDATES.items():
        bbox = c["bbox"]; tile = ghs_tile(bbox); zone = utm_zone(bbox)
        entry = dict(name=name, bbox=list(bbox), country=c["country"], koppen=c["koppen"], note=c["note"], utm_zone=zone, ghs_tile=tile)
        for tag, (s, e) in {"2021": ("2021-04-01", "2021-10-31"), "2022": ("2022-04-01", "2022-10-31")}.items():
            try:
                feats, qb = search(bbox, s, e)
            except Exception as ex:
                entry["scenes_" + tag] = {"error": str(ex)[:200]}; continue
            full = [f for f in feats if f["coverage"] >= 0.999]
            full.sort(key=lambda f: f["cloud"])
            low = [f for f in feats if f["cloud"] <= 30.0]; low.sort(key=lambda f: f["cloud"])
            entry["scenes_" + tag] = dict(n_total=len(feats), n_full_coverage=len(full), n_cloud_le_30=len(low),
                                          top_full=full[:6], top_low_cloud=low[:4], query_bbox=[round(v, 3) for v in qb])
        ghs_ok = {}
        for prod in ("GHS_POP", "GHS_BUILT_S"):
            st, ln = head_ok(GHS_BASE.format(product=prod, tile=tile), PROXY)
            ghs_ok[prod] = dict(status=st, content_length=ln, url=GHS_BASE.format(product=prod, tile=tile))
        entry["ghs_http"] = ghs_ok
        res[name] = entry
        b = entry["scenes_2021"]
        print(name, "tile", tile, "utm", zone, "| 2021 total", b.get("n_total"), "full", b.get("n_full_coverage"),
              "| best full:", [(f["id"], f["date"], f["cloud"], f["coverage"], f["platform"]) for f in b.get("top_full", [])[:2]],
              "| ghs:", {k: v["status"] for k, v in ghs_ok.items()}, flush=True)
    json.dump(res, open(os.path.join(OUT, "site_search.json"), "w", encoding="utf-8"), indent=1)
    print("wrote", os.path.join(OUT, "site_search.json"))

if __name__ == "__main__":
    main()
