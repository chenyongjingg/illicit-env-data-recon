# -*- coding: utf-8 -*-
"""EXP-34: fetch public OSM industrial / facility sites for the 13 cities via the Overpass API (no login).
Elements: landuse=industrial, man_made=works, man_made=wastewater_plant, amenity=wastewater_plant, power=plant.
Ways/relations are reduced to their 'center' (out center). Raw response saved with query and timestamp.
Output: experiments/EXP-34/results/osm_facilities.json
"""
import json, os, time, urllib.request, urllib.parse, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "results"); os.makedirs(OUT, exist_ok=True)
BOX = {
 "nanjing": (118.70, 31.92, 119.20, 32.22), "beijing": (116.20, 39.75, 116.70, 40.05), "shanghai": (121.25, 31.05, 121.75, 31.35),
 "hangzhou": (120.00, 30.15, 120.50, 30.45), "hefei": (117.10, 31.65, 117.60, 31.95), "wuhan": (114.10, 30.40, 114.60, 30.70),
 "xian": (108.75, 34.15, 109.25, 34.45), "zhengzhou": (113.45, 34.55, 113.95, 34.85),
 "phoenix": (-112.25, 33.30, -111.75, 33.60), "delhi": (76.95, 28.52, 77.45, 28.82), "singapore": (103.57, 1.17, 104.07, 1.47),
 "athens": (23.50, 37.88, 24.00, 38.18), "berlin": (13.20, 52.40, 13.70, 52.70)}
def q_for(b):
    w, s, e, n = b; bb = "%f,%f,%f,%f" % (s, w, n, e)
    return ("[out:json][timeout:60];("
            f'way["landuse"="industrial"]({bb});relation["landuse"="industrial"]({bb});'
            f'node["man_made"="works"]({bb});way["man_made"="works"]({bb});'
            f'node["man_made"="wastewater_plant"]({bb});way["man_made"="wastewater_plant"]({bb});'
            f'node["amenity"="wastewater_plant"]({bb});way["amenity"="wastewater_plant"]({bb});'
            f'node["power"="plant"]({bb});way["power"="plant"]({bb});'
            ");out center;")
def main():
    ep = "https://overpass-api.de/api/interpreter"
    res = {}
    for city, b in BOX.items():
        q = q_for(b); t0 = time.time()
        for attempt in range(3):
            try:
                req = urllib.request.Request(ep, data=urllib.parse.urlencode({"data": q}).encode(),
                                             headers={"User-Agent": "thermal-equity-data-integrity/0.4 (research; 20196846@ppsuc.edu.cn)", "Accept": "application/json"})
                with urllib.request.urlopen(req, timeout=120) as r: j = json.load(r)
                break
            except Exception as e:
                print(city, "retry", attempt + 1, str(e)[:100], flush=True); time.sleep(10); j = None
        if j is None: res[city] = {"error": "overpass failed", "query": q}; continue
        els = j.get("elements", []); pts = []
        for el in els:
            lat = el.get("lat", (el.get("center") or {}).get("lat")); lon = el.get("lon", (el.get("center") or {}).get("lon"))
            if lat is None or lon is None: continue
            if not (b[0] <= lon <= b[2] and b[1] <= lat <= b[3]): continue
            tags = el.get("tags", {}); kind = ("landuse=industrial" if tags.get("landuse") == "industrial" else tags.get("man_made") or tags.get("amenity") or tags.get("power") or "other")
            pts.append(dict(lon=float(lon), lat=float(lat), kind=kind, osm=el.get("type", "") + "/" + str(el.get("id", "")), name=tags.get("name", "")))
        res[city] = {"n": len(pts), "osm_base": j.get("osm3s", {}).get("timestamp_osm_base"), "query": q, "n_elements_raw": len(els),
                     "kinds": {k: sum(1 for p in pts if p["kind"] == k) for k in sorted(set(p["kind"] for p in pts))}, "pts": pts,
                     "retrieved_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "elapsed_s": round(time.time() - t0, 1)}
        print(city, len(pts), res[city]["kinds"], res[city]["osm_base"], "%.0fs" % (time.time() - t0), flush=True)
    json.dump({"source": "OpenStreetMap via Overpass API (overpass-api.de)", "endpoint": ep, "retrieved_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cities": res},
              open(os.path.join(OUT, "osm_facilities.json"), "w", encoding="utf-8"), indent=1)
    print("wrote")
if __name__ == "__main__": main()
