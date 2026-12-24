# -*- coding: utf-8 -*-
"""EXP-24: Landsat 9 same-path, same-season LST cross-validation for Nanjing (1-km cells).

Cross-checks the Landsat 8 L2 LST, NDVI and cloud fraction of the 727 Nanjing cells (science archive
`experiments/_archive_sciencedb/nanjing/results/cities/nanjing/cells.csv`, scene LC08_L2SP_120038_20210801_02_T1)
against Landsat 9 Collection 2 Level-2 scenes from the same WRS-2 path/row (120/038) and season, read from the
Microsoft Planetary Computer STAC API and reprojected to the same 1-km UTM 50N grid with the archive's rules
(average resampling; ST_B10 scale 0.00341802, offset 149.0; SR scale 2.75e-5, offset -0.2; QA_PIXEL bits 0-4).

This is a data-source cross-validation (sensor + one-year date shift), not a re-run of the poisoning experiments.
Outputs: experiments/EXP-24/results/{l9_cells_<scene>.csv, cross_validation.csv, summary.json, run_metadata.json}
"""
import os, sys, json, time, datetime as dt
import numpy as np, pandas as pd
import planetary_computer, pystac_client, rasterio
from rasterio.warp import reproject, transform_bounds, Resampling
from rasterio.transform import from_origin
from scipy.stats import pearsonr, spearmanr

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
STAC = "https://planetarycomputer.microsoft.com/api/stac/v1"
BBOX = [118.70, 31.92, 119.20, 32.22]; CRS = "EPSG:32650"; RES_M = 1000.0
L8_SCENE = "LC08_L2SP_120038_20210801_02_T1"
CELLS = os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "cities", "nanjing", "cells.csv")

def target_grid(bbox, res, crs):
    w, s, e, n = bbox
    xmin, ymin, xmax, ymax = transform_bounds("EPSG:4326", crs, w, s, e, n)
    width = int(np.ceil((xmax - xmin) / res)); height = int(np.ceil((ymax - ymin) / res))
    return from_origin(xmin, ymax, res, res), height, width

def warp(arr, src_t, src_crs, dst_t, dst_crs, shape, resampling):
    dst = np.full(shape, np.nan, dtype="float64")
    reproject(source=arr, destination=dst, src_transform=src_t, src_crs=src_crs, dst_transform=dst_t, dst_crs=dst_crs,
              resampling=resampling, src_nodata=np.nan, dst_nodata=np.nan)
    return dst

def read_asset(href, bbox):
    """Read the window covering bbox (lon/lat) from a COG asset and return (array, transform, crs)."""
    with rasterio.open(href) as ds:
        wb = transform_bounds("EPSG:4326", ds.crs, *bbox)
        win = ds.window(*wb)
        win = win.round_offsets().round_lengths()
        arr = ds.read(1, window=win).astype("float64")
        nod = ds.nodata
        if nod is not None: arr[arr == nod] = np.nan
        return arr, ds.window_transform(win), ds.crs

def run_scene(item, cells, dst_t, shape, tag):
    s = planetary_computer.sign(item)
    lst_dn, t1, c1 = read_asset(s.assets["lwir11"].href, BBOX)
    red_dn, t2, c2 = read_asset(s.assets["red"].href, BBOX)
    nir_dn, t3, c3 = read_asset(s.assets["nir08"].href, BBOX)
    qa, t4, c4 = read_asset(s.assets["qa_pixel"].href, BBOX)
    lst_i = lst_dn.copy(); lst_i[~np.isfinite(lst_i)] = np.nan
    lst = warp(lst_i, t1, c1, dst_t, CRS, shape, Resampling.average)
    red = warp(red_dn * 2.75e-5 - 0.2, t2, c2, dst_t, CRS, shape, Resampling.average)
    nir = warp(nir_dn * 2.75e-5 - 0.2, t3, c3, dst_t, CRS, shape, Resampling.average)
    with np.errstate(invalid="ignore", divide="ignore"):
        ndvi = (nir - red) / (nir + red)
    q = np.nan_to_num(qa, nan=0.0).astype("int64")
    flagged = np.zeros(q.shape, dtype="float64")
    for bit in (0, 1, 2, 3, 4): flagged += ((q >> bit) & 1)
    flagged = (flagged > 0).astype("float64"); flagged[~np.isfinite(qa)] = np.nan
    cloud = warp(flagged, t4, c4, dst_t, CRS, shape, Resampling.average)
    height, width = shape
    rows, cols = np.mgrid[0:height, 0:width]
    xs, ys = rasterio.transform.xy(dst_t, rows, cols, offset="center")
    g = pd.DataFrame({"cell_id": np.arange(height * width), "x_utm": np.asarray(xs).ravel(), "y_utm": np.asarray(ys).ravel(),
                      "l9_lst_c": (lst * 0.00341802 + 149.0 - 273.15).ravel(), "l9_ndvi": ndvi.ravel(), "l9_cloud_frac": cloud.ravel()})
    m = cells.merge(g, on="cell_id", how="left", suffixes=("", "_g"))
    # alignment check on cell centres
    dx = np.abs(m["x_utm"] - m["x_utm_g"]).max(); dy = np.abs(m["y_utm"] - m["y_utm_g"]).max()
    m = m.rename(columns={"x_utm_g": "l9_x_utm", "y_utm_g": "l9_y_utm"})
    keep = m["l9_cloud_frac"] <= 0.10
    v = m[keep & m["l9_lst_c"].notna() & m["lst_c"].notna()].copy()
    r = pearsonr(v["lst_c"], v["l9_lst_c"])[0]; rho = spearmanr(v["lst_c"], v["l9_lst_c"])[0]
    d = v["l9_lst_c"] - v["lst_c"]
    # NDVI agreement
    vn = m[keep & m["l9_ndvi"].notna() & m["ndvi"].notna()]
    rn = pearsonr(vn["ndvi"], vn["l9_ndvi"])[0] if len(vn) > 3 else np.nan
    out_csv = os.path.join(RES, "l9_cells_%s.csv" % tag)
    m.to_csv(out_csv, index=False)
    return dict(scene=item.id, scene_datetime=str(item.datetime)[:10], cloud_cover_pct=float(item.properties.get("eo:cloud_cover", np.nan)),
                n_cells=int(len(m)), n_cells_cloud_le_010=int(keep.sum()), n_valid=int(len(v)),
                alignment_max_dx_m=float(dx), alignment_max_dy_m=float(dy),
                lst_pearson_r=float(r), lst_spearman_rho=float(rho), lst_mean_diff_l9_minus_l8_c=float(d.mean()),
                lst_sd_diff_c=float(d.std(ddof=1)), lst_mae_c=float(np.abs(d).mean()),
                ndvi_pearson_r=float(rn) if np.isfinite(rn) else None,
                l8_mean_lst_c=float(v["lst_c"].mean()), l9_mean_lst_c=float(v["l9_lst_c"].mean())), out_csv

