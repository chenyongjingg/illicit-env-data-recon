# -*- coding: utf-8 -*-
"""EXP-28 (Nature Cities): fetch and build cell tables for the five NEW cities outside Nanjing/Beijing/Shanghai.

Pipeline is the archived three-city pipeline, unchanged: Planetary Computer STAC -> windowed Landsat C2 L2 bands
(ST_B10, SR_B4, SR_B5, QA_PIXEL) -> GHSL R2023A epoch-2020 GHS-POP / GHS-BUILT-S (30 arc-seconds) -> build_grid.py
(UTM, 1 km, min_built 0.05, per-cell cloud fraction <= 0.10, SR scale 2.75e-05 / offset -0.2, LST scale 0.00341802
/ offset 149.0).  The scene is fixed explicitly (date from the Phase-0 STAC search) so the run is deterministic;
if the fetch or the build fails for that scene, the script stops (no interpolation, no substitution).

Outputs: raw/<city>__<BAND>.tif, raw/scene_<city>.json, raw/GHS_*.tif (git-ignored),
         results/cities/<city>/{cells.csv, city.json, grid_metadata.json, provenance.json}
"""
import hashlib, json, os, subprocess, sys, time, urllib.request, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw"); OUT = os.path.join(HERE, "results", "cities")
ARCH = os.path.join(os.path.dirname(os.path.dirname(HERE)), "experiments", "_archive_sciencedb", "nanjing")
PROXY = "http://127.0.0.1:7897"
GHS_BASE = ("https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/"
            "{product}_GLOBE_R2023A/{product}_E2020_GLOBE_R2023A_4326_30ss/V1-0/tiles/{product}_E2020_GLOBE_R2023A_4326_30ss_V1_0_{tile}.zip")

# bbox W,S,E,N; scene date = the least cloudy full-coverage scene of the 2021-04-01..2021-10-31 window (STAC search,
# results/site_search.json), except berlin whose best 2021 full-coverage scene is 33.2% cloud -> first try 2021-07-15
# and record the retained-cell count; fallback date is the 2022-06-24 Landsat 9 scene (same C2 L2 product/bands).
NEW = {
 "phoenix":   dict(bbox=(-112.25, 33.30, -111.75, 33.60), utm=12, tile="R6_C7",  date="2021-08-27", koppen="BWh", country="USA",       name="Phoenix, Arizona"),
 "delhi":     dict(bbox=(76.95, 28.52, 77.45, 28.82),   utm=43, tile="R7_C26", date="2021-04-01", koppen="BSh", country="India",     name="Delhi"),
 "singapore": dict(bbox=(103.57, 1.17, 104.07, 1.47),   utm=48, tile="R9_C29", date="2021-06-17", koppen="Af",  country="Singapore", name="Singapore"),
 "athens":    dict(bbox=(23.50, 37.88, 24.00, 38.18),   utm=34, tile="R6_C21", date="2021-08-10", koppen="Csa", country="Greece",    name="Athens"),
 "berlin":    dict(bbox=(13.20, 52.40, 13.70, 52.70),   utm=33, tile="R4_C20", date="2021-07-15", koppen="Cfb", country="Germany",   name="Berlin"),
}
FALLBACK = {"berlin": [("2022-06-24", "LC09_L2SP_193023_20220624_02_T1")]}
# Singapore: six same-city scenes were evaluated (2021-06-17: 400 cells; 2021-09-05: 361; 2021-07-03: 228; 2022-04-01: 197
# (LC08); 2022-06-28: 194 (LC09); 2021-05-16: 35); the least cloudy 2021 scene (2021-06-17, 400 cells) is retained.

