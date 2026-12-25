# -*- coding: utf-8 -*-
"""Assemble the Science Advances Supplementary Materials:
  - Supplementary Text = detailed protocols (from the frozen methods template, re-rendered with the SA citation order)
  - Figs. S1-S8, Tables S1-S38 (ED Tables 1-33 renumbered; new S34-S38 for EXP-39/40/38 and threshold)
  - Data S1-S10 (CSV files)
All "Extended Data" wording is converted to Supplementary numbering. Writes manuscript_sa/supplementary_materials.md and
copies figure/data files into manuscript_sa/figures and manuscript_sa/supplementary/.
"""
import os, re, shutil, json
import pandas as pd
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; NS = os.path.join(ROOT, "manuscript_ns"); MC = os.path.join(ROOT, "manuscript_cities"); SA = os.path.join(ROOT, "manuscript_sa"); EXP = os.path.join(ROOT, "experiments")
FIG = os.path.join(SA, "figures"); DATA = os.path.join(SA, "supplementary"); os.makedirs(DATA, exist_ok=True)
def conv(s):
    s = re.sub(r"Extended Data Table (\d+)", lambda m: "Table S%s" % m.group(1), s)
    s = re.sub(r"Extended Data Fig\.? ?(\d+)", lambda m: "Fig. S%s" % m.group(1), s)
    s = re.sub(r"Extended Data Figs\.? ?(\d+)[–-](\d+)", lambda m: "Figs. S%s–S%s" % (m.group(1), m.group(2)), s)
    s = re.sub(r"Extended Data Tables? ?(\d+)[–-](\d+)", lambda m: "Tables S%s–S%s" % (m.group(1), m.group(2)), s)
    s = s.replace("Extended Data Figures", "Supplementary Figures").replace("Extended Data Tables", "Supplementary Tables").replace("Extended Data Fig.", "Supplementary Fig.").replace("Extended Data", "Supplementary")
    return s
# --- supplementary text template
sup = open(os.path.join(MC, "supplementary_methods_template.md"), encoding="utf-8").read()
sup = conv(sup)
sup = sup.replace("## Supplementary Methods", "## Supplementary Text", 1)
_sm_a = "a DOI-bearing Zenodo archive of this release is reserved ([TODO: DOI])"
_sm_b = "a DOI-bearing Zenodo archive of this release is available at %s (concept DOI, which resolves to the latest version)" % "https://doi.org/10.5281/zenodo.25627890"
assert sup.count(_sm_a) == 1, sup.count(_sm_a)
sup = sup.replace(_sm_a, _sm_b).replace("(the reserved Zenodo archive DOI is given above)", "(the Zenodo archive DOI is given above)")
open(os.path.join(SA, "supplementary_text_template.md"), "w", encoding="utf-8").write(sup)
cmd = ["python", os.path.join(ROOT, "pipeline", "sa_build.py")]
import subprocess; subprocess.run(cmd, cwd=ROOT, check=True)
supp_txt = open(os.path.join(SA, "supplementary_text.md"), encoding="utf-8").read() if os.path.exists(os.path.join(SA, "supplementary_text.md")) else None

# --- tables S1-S33 from ED tables
def ed_files():
    out = []
    for d in (os.path.join(NS, "extended_data"), os.path.join(MC, "extended_data")):
        for fn in sorted(os.listdir(d)):
            m = re.match(r"ED_Table(\d+)_.*\.md$", fn)
            if m: out.append((int(m.group(1)), os.path.join(d, fn)))
    out.sort(); return out
eds = ed_files(); assert [n for n, _ in eds] == list(range(1, 34)), [n for n, _ in eds]
tables_md = []
for n, path in eds:
    s = conv(open(path, encoding="utf-8").read())
    if re.search(r"^#+\s*Table S%d\b" % n, s, flags=re.M):
        s = re.sub(r"^#+\s*Table S%d[^\n]*" % n, "### Table S%d" % n, s, count=1, flags=re.M)
        s = re.sub(r"^# (.*)$", r"### \1", s, flags=re.M)
    else:
        s = re.sub(r"^# (.*)$", r"#### \1", s, flags=re.M)
        s = "### Table S%d\n\n" % n + s
    tables_md.append(s.strip())
