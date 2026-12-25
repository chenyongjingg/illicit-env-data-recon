# -*- coding: utf-8 -*-
"""Provenance check: the GHSL R2023A epoch-2020 rasters used for the five new cities came from the AWS Open Data
mirror (s3://jrc-ghsl) as one global 30 arc-second file because the JRC JEODPP tile portal was down on 2026-12-25.
This script compares the AWS global file, windowed to the bounds of each JRC tile cached earlier under
D:/thermal-equity-data-integrity/data/raw (the tiles used for the archived Chinese cities), with the JRC tile itself,
pixel by pixel.  Output: results/ghsl_mirror_check.json
"""
import os, json, glob
import numpy as np, rasterio
from rasterio.windows import from_bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
TILES = r"D:/thermal-equity-data-integrity/data/raw"; GLOB = os.path.join(HERE, "raw", "ghsl")
out = []; allok = True
for prod in ("GHS_BUILT_S", "GHS_POP"):
    gf = os.path.join(GLOB, "%s_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif" % prod)
    for tile in sorted(glob.glob(os.path.join(TILES, "%s_E2020_GLOBE_R2023A_4326_30ss_V1_0_R*_C*.tif" % prod))):
        with rasterio.open(tile) as t: b = t.bounds; arr = t.read(1)
        with rasterio.open(gf) as g:
            win = from_bounds(b.left, b.bottom, b.right, b.top, transform=g.transform).round_offsets().round_lengths()
            ga = g.read(1, window=win)
        same = bool(ga.shape == arr.shape and (ga == arr).all())
        out.append(dict(product=prod, tile=os.path.basename(tile), shape=list(arr.shape), identical=same)); allok = allok and same
json.dump({"date": "2026-12-25", "tiles_dir": TILES, "global_dir": GLOB, "checks": out, "all_identical": allok}, open(os.path.join(HERE, "results", "ghsl_mirror_check.json"), "w"), indent=1)
print("tiles compared:", len(out), "| all pixel-identical:", allok)
