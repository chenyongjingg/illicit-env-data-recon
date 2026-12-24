# -*- coding: utf-8 -*-
"""Assemble the Nature Communications submission package (docx/md, figures, ED, statements, cover letter)."""
import os, shutil, subprocess, sys, hashlib, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
SRC = os.path.join(ROOT, "manuscript_ns"); NC = os.path.join(ROOT, "manuscript_nc"); PKG = os.path.join(ROOT, "submission_package_nc")
for d in (NC, os.path.join(NC, "figures"), os.path.join(NC, "extended_data"), os.path.join(NC, "statements"), PKG, os.path.join(PKG, "figures"), os.path.join(PKG, "extended_data"), os.path.join(PKG, "statements")):
    os.makedirs(d, exist_ok=True)
shutil.copy(os.path.join(SRC, "manuscript_ns.md"), os.path.join(NC, "manuscript_NC.md"))
shutil.copy(os.path.join(SRC, "manuscript_ns.md"), os.path.join(PKG, "manuscript_NC.md"))
# copy figures and ED
for f in os.listdir(os.path.join(SRC, "figures")):
    shutil.copy(os.path.join(SRC, "figures", f), os.path.join(NC, "figures", f)); shutil.copy(os.path.join(SRC, "figures", f), os.path.join(PKG, "figures", f))
for f in os.listdir(os.path.join(SRC, "extended_data")):
    shutil.copy(os.path.join(SRC, "extended_data", f), os.path.join(NC, "extended_data", f)); shutil.copy(os.path.join(SRC, "extended_data", f), os.path.join(PKG, "extended_data", f))
for f in os.listdir(os.path.join(SRC, "statements")):
    shutil.copy(os.path.join(SRC, "statements", f), os.path.join(NC, "statements", f)); shutil.copy(os.path.join(SRC, "statements", f), os.path.join(PKG, "statements", f))
# pandoc conversion with tex_math_dollars disabled (currency $ must not become math)
pandoc = shutil.which("pandoc") or r"C:\Program Files\Pandoc\pandoc.exe"
def md2docx(md, out, cwd):
    subprocess.run([pandoc, md, "-f", "markdown-tex_math_dollars", "-t", "docx", "-o", out, "--resource-path=."], cwd=cwd, check=True)
md2docx(os.path.join(SRC, "manuscript_ns.md"), os.path.join(NC, "manuscript_NC.docx"), SRC)
shutil.copy(os.path.join(NC, "manuscript_NC.docx"), os.path.join(PKG, "manuscript_NC.docx"))
# PDF via pandoc + xelatex (Cambria for Latin/symbols, Microsoft YaHei for the few CJK characters in the reference list)
def md2pdf(md, out, cwd):
    subprocess.run([pandoc, md, "-f", "markdown-tex_math_dollars", "-t", "pdf", "-o", out, "--pdf-engine=xelatex",
                    "-V", "geometry:margin=2cm", "-V", "fontsize=10pt", "-V", "mainfont=Cambria", "-V", "CJKmainfont=Microsoft YaHei",
                    "--resource-path=."], cwd=cwd, check=True)
md2pdf(os.path.join(SRC, "manuscript_ns.md"), os.path.join(NC, "manuscript_NC.pdf"), SRC)
shutil.copy(os.path.join(NC, "manuscript_NC.pdf"), os.path.join(PKG, "manuscript_NC.pdf"))
# cover letter & other text files
for f in ["cover_letter_nc.md", "presubmission_enquiry_nc.md", "suggested_reviewers_nc.md", "submission_checklist_nc.md", "highlights_nc.md", "title_options.md", "references_verified.csv"]:
    s = os.path.join(SRC, f)
    if os.path.exists(s):
        shutil.copy(s, os.path.join(PKG, f)); shutil.copy(s, os.path.join(NC, f))
for f in ["pre_response_to_reviewers.md", "redteam_review.md", "ROUND3_SUMMARY.md", "ROUND4_SUMMARY.md", "ROUND5_SUMMARY.md", "ROUND6_SUMMARY.md", "FINAL_CHECKLIST.md", "HUMAN_TASKS.md"]:
    if os.path.exists(os.path.join(ROOT, f)):
        shutil.copy(os.path.join(ROOT, f), os.path.join(PKG, f))
if os.path.exists(os.path.join(ROOT, "submission_package", "data_repository.zip")):
    shutil.copy(os.path.join(ROOT, "submission_package", "data_repository.zip"), os.path.join(PKG, "data_repository.zip"))
    shutil.copy(os.path.join(ROOT, "submission_package", "data_repository.zip"), os.path.join(PKG, "illicit-env-data-recon_v1.0_zenodo.zip"))
for f in ["ZENODO_GITHUB_RELEASE_STEPS.md", "zenodo_metadata.json", "title_options.md"]:
    s0 = os.path.join(SRC, f)
    if os.path.exists(s0):
        shutil.copy(s0, os.path.join(PKG, f))
if os.path.exists(os.path.join(SRC, "cover_letter_nc.md")):
    md2docx(os.path.join(SRC, "cover_letter_nc.md"), os.path.join(PKG, "cover_letter_nc.docx"), SRC); shutil.copy(os.path.join(PKG, "cover_letter_nc.docx"), os.path.join(NC, "cover_letter_nc.docx"))
# manifest
man = {}
for dp, _, fns in os.walk(PKG):
    for fn in fns:
        p = os.path.join(dp, fn); rel = os.path.relpath(p, PKG).replace("\\", "/")
        if rel == "MANIFEST_SHA256.json": continue
        man[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump(man, open(os.path.join(PKG, "MANIFEST_SHA256.json"), "w"), indent=1)
print("NC package assembled:", len(man), "files in", PKG)

if __name__ == "__main__":
    pass
