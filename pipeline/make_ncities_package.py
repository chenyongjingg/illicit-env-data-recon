# -*- coding: utf-8 -*-
"""Assemble the Nature Cities submission package (submission_package_cities/): main text docx+pdf+md, supplementary methods,
figures (5 main + 4 ED), Extended Data Tables 1-33, statements, cover letter, reviewers, pre-response, summary, manifest."""
import os, shutil, subprocess, hashlib, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; SRC = os.path.join(ROOT, "manuscript_cities"); NS = os.path.join(ROOT, "manuscript_ns"); PKG = os.path.join(ROOT, "submission_package_cities")
for d in ("", "figures", "extended_data", "statements"): os.makedirs(os.path.join(PKG, d), exist_ok=True)
pandoc = shutil.which("pandoc") or r"C:\Program Files\Pandoc\pandoc.exe"
def md2docx(md, out, cwd): subprocess.run([pandoc, md, "-f", "markdown-tex_math_dollars", "-t", "docx", "-o", out, "--resource-path=."], cwd=cwd, check=True)
def md2pdf(md, out, cwd):
    subprocess.run([pandoc, md, "-f", "markdown-tex_math_dollars", "-t", "pdf", "-o", out, "--pdf-engine=xelatex", "-V", "geometry:margin=2cm", "-V", "fontsize=10pt", "-V", "mainfont=Cambria", "-V", "CJKmainfont=Microsoft YaHei", "--resource-path=."], cwd=cwd, check=True)
shutil.copy(os.path.join(SRC, "manuscript_cities.md"), os.path.join(PKG, "manuscript_cities.md"))
md2docx(os.path.join(SRC, "manuscript_cities.md"), os.path.join(PKG, "manuscript_cities.docx"), SRC)
md2pdf(os.path.join(SRC, "manuscript_cities.md"), os.path.join(PKG, "manuscript_cities.pdf"), SRC)
shutil.copy(os.path.join(SRC, "supplementary_methods.md"), os.path.join(PKG, "supplementary_methods.md"))
md2docx(os.path.join(SRC, "supplementary_methods.md"), os.path.join(PKG, "supplementary_methods.docx"), SRC)
shutil.copy(os.path.join(SRC, "cover_letter_cities.md"), os.path.join(PKG, "cover_letter_cities.md")); md2docx(os.path.join(SRC, "cover_letter_cities.md"), os.path.join(PKG, "cover_letter_cities.docx"), SRC)
for f in ["suggested_reviewers_cities.md", "pre_response_to_reviewers_cities.md", "title_options_cities.md"]:
    shutil.copy(os.path.join(SRC, f), os.path.join(PKG, f))
for f in ["figures", "extended_data", "statements"]:
    for fn in os.listdir(os.path.join(SRC, f)): shutil.copy(os.path.join(SRC, f, fn), os.path.join(PKG, f, fn))
for fn in os.listdir(os.path.join(NS, "extended_data")): shutil.copy(os.path.join(NS, "extended_data", fn), os.path.join(PKG, "extended_data", fn))
for fn in os.listdir(os.path.join(NS, "figures")):
    if fn.startswith("ED_Fig"): shutil.copy(os.path.join(NS, "figures", fn), os.path.join(PKG, "figures", fn))
for f in ["NATURE_CITIES_SUMMARY.md", "redteam_nature_cities.md"]:
    if os.path.exists(os.path.join(ROOT, f)): shutil.copy(os.path.join(ROOT, f), os.path.join(PKG, f))
man = {}
for dp, _, fns in os.walk(PKG):
    for fn in fns:
        p = os.path.join(dp, fn); rel = os.path.relpath(p, PKG).replace("\\", "/")
        if rel == "MANIFEST_SHA256.json": continue
        man[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump(man, open(os.path.join(PKG, "MANIFEST_SHA256.json"), "w"), indent=1)
print("Nature Cities package assembled:", len(man), "files in", PKG)