def sha256(path, buf=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            b = fh.read(buf)
            if not b: break
            h.update(b)
    return h.hexdigest()

def opener(proxy=None):
    h = [urllib.request.ProxyHandler({"http": proxy, "https": proxy})] if proxy else []
    o = urllib.request.build_opener(*h); o.addheaders = [("User-Agent", "thermal-equity-data-integrity/0.4")]
    return o

GHSL_GLOBAL = {
 "GHS_POP":     ("GHS_POP_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif",     "https://jrc-ghsl.s3.eu-central-1.amazonaws.com/ghs-pop/r2023a/4326/30asec/2020/GHS_POP_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif"),
 "GHS_BUILT_S": ("GHS_BUILT_S_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif", "https://jrc-ghsl.s3.eu-central-1.amazonaws.com/ghs-built-s/r2023a/4326/30asec/2020/GHS_BUILT_S_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif"),
}

def ensure_ghs(tile, proxy, city=None, bbox=None, pad=0.08):
    """GHSL R2023A epoch-2020 30 arc-second rasters from the official JRC mirror on AWS Open Data (s3://jrc-ghsl).
    The JRC JEODPP tile portal redirected to a 'service temporarily unavailable until 4 January' page on 2026-12-25;
    the AWS registry mirror serves the same product (R2023A, E2020, 30ss, EPSG:4326, V1_0) as one global file
    (too large to read whole in memory), so a padded window around the city box is cropped to a small GeoTIFF with
    the identical CRS and transform and passed to build_grid.py unchanged."""
    import rasterio
    from rasterio.windows import from_bounds
    out = {}
    for product, (name, url) in GHSL_GLOBAL.items():
        tif = os.path.join(RAW, "ghsl", name)
        if not os.path.exists(tif): raise SystemExit("missing GHSL global file %s (download from %s)" % (tif, url))
        info = dict(url=url, mirror="AWS Open Data registry s3://jrc-ghsl (eu-central-1), anonymous HTTPS",
                    sha256=sha256(tif), bytes=os.path.getsize(tif))
        if city is not None and bbox is not None:
            crop = os.path.join(RAW, "ghsl", "%s__%s.tif" % (city, product))
            w, s_, e, n = bbox
            with rasterio.open(tif) as ds:
                win = from_bounds(w - pad, s_ - pad, e + pad, n + pad, transform=ds.transform)
                win = win.round_offsets().round_lengths()
                arr = ds.read(1, window=win)
                tr = ds.window_transform(win)
                prof = ds.profile.copy(); prof.update(driver="GTiff", height=arr.shape[0], width=arr.shape[1], count=1,
                                                      transform=tr, compress="deflate")
                with rasterio.open(crop, "w", **prof) as o: o.write(arr, 1)
            info["crop"] = dict(path=crop, window=[int(win.row_off), int(win.col_off), int(win.height), int(win.width)],
                                pad_deg=pad, sha256=sha256(crop), bytes=os.path.getsize(crop))
            info["path"] = crop
        else:
            info["path"] = tif
        out[product] = info
    return out

def fetch_city(city, date, proxy):
    c = NEW[city]; bbox = c["bbox"]
    sj = os.path.join(RAW, "scene_%s.json" % city)
    bands_ok = all(os.path.exists(os.path.join(RAW, "%s__%s.tif" % (city, b))) for b in ("ST_B10", "SR_B4", "SR_B5", "QA_PIXEL"))
    if os.path.exists(sj) and bands_ok:
        m = json.load(open(sj, encoding="utf-8"))
        if (m.get("search") or [None])[0] == date: print("reuse fetched bands for", city, date, m.get("id")); return m
    cmd = [sys.executable, os.path.join(ARCH, "fetch_inputs.py"), "--outdir", RAW, "--bbox", *[str(v) for v in bbox],
           "--date", date, "--max-cloud", "100", "--tag", city, "--proxy", proxy]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip()[-400:]); 
    if r.returncode != 0:
        print(r.stderr[-800:]); raise SystemExit("fetch failed for " + city + " on " + date)
    return json.load(open(os.path.join(RAW, "scene_%s.json" % city), encoding="utf-8"))

