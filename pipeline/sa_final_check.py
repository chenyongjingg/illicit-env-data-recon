# -*- coding: utf-8 -*-
"""SA final checks: Supplementary cross-reference consistency, docx/pdf rendering of special symbols, figures resolution,
TODO/funding/AI strings in the built files. Reads submission_package_sa/ (run make_sa_package first).
Outputs: validation/sa_final_check_report.md
"""
import os, re, json, zipfile
import pypdf
from PIL import Image
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; PKG = os.path.join(ROOT, "submission_package_sa"); SRC = os.path.join(ROOT, "manuscript_sa"); VAL = os.path.join(ROOT, "validation")
rows = []; fails = []
def rec(item, detail, ok):
    rows.append(dict(item=item, detail=detail, ok=bool(ok)))
    if not ok: fails.append((item, detail))
md = open(os.path.join(PKG, "manuscript_sa.md"), encoding="utf-8").read()
smd = open(os.path.join(PKG, "supplementary_materials.md"), encoding="utf-8").read()
main_part = md.split("## References and Notes")[0]
after = md.split("## References and Notes")[1]
# ---------- cross references ----------
def parse_srefs(text, kind):
    out = set()
    for m in re.finditer(kind + r"s? (S\d+(?:\s*[–,-]\s*S?\d+)*)", text):
        grp = m.group(1)
        for part in re.split(r"\s*,\s*", grp):
            mm = re.match(r"S?(\d+)\s*[–-]\s*S?(\d+)", part)
            if mm:
                a, b = int(mm.group(1)), int(mm.group(2))
                if a <= b and b - a < 60: out.update(range(a, b + 1))
            elif re.match(r"S?(\d+)", part): out.add(int(re.match(r"S?(\d+)", part).group(1)))
    return sorted(out)
tref = parse_srefs(main_part + after, "Table")
fref = parse_srefs(main_part + after, r"Fig\.")
dref = parse_srefs(main_part + after, "Data")
sm_tables = sorted(int(x) for x in re.findall(r"### Table S(\d+)\b", smd))
sm_figs = sorted(int(x) for x in re.findall(r"\*\*Fig\. S(\d+) \|", smd))
sm_data = sorted(int(x) for x in re.findall(r"Data_S(\d+)_", smd))
rec("Supplementary Tables exist S1-S38 (SM headings)", "%d headings: %s..%s" % (len(sm_tables), sm_tables[0] if sm_tables else None, sm_tables[-1] if sm_tables else None), sm_tables == list(range(1, 39)))
rec("Tables S cited in main text/captions resolve to existing SM tables", "cited %s" % tref, all(t in sm_tables for t in tref) and len(tref) > 0)
rec("Supplementary Figures exist S1-S8 (SM captions)", "SM captions %s" % sm_figs, sm_figs == list(range(1, 9)))
rec("Figs. S cited in main text/captions resolve", "cited %s" % fref, all(f in sm_figs for f in fref) and len(fref) > 0)
rec("Supplementary Data files exist S1-S10", "SM list %s" % sm_data, sm_data == list(range(1, 11)))
rec("Data S cited in main text/captions resolve", "cited %s" % dref, all(d in sm_data for d in dref))
for f in sorted(os.listdir(os.path.join(PKG, "supplementary"))):
    if f.endswith(".csv"): sm_data_files = True
rec("Data CSVs present in package/supplementary", "%d files" % len([f for f in os.listdir(os.path.join(PKG, "supplementary")) if f.endswith(".csv")]), len([f for f in os.listdir(os.path.join(PKG, "supplementary")) if f.endswith(".csv")]) == 10)
body_only = (main_part + after).split("## Supplementary Materials")[0]
tref_body = parse_srefs(body_only, "Table"); fref_body = parse_srefs(body_only, r"Fig\.")
rec("Supplementary pointers outside the SM list resolve", "Tables %s; Figs %s" % (tref_body, fref_body), all(t in sm_tables for t in tref_body) and all(f in sm_figs for f in fref_body))
uncited_tables = [t for t in sm_tables if t not in tref_body]
rec("SM tables not cited outside the SM list (informational; inherited S1-S33 order)", "uncited: %s" % uncited_tables, True)
main_figs = sorted(set(int(x) for x in re.findall(r"\bFig\. (\d+) \|", after)))
rec("Main figure captions Fig. 1-6 present", "captions %s" % main_figs, main_figs == list(range(1, 7)))
rec("Main figure embeds present in md", "n embeds %d" % len(re.findall(r"!\[Fig\. \d+\]\(figures/", md)), len(re.findall(r"!\[Fig\. \d+\]\(figures/", md)) == 6)
rec("Table 1 present", "", "**Table 1 |" in md)
rec("No 'Extended Data' wording in main or SM", "main %d, SM %d" % (md.count("Extended Data"), smd.count("Extended Data")), md.count("Extended Data") == 0 and smd.count("Extended Data") == 0)
# ---------- references numbering ----------
refsec = after.split("## Acknowledgments")[0]
rn = [int(x) for x in re.findall(r"(?m)^(\d+)\. ", refsec)]
rec("Reference list numbered 1..74 contiguously", "n=%d first=%s last=%s" % (len(rn), rn[:3], rn[-3:]), rn == list(range(1, 75)))
# ---------- docx checks ----------
z = zipfile.ZipFile(os.path.join(PKG, "manuscript_sa.docx")); dx = re.sub(r"<[^>]+>", "", z.read("word/document.xml").decode("utf-8"))
media = [n for n in z.namelist() if n.startswith("word/media/")]
rec("docx embeds figures", "%d media files" % len(media), len(media) >= 6)
for s in ["¥", "°C", "δ", "25CSH113", "deepseek-v4-flash", "10.5281/zenodo.25627890", "I²"]:
    rec("docx text contains %r" % s, "count %d" % dx.count(s), dx.count(s) >= 1)