# --- new tables S34-S38
def md_table(df):
    cols = list(df.columns); L = ["| " + " | ".join(map(str, cols)) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for _, r in df.iterrows():
        cs = []
        for c in cols:
            v = r[c]
            if isinstance(v, float): cs.append(("%.2f" % v).rstrip("0").rstrip(".") if abs(v) < 1e4 else "%.1f" % v)
            else: cs.append(str(v).replace("|", "/")[:160])
        L.append("| " + " | ".join(cs) + " |")
    return "\n".join(L)
au = pd.read_csv(os.path.join(EXP, "EXP-39", "results", "exp39_node_audit.csv")); s39 = json.load(open(os.path.join(EXP, "EXP-39", "results", "exp39_summary.json")))
tables_md.append("### Table S34\n\n**EXP-39 Tier-1 evidence audit of the frame, 18 compliance base records.** Source-verbatim fields only: `enforcement_trigger` (verbatim string; coded by a mechanical keyword rule) and `repeat_offense`. Records: %s. Trigger coding counts: external signal %d, inspection or campaign %d, case selection or other %d of 18. Repeat offence: yes %d, no %d, unknown %d of 18. The expansion layer (13 cases) carries no structured trigger or repeat field.\n\n%s" % (
    ", ".join(au.record_id), s39["trigger_coding"]["counts_18"].get("external_signal", 0), s39["trigger_coding"]["counts_18"].get("inspection_or_campaign", 0), s39["trigger_coding"]["counts_18"].get("case_selection_or_other", 0),
    s39["repeat_offense"]["compliance_18"].get("yes", 0), s39["repeat_offense"]["compliance_18"].get("no", 0), s39["repeat_offense"]["compliance_18"].get("unknown", 0), md_table(au)))
cs39 = pd.read_csv(os.path.join(EXP, "EXP-39", "results", "exp39_crime_script.csv"))
tables_md.append("### Table S35\n\n**EXP-39 crime-script stages: verbatim quotes, source document and URL (three cases; 20 excerpts, each verified as an exact substring of the stored evidence packet).**\n\n" + md_table(cs39[["record_id", "case_label", "stage", "doc", "url", "quote", "verified_substring"]]))
d40 = pd.read_csv(os.path.join(EXP, "EXP-40", "results", "exp40_disclosure.csv")); s40 = json.load(open(os.path.join(EXP, "EXP-40", "results", "exp40_summary.json")))
tables_md.append("### Table S36\n\n**EXP-40 disclosure of five non-China compliance-falsification cases (stored snapshots only; each coded field verified by a string in the snapshot).** Unit price of the falsified record disclosed or computable: %d of %d. China comparison: 10 unit-price points from 10 of 31 compliance records (5 fee layer, 5 proceeds layer).\n\n%s" % (
    s40["unit_price_of_record_disclosed_or_computable"], s40["non_china_cases"], md_table(d40[["case", "jurisdiction", "year", "document", "quantity_text", "amount_text", "unit_price_of_record_disclosed", "procedural_status"]])))
s38 = json.load(open(os.path.join(EXP, "EXP-38", "results", "exp38_comparator.json")))
t38 = pd.DataFrame([dict(product=s38["product"], recorded_base_RMB=s38["recorded"]["unit_price_base"], recorded_low=s38["recorded"]["unit_price_low"], recorded_high=s38["recorded"]["unit_price_high"],
                         schedule=s38["official_schedule"]["document"] + " (" + s38["official_schedule"]["date"] + ")", cap_steady_state=s38["official_schedule"]["fees"]["steady_state_loaded_light_gasoline"],
                         cap_dual_idle=s38["official_schedule"]["fees"]["dual_idle_or_smoke_upto"], cap_idle_gas=s38["official_schedule"]["fees"]["idle_free_acceleration_gasoline"], cap_idle_diesel=s38["official_schedule"]["fees"]["idle_free_acceleration_diesel"],
                         ratio_steady=s38["ratios_recorded_over_cap"]["steady_state_loaded_light_gasoline"], ratio_dual=s38["ratios_recorded_over_cap"]["dual_idle_or_smoke_upto"], ratio_idle_gas=s38["ratios_recorded_over_cap"]["idle_free_acceleration_gasoline"], ratio_idle_diesel=s38["ratios_recorded_over_cap"]["idle_free_acceleration_diesel"])])
tables_md.append("### Table S37\n\n**EXP-38 legitimate-fee comparator (one product: vehicle emission certificate; official schedule 连价费〔2015〕46 号, Lianyungang, 2015-05-07; PDF sha256 %s).** Caveats: %s\n\n%s" % (s38["official_schedule"]["pdf_sha256"], "; ".join(s38["caveats"]), md_table(t38)))
th = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "threshold_table.csv"))
tables_md.append("### Table S38\n\n**EXP-28 threshold inversion: smallest shift δ at which the directional-minus-random contrast is positive, per city and model class (in-sample sweep; contrast averaged over the four rates for `dstar_any_rate`, and at rate 10% for `dstar_rate10`; NaN = never positive).**\n\n" + md_table(th.round(2)))
# --- figures S1-S8
figs = [("ED_Fig1_supply_network.png", "FigS1_supply_network.png", "**Fig. S1 | Supply-chain co-occurrence network from coded fields.** Nodes are chain-tier × actor-type combinations and asset-type categories; edge width is the number of coded records in which two categories co-occur (n = 53 records). Interpretive categories are exploratory."),
        ("ED_Fig2_targeting_geometry.png", "FigS2_targeting_geometry.png", "**Fig. S2 | Targeting, direction and contamination geometry at 10% contamination (original three cities; in-sample EXP-1 design).**"),
        ("ED_Fig3_allocation_misallocation.png", "FigS3_allocation_misallocation.png", "**Fig. S3 | Allocation consequences of directional contamination (out-of-fold primary analysis, original three cities).** Population-weighted budget share redirected away from vulnerable cells per ¥10,000 of top-decile budget, and vulnerable residents removed per 100,000."),
        ("ED_Fig4_PRISMA.png", "FigS4_PRISMA.png", "**Fig. S4 | Retrieval, screening and coding flow.** 103 base snapshots retrieved, 72 usable after screening, 40 coded base records, 7 expansion documents giving 14 entries (13 new cases and one duplicate refinement), 53 records in total."),
        (None, "FigS5_clean_coverage_traits.png", "**Fig. S5 | Clean-list vulnerable coverage and city traits.** (a) Vulnerable share of the clean top decile by city (mean over three model classes). (b) City-level contrast against standardised traits; Spearman rank correlations, descriptive (n = 13)."),
        (None, "FigS6_spatial_scale.png", "**Fig. S6 | Spatial scale: 1 km vs 500 m contrasts for the five new cities (random forest and ridge).**"),
        ("Fig3_exp1_dose_response.png", "FigS7_dose_response.png", "**Fig. S7 | Dose–response of vulnerable-cell dropout by contamination rate and arm (in-sample EXP-1 design, original three cities; 300 trees).**"),
        ("Fig4_detection.png", "FigS8_detection.png", "**Fig. S8 | Audit detection and cost–recovery (original three cities; in-sample baseline).** Residual-risk versus random audit; detection, precision and net recovery at assumed costs.")]
