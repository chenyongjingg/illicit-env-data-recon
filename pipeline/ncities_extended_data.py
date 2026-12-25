# -*- coding: utf-8 -*-
"""Generate Extended Data Tables 28-33 for the Nature Cities manuscript from the Round-7 experiment outputs.
Writes manuscript_cities/extended_data/ED_Table{28..33}_*.md + .csv
"""
import os, json
import numpy as np, pandas as pd
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; EXP = os.path.join(ROOT, "experiments"); OUT = os.path.join(ROOT, "manuscript_cities", "extended_data"); os.makedirs(OUT, exist_ok=True)
def md_table(df, floatfmt="%.2f"):
    cols = list(df.columns)
    L = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if isinstance(v, (float, np.floating)): cells.append("%.2f" % v if abs(v) < 1e4 else "{:,.0f}".format(v))
            elif isinstance(v, (int, np.integer)): cells.append(str(int(v)))
            else: cells.append(str(v))
        L.append("| " + " | ".join(cells) + " |")
    return "\n".join(L)

# ---------- ED 28 ----------
cs = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "city_summary.csv"))
rows = []
for _, r in cs.iterrows():
    c = r["city"]; meta = {}
    for base in (os.path.join(EXP, "EXP-28", "results", "cities", c), os.path.join(EXP, "_archive_sciencedb", "nanjing", "results", "cities", c)):
        p = os.path.join(base, "city.json")
        if os.path.exists(p): meta = json.load(open(p, encoding="utf-8")); break
    rows.append(dict(city=c, country=r["country"], climate_Koppen=r["koppen"], set=r["set"], scene=meta.get("scene", ""), date=(meta.get("scene_datetime") or "")[:10],
                     cloud_pct=meta.get("scene_cloud_pct"), n_cells=int(r["n_cells"]), n_vulnerable=int(r["n_vuln"]), ndvi_mean=r["ndvi_mean"], pop_per_km2=r["pop_mean_per_km2"],
                     lst_mean_c=r["lst_mean_c"], clean_top_vuln=r["clean_vuln_in_top"], clean_top_vuln_share_of_top=round(100 * r["clean_vuln_in_top"] / (0.10 * r["n_cells"]), 1),
                     clean_top_share_of_all_vuln=round(100 * r["clean_vuln_share_of_vuln"], 1), dir_dropout_pct=r["drop_dir"], rnd_dropout_pct=r["drop_rnd"], contrast_pp=r["contrast_dr"],
                     models_positive="%d/3" % int(r["n_models_pos"]), rho_clean_vs_vuln=r["rho_clean"]))
t28 = pd.DataFrame(rows); t28.to_csv(os.path.join(OUT, "ED_Table28_exp28_cities.csv"), index=False, lineterminator="\n")
meta28 = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "oof_meta_pooled.csv")); tr = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "traits_moderation.csv")); sw = json.load(open(os.path.join(EXP, "EXP-28", "results", "sweep_headline.json")))
txt = ["# Extended Data Table 28 | EXP-28: the 13-city sample, clean-list vulnerable coverage and out-of-fold contamination contrast", "",
       "Out-of-fold protocol (EXP-21 specification: 5-fold random CV, 30 draws, rate 10%, delta 2.0 C; random forest 200 trees, gradient boosting, ridge); directional and random arms; contrast = mean directional minus mean random dropout of vulnerable cells from the clean top-decile priority list, averaged over 30 draws and then over the three model classes. Vulnerability: population >= 70th percentile and NDVI <= city median. `clean_top_vuln` = vulnerable cells in the clean top decile (mean over three model classes). Scene/date/cloud from `city.json`; archived Chinese cities from the ScienceDB archive; new cities fetched in EXP-28 (`provenance.json`).", "",
       "**A. City sample and typology**", "", md_table(t28), "",
       "**B. Random-effects pooling (DerSimonian-Laird) of configuration contrasts (percentage points; zero-variance configurations excluded)**", "", md_table(meta28.round(3)), "",
       "**C. City-trait moderation (Spearman rank correlation, n = 13; descriptive; permutation p over 20,000 permutations)**", "", md_table(tr.round(4)), "",
       "**D. delta x rate sweep on the five new cities (EXP-7 specification, in-sample, 300 trees, 30 draws)**: %d configurations: %d positive, %d ties, %d negative (most negative %.2f pp); city-level cells: %d positive, %d tie, %d negative of %d." % (
           sw["new5"]["n_configs"], sw["new5"]["n_positive"], sw["new5"]["n_ties"], sw["new5"]["n_negative"], sw["new5"]["min_contrast"], sw["city_cells"]["n_positive"], sw["city_cells"]["n_tie"], sw["city_cells"]["n_negative"], sw["city_cells"]["n"]), ""]