# ---------- pdf checks ----------
r = pypdf.PdfReader(os.path.join(PKG, "manuscript_sa.pdf")); pt = "".join((p.extract_text() or "") for p in r.pages)
rec("main PDF built", "%d pages, %d chars" % (len(r.pages), len(pt)), len(r.pages) >= 15)
flat = re.sub(r"\s+", "", pt)
for s in ["¥", "°C", "δ", "25CSH113", "deepseek-v4-flash", "10.5281/zenodo.25627890", "I²", "10⁻⁴", "κ"]:
    n_md = len(re.findall(re.escape(s), md)); n_pdf = len(re.findall(re.escape(s), pt)) if s in ("¥",) else (flat.count(s) if s not in ("¥",) else pt.count("¥"))
    ok = (n_pdf >= 1) if n_md > 0 else True
    rec("main PDF renders %r" % s, "md %d, pdf %d" % (n_md, n_pdf), ok)
rec("main PDF has no replacement/missing glyph artefacts", "'??' count %d, U+FFFD %d" % (pt.count("??"), pt.count("\ufffd")), pt.count("??") == 0 and pt.count("\ufffd") == 0)
rec("DOI backfilled: no [TODO: DOI] remains; Zenodo DOI (concept DOI 10.5281/zenodo.25627890) follows the GitHub URL", "", ("[TODO: DOI]" not in md and "10.5281/zenodo.25627890" in md and 0 <= md.find("https://github.com/chenyongjingg/illicit-env-data-recon") < md.find("10.5281/zenodo.25627890")))
rec("no [UNVERIFIED] in manuscript", "count %d" % md.count("UNVERIFIED"), md.count("UNVERIFIED") == 0)
rec("no [TODO] placeholders left in the manuscript (md/docx/pdf)", "md %d, docx %d, pdf %d" % (md.count("[TODO"), dx.count("[TODO"), pt.count("[TODO")), md.count("[TODO") == 0 and dx.count("[TODO") == 0 and pt.count("[TODO") == 0)
rec("main PDF title present", "", "illicitmarketforenvironmentalcompliancerecords" in flat)
rs = pypdf.PdfReader(os.path.join(PKG, "supplementary_materials.pdf")); st = "".join((p.extract_text() or "") for p in rs.pages); sflat = re.sub(r"\s+", "", st)
rec("SM PDF built", "%d pages, %d chars" % (len(rs.pages), len(st)), len(rs.pages) >= 40)
for s in ["TableS38", "Fig.S8", "SupplementaryText", "κ"]:
    rec("SM PDF contains %r" % s, "count %d" % sflat.count(s), sflat.count(s) >= 1)
rec("SM PDF has no 'Extended Data'", "count %d" % sflat.count("ExtendedData"), sflat.count("ExtendedData") == 0)
# ---------- figure resolution ----------
dpi_bad = []
for fn in sorted(os.listdir(os.path.join(SRC, "figures"))):
    if fn.endswith(".png"):
        im = Image.open(os.path.join(SRC, "figures", fn)); dpi = im.info.get("dpi", (0, 0))
        if min(dpi) < 299: dpi_bad.append((fn, dpi))
rec("PNG figures at >=300 dpi", "checked %d PNG; below 300 dpi: %s" % (len([f for f in os.listdir(os.path.join(SRC, 'figures')) if f.endswith('.png')]), dpi_bad), not dpi_bad)
pdfs = [f for f in os.listdir(os.path.join(SRC, "figures")) if f.endswith(".pdf")]
rec("Vector PDF figures present", "%d PDF files" % len(pdfs), len(pdfs) >= 14)
# ---------- manifest ----------
import hashlib
man = json.load(open(os.path.join(PKG, "MANIFEST_SHA256.json"))); bad = [k for k, v in man.items() if hashlib.sha256(open(os.path.join(PKG, k), "rb").read()).hexdigest() != v]
rec("package manifest verifies", "%d entries, %d bad" % (len(man), len(bad)), not bad)
L = ["# SA final checks — cross-references, PDF/docx rendering, figures, manifest", "", "Generated by `pipeline/sa_final_check.py` from `submission_package_sa/`.", "", "| check | detail | result |", "|---|---|---|"]
for x in rows: L.append("| %s | %s | %s |" % (x["item"].replace("|", "/"), str(x["detail"]).replace("|", "/")[:110], "PASS" if x["ok"] else "FAIL"))
L += ["", "**TOTAL: %d checks, %d PASS, %d FAIL**" % (len(rows), sum(x["ok"] for x in rows), len(fails))]
for f in fails: L.append("- FAIL: %s | %s" % f)
open(os.path.join(VAL, "sa_final_check_report.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("final checks:", len(rows), "PASS:", sum(x["ok"] for x in rows), "FAIL:", len(fails))
for f in fails: print("  FAIL", f)
