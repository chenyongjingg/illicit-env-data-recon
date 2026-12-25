# -*- coding: utf-8 -*-
"""EXP-29 MAUP: rebuild the five new cities at 500 m with the archived build_grid.py and the same inclusion rules
(min_built 0.05, per-cell cloud fraction <= 0.10, same LST/SR scaling, same Landsat C2 L2 bands and GHSL rasters).
Only the grid resolution changes (--res 500). Outputs: experiments/EXP-29/cities500/<city>/{cells.csv, grid_metadata.json}
"""
import json, os, subprocess, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
ARCH = os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing"); RAW = os.path.join(ROOT, "experiments", "EXP-28", "raw"); PROV = os.path.join(ROOT, "experiments", "EXP-28", "results", "cities")
OUT = os.path.join(HERE, "cities500"); NEW = ["phoenix", "delhi", "singapore", "athens", "berlin"]
for city in NEW:
    p = json.load(open(os.path.join(PROV, city, "provenance.json"), encoding="utf-8")); c = json.load(open(os.path.join(PROV, city, "city.json"), encoding="utf-8"))
    od = os.path.join(OUT, city); os.makedirs(od, exist_ok=True)
    ghs_pop = os.path.join(RAW, "ghsl", "%s__GHS_POP.tif" % city); ghs_built = os.path.join(RAW, "ghsl", "%s__GHS_BUILT_S.tif" % city)
    cmd = [sys.executable, os.path.join(ARCH, "build_grid.py"), "--lst", os.path.join(RAW, city + "__ST_B10.tif"), "--red", os.path.join(RAW, city + "__SR_B4.tif"),
           "--nir", os.path.join(RAW, city + "__SR_B5.tif"), "--qa", os.path.join(RAW, city + "__QA_PIXEL.tif"), "--max-cloud-frac", "0.10",
           "--pop", ghs_pop, "--built", ghs_built, "--min-built", "0.05", "--sr-scale", "2.75e-05", "--sr-offset", "-0.2", "--utm-zone", str(c["utm_zone"]),
           "--bbox", *[str(v) for v in c["bbox"]], "--res", "500", "--out", os.path.join(od, "cells.csv"), "--meta", os.path.join(od, "grid_metadata.json")]
    r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout.strip().splitlines()[-1] if r.returncode == 0 else r.stderr[-500:], flush=True)
    json.dump(dict(city=city, scene=p["scene_id"], scene_date=p["used_date"], bbox=c["bbox"], utm_zone=c["utm_zone"], res_m=500,
                   source_1km_cells=os.path.join("experiments/EXP-28/results/cities", city, "cells.csv")), open(os.path.join(od, "city.json"), "w"), indent=1)