open(os.path.join(OUT, "ED_Table28_exp28_cities.md"), "w", encoding="utf-8").write("\n".join(txt))

# ---------- ED 29 ----------
ov = pd.read_csv(os.path.join(EXP, "EXP-29", "results", "mo_overall.csv"))
p500 = os.path.join(EXP, "EXP-29", "results_500m", "mo_draws.csv"); has500 = os.path.exists(p500)
L = ["# Extended Data Table 29 | EXP-29: multi-objective priority rules and spatial scale (500 m vs 1 km)", "",
     "**A. Multi-objective priority rules (13 cities x 3 model classes = 39 configurations; rate 10%, delta 2.0 C, out-of-fold, 30 draws).** Composite = w_H rank(predicted LST) + w_P rank(population) + w_G (1 - rank(NDVI)); top decile is the priority list; `single_lst` is the heat-only rule. Contrast = directional minus random dropout of vulnerable cells (percentage points); `configs_mo_lower_than_single` compares each composite rule with the heat-only rule in the same city-model configuration.", "", md_table(ov.round(2)), "",
     "**B. Spatial scale: 500 m vs 1 km grids, five new cities (same scenes, same inclusion rules; random forest and ridge; rate 10%)**", ""]
if has500:
    d5 = pd.read_csv(p500); d5 = d5[(d5.rule == "single_lst") & (d5.arm.isin(["directional", "random"]))]
    p5 = d5.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); p5["diff"] = p5["directional"] - p5["random"]
    c5 = p5.groupby(["city", "model"]).agg(drop500_dir=("directional", "mean"), drop500_rnd=("random", "mean"), contrast500=("diff", "mean")).reset_index()
    d1 = pd.concat([pd.read_csv(os.path.join(EXP, "EXP-21", "results", "draws.csv")), pd.read_csv(os.path.join(EXP, "EXP-28", "results", "oof_draws.csv"))]); d1 = d1[d1.rate_pct == 10.0]
    p1 = d1.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); p1["diff"] = p1["directional"] - p1["random"]
    c1 = p1.groupby(["city", "model"]).agg(drop1k_dir=("directional", "mean"), drop1k_rnd=("random", "mean"), contrast1k=("diff", "mean")).reset_index()
    m = c5.merge(c1, on=["city", "model"]).round(2); m.to_csv(os.path.join(OUT, "ED_Table29_exp29_maup.csv"), index=False, lineterminator="\n")
    L += [md_table(m), "", "Notes: 500-m grids rebuild the same Landsat and GHSL inputs with the archived build_grid.py at `--res 500` and the same inclusion rules (cloud-fraction ceiling 0.10, built-up minimum 0.05); all other protocol settings are unchanged (rate 10%, delta 2.0 C, 30 draws, the same deterministic contamination seeds keyed by city, rate, draw and arm)."]
else:
    L += ["(500-m results pending)"]
open(os.path.join(OUT, "ED_Table29_exp29_multiobjective_maup.md"), "w", encoding="utf-8").write("\n".join(L))