fig_md = []
for src, dst, cap in figs:
    if src:
        for ext in (".png", ".pdf"):
            s0 = os.path.join(NS, "figures", src.replace(".png", ext))
            if os.path.exists(s0): shutil.copy(s0, os.path.join(FIG, dst.replace(".png", ext)))
    fig_md.append("![%s](figures/%s)\n\n%s\n" % (dst.replace(".png", ""), dst, cap))
# --- data S1-S10
data_src = [("Data_S1_unit_price_points.csv", os.path.join(EXP, "EXP-4", "results", "unit_price_points_expanded.csv"), "Unit-price points (fee layer and proceeds layer; 10 records)."),
            ("Data_S2_exp28_city_summary.csv", os.path.join(EXP, "EXP-28", "results", "city_summary.csv"), "13-city typology summary (EXP-28)."),
            ("Data_S3_exp34_mapping_summary.csv", os.path.join(EXP, "EXP-34", "results", "mapping_summary.csv"), "Facility-to-grid mapping scenarios (EXP-34)."),
            ("Data_S4_exp29_mo_overall.csv", os.path.join(EXP, "EXP-29", "results", "mo_overall.csv"), "Multi-objective priority rules (EXP-29)."),
            ("Data_S5_exp36_quintile_summary.csv", os.path.join(EXP, "EXP-36", "results", "quintile_summary.csv"), "Population-quintile predicted-heat changes (EXP-36)."),
            ("Data_S6_exp35_repair_summary.csv", os.path.join(EXP, "EXP-35", "results", "repair_summary.csv"), "Detection and repair by city and model (EXP-35)."),
            ("Data_S7_exp30_allocation_summary.csv", os.path.join(EXP, "EXP-30", "results", "allocation_summary.csv"), "Cross-city audit budget allocation (EXP-30)."),
            ("Data_S8_exp39_node_audit.csv", os.path.join(EXP, "EXP-39", "results", "exp39_node_audit.csv"), "Tier-1 evidence audit of the frame (EXP-39)."),
            ("Data_S9_exp39_crime_script.csv", os.path.join(EXP, "EXP-39", "results", "exp39_crime_script.csv"), "Crime-script verbatim quotes with source URLs (EXP-39)."),
            ("Data_S10_exp28_threshold_table.csv", os.path.join(EXP, "EXP-28", "results", "threshold_table.csv"), "Threshold inversion of the shift sweep.")]
data_md = []
for dst, src, desc in data_src:
    if os.path.exists(src): shutil.copy(src, os.path.join(DATA, dst)); data_md.append("- `%s` — %s" % (dst, desc))
    else: print("MISSING data source", src)
body = ["# Supplementary Materials", "", "**The illicit market for environmental compliance records and its propagation into public allocation models**", "",
        "Yongjin Chen, Ziying Xue, Songze Zhu — People's Public Security University of China, Beijing 100038, China", "",
        "This file contains the Supplementary Text (detailed protocols), Figs. S1–S8, Tables S1–S38 and the list of Supplementary Data. Reference numbers continue the main reference list.", "",
        "## Supplementary Text", "", conv(supp_txt.replace("## Supplementary Text", "", 1).strip()) if supp_txt else "(supplementary text missing)", "",
        "## Supplementary Figures", ""] + fig_md + ["## Supplementary Tables", ""] + tables_md + ["", "## Supplementary Data", ""] + data_md + [""]
open(os.path.join(SA, "supplementary_materials.md"), "w", encoding="utf-8").write("\n".join(body))
print("supplementary_materials.md written:", len("\n".join(body)) // 1000, "k chars; tables:", len(tables_md), "figs:", len(fig_md), "data:", len(data_md))
