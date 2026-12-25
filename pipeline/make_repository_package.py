# -*- coding: utf-8 -*-
"""Assemble the de-identified repository package for Zenodo/OSF (no raw third-party copyright pages)."""
import os, shutil, zipfile, hashlib, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
STAGE = os.path.join(ROOT, "submission_package", "data_repository")
if os.path.exists(STAGE): shutil.rmtree(STAGE)
os.makedirs(STAGE, exist_ok=True)
def cp(src, dst):
    s = os.path.join(ROOT, src); d = os.path.join(STAGE, dst)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    if os.path.isdir(s): shutil.copytree(s, d, dirs_exist_ok=True)
    else: shutil.copy(s, d)
for item, dst in [
 ("data/records_final.jsonl","data/records_final.jsonl"), ("data/records_meta.json","data/records_meta.json"),
 ("data/records_src","data/records_src"), ("data/expansion_records.csv","data/expansion_records.csv"),
 ("data/price_layers.csv","data/price_layers.csv"), ("data/price_layers_unit.csv","data/price_layers_unit.csv"),
 ("data/analysis","data/analysis"), ("data/cases","data/cases"), ("data/corpus_index.json","data/corpus_index.json"),
 ("data/coding","data/coding"), ("data/screening","data/screening"), ("data/longitudinal","data/longitudinal"),
 ("coders","coders"), ("human_coding","human_coding"), ("00_protocol","protocol"), ("logs","logs"),
 ("analysis","analysis"), ("experiments","experiments"), ("pipeline","pipeline"), ("scripts","scripts"),
 ("requirements.txt","requirements.txt"), ("run_all.py","run_all.py"), ("README.md","README.md"),
 ("state.json","state.json"), ("audit_report.md","audit_report.md"), ("HUMAN_TASKS.md","HUMAN_TASKS.md"),
 ("data/figures","data/figures"), ("manuscript_ns","manuscript_ns"), ("manuscript_nc","manuscript_nc"), ("reproduce_report.md","reproduce_report.md"), ("REVISION_LOG.md","REVISION_LOG.md"), ("FINAL_CHECKLIST.md","FINAL_CHECKLIST.md"), ("HUMAN_TASKS.md","HUMAN_TASKS.md"),
 ("CITATION.cff","CITATION.cff"), ("pre_response_to_reviewers.md","pre_response_to_reviewers.md"), ("redteam_review.md","redteam_review.md"), ("redteam","redteam"), ("ROUND3_SUMMARY.md","ROUND3_SUMMARY.md"), ("ROUND4_SUMMARY.md","ROUND4_SUMMARY.md"), ("ROUND5_SUMMARY.md","ROUND5_SUMMARY.md"), ("ROUND6_SUMMARY.md","ROUND6_SUMMARY.md"), ("submission_package_nc/submission_checklist_nc.md","submission_checklist_nc.md"),
 ("manuscript_cities","manuscript_cities"), ("manuscript_sa","manuscript_sa"), ("NATURE_CITIES_SUMMARY.md","NATURE_CITIES_SUMMARY.md"), ("SA_SUMMARY.md","SA_SUMMARY.md"), ("SA_FINAL_CHECKLIST.md","SA_FINAL_CHECKLIST.md"), ("SA_SUBMISSION_READY.md","SA_SUBMISSION_READY.md"), ("redteam_sa.md","redteam_sa.md"), ("redteam_nature_cities.md","redteam_nature_cities.md"), ("data/field_tiers.md","data/field_tiers.md"), ("data/derived_data_README.md","data/derived_data_README.md"), ("data/raw_snapshot_manifest.json","data/raw_snapshot_manifest.json"), ("NOT_REDISTRIBUTED.md","NOT_REDISTRIBUTED.md"), ("LICENSE","LICENSE"), ("LICENSE-CC-BY-4.0.txt","LICENSE-CC-BY-4.0.txt"), ("validation","validation"), ("data/records_final.jsonl","data/records_final.jsonl"),
]:
    if os.path.exists(os.path.join(ROOT, item)): cp(item, dst)
# drop caches / backups
for dp, dns, fns in os.walk(STAGE, topdown=True):
    if "__pycache__" in dns:
        shutil.rmtree(os.path.join(dp, "__pycache__"), ignore_errors=True); dns.remove("__pycache__")
    for fn in fns:
        if fn.endswith(".pyc") or fn.startswith("_template_pre_trim"):
            os.remove(os.path.join(dp, fn))
# do not ship Zenodo working records inside the archive (deposition/digest files describe the archive itself)
for _z in ["manuscript_sa/zenodo_deposition.json", "manuscript_sa/zenodo_deposition_reserved.json", "manuscript_sa/zenodo_zip_digest.json", "manuscript_sa/zenodo_v101_draft.json", "manuscript_sa/zenodo_v102_draft.json"]:
    _p = os.path.join(STAGE, _z)
    if os.path.exists(_p): os.remove(_p)
# do not ship raw copyright pages, raw satellite/GHSL rasters, the third-party fee-schedule PDF or PII key
for bad in ["data/pii", "experiments/EXP-1/results/_smoke.csv", "experiments/EXP-28/raw", "experiments/EXP-38/lyg_fee_schedule_2015.pdf"]:
    p = os.path.join(STAGE, bad)
    if os.path.isdir(p): shutil.rmtree(p, ignore_errors=True)
    elif os.path.exists(p): os.remove(p)
open(os.path.join(STAGE, "LICENSE_DATA.txt"), "w", encoding="utf-8").write(
"Data, codebooks, coded tables and figures: Creative Commons Attribution 4.0 International (CC BY 4.0).\nCode: MIT License.\nPublic regulatory/judicial documents remain subject to their original terms; raw third-party web pages are not redistributed here.\n")
manifest = {}
for dp, _, fns in os.walk(STAGE):
    for fn in fns:
        p = os.path.join(dp, fn); rel = os.path.relpath(p, STAGE).replace("\\", "/")
        if rel == "MANIFEST_SHA256.json": continue
        manifest[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump(manifest, open(os.path.join(STAGE, "MANIFEST_SHA256.json"), "w"), indent=1)
zpath = os.path.join(ROOT, "submission_package", "data_repository.zip")
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for dp, dns, fns in os.walk(STAGE):
        dns[:] = [d for d in dns if d != "__pycache__"]
        for fn in fns:
            if fn.endswith(".pyc"): continue
            p = os.path.join(dp, fn); z.write(p, os.path.relpath(p, STAGE))
print("repo package files:", len(manifest), "| zip:", zpath, round(os.path.getsize(zpath)/1e6, 2), "MB")