# ---------- ED 30 ----------
ms = pd.read_csv(os.path.join(EXP, "EXP-34", "results", "mapping_summary.csv")); mc = pd.read_csv(os.path.join(EXP, "EXP-34", "results", "mapping_city_model.csv"))
rf = mc[mc.model == "rf"]; piv = rf.pivot_table(index="city", columns="scenario", values="dropout_pct").round(1).reset_index()
piv.to_csv(os.path.join(OUT, "ED_Table30_exp34_mapping_cities.csv"), index=False, lineterminator="\n")
ms.to_csv(os.path.join(OUT, "ED_Table30_exp34_mapping_summary.csv"), index=False, lineterminator="\n")
L = ["# Extended Data Table 30 | EXP-34: facility-to-grid mapping scenarios (OpenStreetMap industrial and facility sites)", "",
     "Each scenario maps a facility's record to grid cells through a kernel (point = containing cell; buffers 1, 2, 5 km; population- or built-up-weighted diffusion with lambda = 2 km, cut-off 15 km; uniform random mapping as null). A falsifier targets facilities whose kernel mass on vulnerable cells is high; each sampled facility poisons one cell drawn from its kernel until m = round(0.10 n) distinct cells are poisoned or the process stalls. Rate 10%, delta 2.0 C, out-of-fold, 30 draws; main scenario = 2-km buffer. Facilities: OpenStreetMap via Overpass API, 196-4,279 sites per city, retrieved 25 December 2026.", "",
     "**A. Scenario summary**", "", md_table(ms), "",
     "**B. Directional dropout (%) by city and scenario, random forest**", "", md_table(piv), ""]
open(os.path.join(OUT, "ED_Table30_exp34_mapping.md"), "w", encoding="utf-8").write("\n".join(L))

# ---------- ED 31 ----------
ek = pd.read_csv(os.path.join(EXP, "EXP-36", "results", "equity_k_overall.csv")); qs = pd.read_csv(os.path.join(EXP, "EXP-36", "results", "quintile_summary.csv"))
ek.to_csv(os.path.join(OUT, "ED_Table31_exp36_equity.csv"), index=False, lineterminator="\n"); qs.to_csv(os.path.join(OUT, "ED_Table31_exp36_quintiles.csv"), index=False, lineterminator="\n")
L = ["# Extended Data Table 31 | EXP-36: multi-dimensional equity outcomes (predicted heat in kelvin; population-weighted)", "",
     "Inequality indices on predicted heat (out-of-fold predicted LST + 273.15, kelvin) across cells weighted by cell population: Gini, Theil T with between/within decomposition by vulnerable status, Atkinson (eps = 0.5 and 1). 13 cities x 3 model classes = 39 configurations, 30 draws, rate 10%, delta 2.0 C. `chg_dir` = directional minus clean; `diff_dir_rnd` = change under directional minus change under random.", "",
     "**A. Inequality indices**", "", md_table(ek.round(6)), "",
     "**B. Population-weighted mean predicted-heat change (C) by population-density quintile (quintile 1 = lowest cell population, 5 = highest; means over cities, model classes and draws)**", "", md_table(qs.round(4)), ""]
open(os.path.join(OUT, "ED_Table31_exp36_equity.md"), "w", encoding="utf-8").write("\n".join(L))