def build(city, res=1000):
    c = NEW[city]; bbox = c["bbox"]; cdir = os.path.join(OUT, city); os.makedirs(cdir, exist_ok=True)
    ghs = ensure_ghs(c["tile"], PROXY, city=city, bbox=bbox)
    cmd = [sys.executable, os.path.join(ARCH, "build_grid.py"),
           "--lst", os.path.join(RAW, city + "__ST_B10.tif"), "--red", os.path.join(RAW, city + "__SR_B4.tif"),
           "--nir", os.path.join(RAW, city + "__SR_B5.tif"), "--qa", os.path.join(RAW, city + "__QA_PIXEL.tif"),
           "--max-cloud-frac", "0.10", "--pop", ghs["GHS_POP"]["path"], "--built", ghs["GHS_BUILT_S"]["path"],
           "--min-built", "0.05", "--sr-scale", "2.75e-05", "--sr-offset", "-0.2", "--utm-zone", str(c["utm"]),
           "--bbox", *[str(v) for v in bbox], "--res", str(res),
           "--out", os.path.join(cdir, "cells.csv"), "--meta", os.path.join(cdir, "grid_metadata.json")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip()[-500:])
    if r.returncode != 0:
        print(r.stderr[-1200:]); raise SystemExit("build failed for " + city)
    return ghs

def main():
    os.makedirs(RAW, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    for city in [k for k in NEW if (not only or k in only)]:
        c = NEW[city]; cdir = os.path.join(OUT, city); os.makedirs(cdir, exist_ok=True)
        t0 = time.time()
        meta = fetch_city(city, c["date"], PROXY)
        ghs = build(city)
        n = sum(1 for _ in open(os.path.join(cdir, "cells.csv"))) - 1
        used_date = c["date"]; fb = False
        alts = list(FALLBACK.get(city, []))
        while n < 500 and alts:
            fdate, fid = alts.pop(0)
            print("  %s retained only %d cells on %s -> fallback %s (%s)" % (city, n, used_date, fdate, fid), flush=True)
            meta = fetch_city(city, fdate, PROXY); ghs = build(city); n = sum(1 for _ in open(os.path.join(cdir, "cells.csv"))) - 1
            used_date = fdate; fb = True
        print("  %s: %d cells (scene %s, %.2f%% cloud, date %s) in %.0fs" % (city, n, meta["id"], meta["cloud_cover_pct"], used_date, time.time() - t0), flush=True)
        bands = {b: dict(file=os.path.basename(os.path.join(RAW, city + "__" + b + ".tif")),
                         sha256=sha256(os.path.join(RAW, city + "__" + b + ".tif")),
                         bytes=os.path.getsize(os.path.join(RAW, city + "__" + b + ".tif"))) for b in ("ST_B10", "SR_B4", "SR_B5", "QA_PIXEL")}
        prov = dict(city=city, name=c["name"], country=c["country"], koppen=c["koppen"], bbox=list(c["bbox"]), utm_zone=c["utm"],
                    ghs_tile=c["tile"], ghs_global_rasters="GHS_POP + GHS_BUILT_S E2020 GLOBE R2023A 4326 30ss V1_0 (global)", scene_id=meta["id"], scene_datetime=meta["datetime"], scene_cloud_pct=meta["cloud_cover_pct"],
                    scene_search=meta.get("search"), footprint_coverage=meta.get("footprint_coverage"), requested_date=c["date"],
                    used_date=used_date, fallback_used=fb, bands=bands, ghs=ghs,
                    grid=json.load(open(os.path.join(cdir, "grid_metadata.json"), encoding="utf-8")),
                    cells=n, fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    pipeline="archived nanjing/fetch_inputs.py + build_grid.py (1 km, min_built 0.05, max_cloud_frac 0.10, Landsat C2 L2 ST_B10/SR_B4/SR_B5/QA_PIXEL, GHSL R2023A E2020 30 arc-sec)")
        json.dump(prov, open(os.path.join(cdir, "provenance.json"), "w", encoding="utf-8"), indent=1)
        json.dump(dict(city=city, name=c["name"], bbox=list(c["bbox"]), utm_zone=c["utm"], ghs_tile=c["tile"], scene=meta["id"],
                       scene_cloud_pct=meta["cloud_cover_pct"], scene_datetime=meta["datetime"], min_built=0.05, priority="heat",
                       model="rf", repeats=30, new=True, koppen=c["koppen"], country=c["country"]),
                  open(os.path.join(cdir, "city.json"), "w", encoding="utf-8"), indent=2)
    print("done")

if __name__ == "__main__":
    main()
