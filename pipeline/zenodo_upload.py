# -*- coding: utf-8 -*-
"""Zenodo-ready deposit via REST API. Reads ZENODO_TOKEN from the environment; never publishes unless --publish.

Usage:  ZENODO_TOKEN=... python pipeline/zenodo_upload.py [--sandbox] [--publish]
Default: creates a draft deposition, uploads submission_package_nc/data_repository.zip, prints deposition id/DOI,
and stops BEFORE publishing so a human can review and click Publish.
"""
import os, sys, json, requests
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
ZIP = os.path.join(ROOT, "submission_package_nc", "illicit-env-data-recon_v1.0_zenodo.zip")
if not os.path.exists(ZIP): ZIP = os.path.join(ROOT, "submission_package_nc", "data_repository.zip")
if not os.path.exists(ZIP): ZIP = os.path.join(ROOT, "submission_package", "data_repository.zip")
if len(sys.argv) > 1 and sys.argv[1] in ("--help", "-h"): print(__doc__); sys.exit(0)
tok = os.environ.get("ZENODO_TOKEN")
if not tok:
    print("ZENODO_TOKEN is not set. Set it and rerun, or upload the zip manually:"); print("  ", ZIP); sys.exit(0)
sandbox = "--sandbox" in sys.argv; base = "https://sandbox.zenodo.org/api" if sandbox else "https://zenodo.org/api"
h = {"Authorization": "Bearer " + tok}
META_PATH = os.path.join(ROOT, "manuscript_ns", "zenodo_metadata.json")
meta = json.load(open(META_PATH, encoding="utf-8"))
r = requests.post(base + "/deposit/depositions", json=meta, headers=h, timeout=60); r.raise_for_status(); dep = r.json()
print("deposition:", dep["id"], "draft DOI:", dep.get("doi"), "metadata:", dep["links"]["html"])
bucket = dep["links"].get("bucket")
if bucket:
    with open(ZIP, "rb") as fh: r2 = requests.put(bucket + "/" + os.path.basename(ZIP), data=fh, headers=h, timeout=600); r2.raise_for_status()
else:
    with open(ZIP, "rb") as fh: r2 = requests.post(dep["links"]["files"], data={"name": os.path.basename(ZIP)}, files={"file": fh}, headers=h, timeout=600); r2.raise_for_status()
print("uploaded:", os.path.basename(ZIP))
json.dump({"deposition_id": dep["id"], "doi": dep.get("doi"), "html": dep["links"]["html"], "sandbox": sandbox, "published": False}, open(os.path.join(ROOT, "submission_package_nc", "zenodo_deposition.json"), "w"), indent=1)
if "--publish" in sys.argv:
    r3 = requests.post(base + "/deposit/depositions/%s/actions/publish" % dep["id"], headers=h, timeout=60); r3.raise_for_status(); print("PUBLISHED:", r3.json().get("doi"))
else:
    print("Draft created; NOT published. A human should review and click Publish on the record page above.")