# ---------- ED 32 ----------
det = pd.read_csv(os.path.join(EXP, "EXP-35", "results", "detection_overall.csv")); detc = pd.read_csv(os.path.join(EXP, "EXP-35", "results", "detection_summary.csv"))
ovr = pd.read_csv(os.path.join(EXP, "EXP-35", "results", "repair_overall.csv")); rs = pd.read_csv(os.path.join(EXP, "EXP-35", "results", "repair_summary.csv"))
detc[detc.model == "rf"].round(3).to_csv(os.path.join(OUT, "ED_Table32_exp35_detection_cities.csv"), index=False, lineterminator="\n"); ovr.round(2).to_csv(os.path.join(OUT, "ED_Table32_exp35_repair_overall.csv"), index=False, lineterminator="\n")
L = ["# Extended Data Table 32 | EXP-35: detection, repair and recovery (out-of-fold; rate 10%, delta 2.0 C, 30 draws)", "",
     "Detection: residual-risk score (-residual from out-of-fold predictions); audit top 10% of cells; re-measurement noise sigma 0.5 C; flagged if reported < re-measured - 1.5 C. Repair arms refit out-of-fold: none (contaminated baseline); drop flagged; correct flagged to the re-measured value; down-weight flagged (0.2: flagged weight 0.1); trimmed retraining without audit (drop the 10% most negative training residuals, refit). Recovery = 1 - dropout_arm / dropout_none (%). Huber arm for gradient boosting and ridge only.", "",
     "**A. Detection overall (by model class)**", "", md_table(det), "",
     "**B. Detection by city (random forest)**", "", md_table(detc[detc.model == "rf"].round(3)), "",
     "**C. Repair overall**", "", md_table(ovr), ""]
open(os.path.join(OUT, "ED_Table32_exp35_repair.md"), "w", encoding="utf-8").write("\n".join(L))

# ---------- ED 33 ----------
al = pd.read_csv(os.path.join(EXP, "EXP-30", "results", "allocation_summary.csv")); ln = os.path.join(EXP, "EXP-30", "results", "link_audit_repair.csv")
L = ["# Extended Data Table 33 | EXP-30: cross-city audit budget allocation (13 cities; 13,851 records; 30 draws)", "",
     "Per-city detection curves from residual-risk audit (random audit as comparator) at rate 10%, delta 2.0 C; audit capacity K = F x 13,851 records allocated by rule: equal shares; risk-weighted (proportional to records); equity-weighted (proportional to population in vulnerable cells); combined (geometric mean of risk and equity weights). Objectives: detected poisoned records, detected vulnerable population (share of the vulnerable-cell population), recovered misallocated funds (budget shift per 10,000 x programme budget of 10,000 per priority cell x TPR). Costs of 50, 200 and 500 RMB per audited record are assumptions, not observed audit fees; net = recovered funds - audit cost.", ""]
for strat, lab in (("residual", "A. Residual-risk audit"), ("random", "B. Random audit (comparator)")):
    sub = al[al.strategy == strat].copy()
    cols = ["rule", "F_total", "K_total", "detected_mean", "detected_lo", "detected_hi", "detected_pop_share_mean", "recovered_funds_mean", "recovered_funds_lo", "recovered_funds_hi", "mean_tpr", "audit_cost_rmb_50", "net_rmb_50", "audit_cost_rmb_200", "net_rmb_200", "audit_cost_rmb_500", "net_rmb_500"]
    sub[cols].round(2).to_csv(os.path.join(OUT, "ED_Table33_exp30_%s.csv" % strat), index=False, lineterminator="\n")
    L += ["**%s**" % lab, "", md_table(sub[cols].round(1)), ""]
if os.path.exists(ln):
    lk = pd.read_csv(ln); lk.to_csv(os.path.join(OUT, "ED_Table33_exp30_link_repair.csv"), index=False, lineterminator="\n")
    cols = ["arm", "label", "needs_audit", "dropout_mean_pct", "recovery_mean_pct", "recovery_median_pct", "cities_recovery_gt_50", "mean_audit_cost_rmb_50", "mean_audit_cost_rmb_200", "mean_audit_cost_rmb_500", "recovery_pct_per_10k_rmb_200"]
    L += ["**C. Linking audit to repair (EXP-35, random forest, 13 cities; audit fraction 10%)**", "", md_table(lk[cols].round(2)), ""]
open(os.path.join(OUT, "ED_Table33_exp30_budget.md"), "w", encoding="utf-8").write("\n".join(L))
print("wrote ED tables 28-33 to", OUT)