def main():
    t0 = time.time()
    cells = pd.read_csv(CELLS)
    dst_t, height, width = target_grid(BBOX, RES_M, CRS)
    print("target grid:", height, "x", width)
    cat = pystac_client.Client.open(STAC, modifier=planetary_computer.sign_inplace)
    # candidate Landsat 9 scenes: same WRS path/row as the Nanjing Landsat 8 scene, within +/- 60 days of 1 Aug, cloud < 25%
    items = list(cat.search(collections=["landsat-c2-l2"], bbox=BBOX, datetime="2021-10-01T00:00:00Z/2024-10-01T00:00:00Z",
                            query={"platform": {"eq": "landsat-9"}, "eo:cloud_cover": {"lt": 25}, "landsat:wrs_path": {"eq": "120"}, "landsat:wrs_row": {"eq": "038"}}).items())
    print("candidate items:", len(items))
    chosen = []
    for it in items:
        dd = (dt.datetime.fromisoformat(str(it.datetime).replace("Z", "+00:00")) - dt.datetime(2021, 8, 1, tzinfo=dt.timezone.utc)).days
        if abs(dd) <= 400 and it.id.endswith("_02_T1") and all(k in it.assets for k in ("lwir11", "red", "nir08", "qa_pixel")):
            chosen.append((abs(dd - 365) if dd > 0 else abs(dd), dd, it))
    chosen.sort(key=lambda x: x[0])
    picked = chosen[:2]  # closest to the Landau 8 date by calendar offset (one year later) and the next-nearest season match
    picked.sort(key=lambda x: abs(x[1] % 365 - 0) if False else x[0])
    # ensure season match: choose by |doy - 213| (day of year of 1 Aug)
    def doy(it):
        return dt.datetime.fromisoformat(str(it.datetime).replace("Z", "+00:00")).timetuple().tm_yday
    items_sorted = sorted([it for _, _, it in chosen], key=lambda it: abs(doy(it) - 213))[:2]
    rows = []; meta = dict(l8_scene=L8_SCENE, l8_date="2021-08-01", bbox=BBOX, crs=CRS, res_m=RES_M, grid_height=height, grid_width=width,
                          n_cells=int(len(cells)), candidates=int(len(items)), queried_at=dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                          source="Microsoft Planetary Computer STAC landsat-c2-l2; signed asset URLs; Collection 2 Level-2", scenes=[])
    for it in items_sorted:
        tag = it.id.split("_")[3]
        print("reading", it.id, str(it.datetime)[:10], "cloud", it.properties.get("eo:cloud_cover"))
        r, out_csv = run_scene(it, cells, dst_t, (height, width), tag)
        r["cells_csv"] = os.path.relpath(out_csv, ROOT).replace("\\", "/")
        rows.append(r); meta["scenes"].append({k: r[k] for k in ("scene", "scene_datetime", "cloud_cover_pct", "n_valid")})
    cv = pd.DataFrame(rows); cv.to_csv(os.path.join(RES, "cross_validation.csv"), index=False)
    meta["elapsed_s"] = round(time.time() - t0, 1); meta["decoding"] = "ST_B10 DN*0.00341802+149.0-273.15 (C); SR DN*2.75e-5-0.2; QA_PIXEL bits 0-4 flagged; average resampling to 1-km UTM 50N; cells with cloud_frac<=0.10 kept"
    json.dump(meta, open(os.path.join(RES, "run_metadata.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(cv.round(3).to_string(index=False)); print("elapsed", meta["elapsed_s"])

if __name__ == "__main__":
    main()
