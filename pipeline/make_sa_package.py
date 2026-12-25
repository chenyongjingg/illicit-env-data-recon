# -*- coding: utf-8 -*-
"""Assemble the Science Advances submission package (submission_package_sa/): main docx+pdf+md, supplementary pdf+docx+md,
figures (6 main + 8 SM), supplementary data CSVs, cover letter, plain-language summary, reviewers, pre-response, checklist,
title options, SA_SUMMARY, redteam, MANIFEST."""
import os, shutil, subprocess, hashlib, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; SRC = os.path.join(ROOT, "manuscript_sa"); PKG = os.path.join(ROOT, "submission_package_sa")
for d in ("", "figures", "supplementary"): os.makedirs(os.path.join(PKG, d), exist_ok=True)
pandoc = shutil.which("pandoc") or r"C:\Program Files\Pandoc\pandoc.exe"
def md2docx(md, out, cwd): subprocess.run([pandoc, md, "-f", "markdown-tex_math_dollars", "-t", "docx", "-o", out, "--resource-path=."], cwd=cwd, check=True)
def md2pdf(md, out, cwd):
    subprocess.run([pandoc, md, "-f", "markdown-tex_math_dollars", "-t", "pdf", "-o", out, "--pdf-engine=xelatex", "-V", "geometry:margin=2cm", "-V", "fontsize=10pt", "-V", "mainfont=Cambria", "-V", "CJKmainfont=Microsoft YaHei", "--resource-path=."], cwd=cwd, check=True)
shutil.copy(os.path.join(SRC, "manuscript_sa.md"), os.path.join(PKG, "manuscript_sa.md"))
md2docx(os.path.join(SRC, "manuscript_sa.md"), os.path.join(PKG, "manuscript_sa.docx"), SRC)
md2pdf(os.path.join(SRC, "manuscript_sa.md"), os.path.join(PKG, "manuscript_sa.pdf"), SRC)
for f in ("supplementary_materials.md", "supplementary_materials.pdf"): shutil.copy(os.path.join(SRC, f), os.path.join(PKG, f))
md2docx(os.path.join(SRC, "supplementary_materials.md"), os.path.join(PKG, "supplementary_materials.docx"), SRC)
for f in os.listdir(os.path.join(SRC, "figures")): shutil.copy(os.path.join(SRC, "figures", f), os.path.join(PKG, "figures", f))
for f in os.listdir(os.path.join(SRC, "supplementary")): shutil.copy(os.path.join(SRC, "supplementary", f), os.path.join(PKG, "supplementary", f))
for f in ("cover_letter_sa.md", "plain_language_summary.md", "suggested_reviewers_sa.md", "pre_response_sa.md", "submission_checklist_sa.md", "title_options_sa.md"):
    shutil.copy(os.path.join(SRC, f), os.path.join(PKG, f))
for f, out in (("cover_letter_sa.md", "cover_letter_sa.docx"), ("plain_language_summary.md", "plain_language_summary.docx")):
    md2docx(os.path.join(SRC, f), os.path.join(PKG, out), SRC)
for f in ("SA_SUMMARY.md", "redteam_sa.md", "SA_FINAL_CHECKLIST.md", "SA_SUBMISSION_READY.md", "HUMAN_TASKS.md", "validation/sa_final_check_report.md", "validation/sa_final_diff.md", "validation/reference_verification_sa.md", "validation/reference_verification_sa.csv", "validation/sa_check_report.md", "validation/sa_claims.csv"):
    if os.path.exists(os.path.join(ROOT, f)): shutil.copy(os.path.join(ROOT, f), os.path.join(PKG, os.path.basename(f)))
for f in ("zenodo_metadata_sa.json", "ZENODO_backfill_checklist.md", "zenodo_deposition.json"): shutil.copy(os.path.join(SRC, f), os.path.join(PKG, f))
zsrc = os.path.join(ROOT, "submission_package", "data_repository.zip")
if os.path.exists(zsrc):
    shutil.copy(zsrc, os.path.join(PKG, "illicit-env-data-recon_v1.0_zenodo.zip")); shutil.copy(zsrc, os.path.join(PKG, "data_repository.zip"))
man = {}
for dp, _, fns in os.walk(PKG):
    for fn in fns:
        p = os.path.join(dp, fn); rel = os.path.relpath(p, PKG).replace("\\", "/")
        if rel == "MANIFEST_SHA256.json": continue
        man[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump(man, open(os.path.join(PKG, "MANIFEST_SHA256.json"), "w"), indent=1)
print("SA package assembled:", len(man), "files in", PKG)
