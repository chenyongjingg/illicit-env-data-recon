# -*- coding: utf-8 -*-
import os, json, csv, shutil
import pandas as pd
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
ED = os.path.join(ROOT, "manuscript_ns", "extended_data"); os.makedirs(ED, exist_ok=True)
def md_table(df, cols=None, floatfmt="%.3g"):
    cols = cols or list(df.columns)
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        row = []
        for c in cols:
            v = r[c]
            if isinstance(v, float): row.append(floatfmt % v)
            else: row.append(str(v).replace("|", "/"))
        out.append("| " + " | ".join(row) + " |")
    return "\n".join(out)

# ED1 prices
L = ["# Extended Data Table 1 | Layered prices: unit prices, amounts and layers", "",
     "## A. Unit-price points (base 4 + expansion 6), with layer", "",
     md_table(pd.read_csv(os.path.join(ROOT, "experiments/EXP-4/results/unit_price_points_expanded.csv"))), "",
     "## B. Base unit points by layer (recomputed with denominators)", "",
     md_table(pd.read_csv(os.path.join(ROOT, "data/price_layers_unit.csv"))), "",
     "## C. All curated amounts with layer assignment", "",
     md_table(pd.read_csv(os.path.join(ROOT, "data/price_layers.csv")), ["record_id","asset_type","category_original","layer","amount_low","amount_high","unit","raw_text","note"]), ""]
open(os.path.join(ED, "ED_Table1_prices.md"), "w", encoding="utf-8").write("\n".join(L))
shutil.copy(os.path.join(ROOT, "data/price_layers.csv"), os.path.join(ED, "ED_Table1_prices_layers.csv"))
shutil.copy(os.path.join(ROOT, "data/price_layers_unit.csv"), os.path.join(ED, "ED_Table1_unit_prices_by_layer.csv"))

# ED2 queries
qs = [json.loads(l) for l in open(os.path.join(ROOT, "03_screening", "queries.jsonl"), encoding="utf-8") if l.strip()]
L = ["# Extended Data Table 2 | Search queries (base corpus, 2026-12-24)", "",
     "Ahmia public index (15 queries): shapefile; GIS data; satellite imagery; remote sensing; location data; phone location; geolocation data; NDVI; land cover; population data; mobility data; drone imagery; LiDAR; environmental data; maps.", "",
     "| Engine | Channel | Query | Hits | Time |", "|---|---|---|---|---|"]
for q in qs:
    if q.get("engine") == "ahmia": continue
    L.append("| %s | %s | `%s` | %s | %s |" % (q["engine"], q["source"], q["query"].replace("|", "/"), q["n_hits"], q["ts"]))
open(os.path.join(ED, "ED_Table2_search_queries.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

# ED3 negative channels
shutil.copy(os.path.join(ROOT, "analysis", "negative_result.md"), os.path.join(ED, "ED_Table3_negative_channels.md"))

# ED4 records: base + expansion
L = ["# Extended Data Table 4 | Coded records (40 base records + 10 expansion entries)", "", "## Base records", ""]
R = pd.read_csv(os.path.join(ROOT, "data", "analysis", "prices.csv"))  # placeholder to ensure existence
recs = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]
rows = []
for r in recs:
    m = r["framework_mechanism_evidence"]
    rows.append(dict(record_id=r["record_id"], source_type=r["source_type"], asset_type=r["asset_type"], role=r["transaction_role"],
                     tier=r["chain_tier"], env_link=r["evidence_of_environmental_link"], cross_validation=r["cross_validation_status"],
                     price_or_quantity=r["price_or_quantity"], structural=m["structural"], learning=m["learning"], demand=m["demand"],
                     institutional=m["institutional"], sentence_outcome=r["sentence_outcome"], prosecution_year=r["prosecution_year"]))
L.append(md_table(pd.DataFrame(rows)))
L += ["", "## Expansion entries", ""]
exp = pd.read_csv(os.path.join(ROOT, "data", "expansion_records.csv"))
L.append(md_table(exp, ["exp_id","source_type","title","asset_type","volume","amount_rmb","amount_layer","quote_verified","note"]))
open(os.path.join(ED, "ED_Table4_records.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
shutil.copy(os.path.join(ROOT, "data", "expansion_records.csv"), os.path.join(ED, "ED_Table4_expansion_records.csv"))

# ED5 EXP-1 summary
s1 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-1/results/summary_by_config.csv"))
p1 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-1/results/paired_contrasts.csv"))
L = ["# Extended Data Table 5 | EXP-1 and EXP-2: contamination experiment results", "",
     "## A. Summary by configuration (30 draws each): mean and 95% CI", "",
     md_table(s1, ["city","model","arm","rate_pct","n_draws","dropout_pct_mean","dropout_pct_lo","dropout_pct_hi","jaccard_mean","spearman_rho_mean","bias_vulnerable_c_mean","budget_shift_per_10k_mean","vuln_pop_dropped_per_100k_mean","vuln_pop_dropped_per_100k_lo","vuln_pop_dropped_per_100k_hi"], floatfmt="%.2f"), "",
     "## B. Paired contrasts (directional minus comparator), 10% contamination subset", "",
     md_table(p1[(p1.rate_pct == 10.0) & (p1.metric.isin(["dropout_pct","budget_shift_per_10k","vuln_pop_dropped_per_100k"]))],
              ["city","model","rate_pct","comparison","metric","mean_directional","mean_other","contrast_mean","contrast_lo","contrast_hi","wilcoxon_p"], floatfmt="%.3g"), ""]
open(os.path.join(ED, "ED_Table5_exp1_summary.md"), "w", encoding="utf-8").write("\n".join(L))
shutil.copy(os.path.join(ROOT, "experiments/EXP-1/results/summary_by_config.csv"), os.path.join(ED, "ED_Table5_exp1_summary_by_config.csv"))
shutil.copy(os.path.join(ROOT, "experiments/EXP-1/results/paired_contrasts.csv"), os.path.join(ED, "ED_Table5_exp1_paired_contrasts.csv"))
shutil.copy(os.path.join(ROOT, "experiments/EXP-2/results/exp2_summary_by_config.csv"), os.path.join(ED, "ED_Table5_exp2_summary_by_config.csv"))

# ED6 EXP-8 (audit strategies + 3-city residual AUC)
a8 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-8/results/summary.csv"))
r8 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-8/results/residual_summary_3city.csv"))
L = ["# Extended Data Table 6 | EXP-8: detection and risk-based audit (Nanjing, Beijing, Shanghai; 30 draws each, 10% contamination)", "",
     "## A. Audit strategies at equal coverage (directional arm): detection rate (TPR), PPV and audits per poisoned cell caught", "",
     md_table(a8[a8.arm == "directional"], ["strategy","audit_frac","TPR","FPR_per_audit","PPV","audits_per_caught"], floatfmt="%.3f"), "",
     "## B. Random contamination arm (same strategies)", "",
     md_table(a8[a8.arm == "random"], ["strategy","audit_frac","TPR","PPV","audits_per_caught"], floatfmt="%.3f"), "",
     "## C. Residual screen: ROC AUC for identifying poisoned cells (3 cities, 5-fold CV RF residuals)", "",
     md_table(r8, ["arm","rate_pct","auc_mean","auc_lo","auc_hi","tpr5","tpr10"], floatfmt="%.3f"), ""]
open(os.path.join(ED, "ED_Table6_exp8_detection.md"), "w", encoding="utf-8").write("\n".join(L))
shutil.copy(os.path.join(ROOT, "experiments/EXP-8/results/summary.csv"), os.path.join(ED, "ED_Table6_exp8_audit_summary.csv"))
shutil.copy(os.path.join(ROOT, "experiments/EXP-8/results/residual_summary_3city.csv"), os.path.join(ED, "ED_Table6_exp8_residual_auc.csv"))
shutil.copy(os.path.join(ROOT, "experiments/EXP-8/residual_run.log"), os.path.join(ED, "ED_Table6_exp8_residual_run.log"))

# ED7 international
shutil.copy(os.path.join(ROOT, "experiments/EXP-5/exp5_international.md"), os.path.join(ED, "ED_Table7_international_comparison.md"))

# ED8 reliability
rel = json.load(open(os.path.join(ROOT, "data/coding/reliability.json"), encoding="utf-8"))
rel1 = json.load(open(os.path.join(ROOT, "data/coding/reliability_round1.json"), encoding="utf-8"))
relp = pd.DataFrame({"field": [f["field"] for f in rel["fields"]], "round2_kappa": [f["kappa"] for f in rel["fields"]], "round2_agreement": [f["agreement"] for f in rel["fields"]],
                     "round2_disagree": [f["n_disagree"] for f in rel["fields"]], "round1_kappa": [f["kappa"] for f in rel1["fields"]], "round1_agreement": [f["agreement"] for f in rel1["fields"]]})
L = ["# Extended Data Table 8 | Coding reliability (LLM coders) and human double-coding status", "",
     md_table(relp, floatfmt="%.2f"), "",
     "- Agreement is Cohen's κ (linear-weighted for the four ordinal mechanism scores) between Coder A and Coder B (round 1) and Coder A and Coder B2 (round 2); exact agreement is shown for the two free-text fields (no κ).",
     "- Pre-specified gate: κ ≥ 0.75 on ≥80% of fields. Round 2: 3/10 fields (30%) — **not met**. Mechanism scores are reported as exploratory.",
     "- Human double-coding: protocol, frozen manual, coding sheet and κ script are in `human_coding/`; **not yet executed** (see `HUMAN_TASKS.md`). When human sheets exist, `python human_coding/kappa_human_llm.py coder1.csv coder2.csv` yields human–human and human–LLM κ.", ""]
open(os.path.join(ED, "ED_Table8_reliability.md"), "w", encoding="utf-8").write("\n".join(L))

# ED9 EXP-6 spatial
e6d = os.path.join(ROOT, "experiments/EXP-6/results")
if os.path.exists(os.path.join(e6d, "summary.csv")):
    s6 = pd.read_csv(os.path.join(e6d, "summary.csv")); c6 = pd.read_csv(os.path.join(e6d, "contrasts_bh.csv")); m6 = json.load(open(os.path.join(e6d, "moran.json")))
    L = ["# Extended Data Table 9 | EXP-6: spatial robustness (10% contamination, 30 draws)", "",
         "## A. Spatial autocorrelation (kNN k=6 weights; 999 permutations)", "",
         md_table(pd.DataFrame(m6)), "",
         "## B. Dropout by scheme, model and arm (cross-city pools)", "", md_table(s6, floatfmt="%.2f"), "",
         "## C. Paired directional-minus-random contrasts (dropout) with Benjamini-Hochberg q", "",
         md_table(c6[c6.metric == "dropout_pct"], ["scheme","model","city","mean_dir","mean_rnd","contrast","boot_lo","boot_hi","wilcoxon_p","bh_q"], floatfmt="%.3g"), ""]
    open(os.path.join(ED, "ED_Table9_exp6_spatial.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(e6d, "summary.csv"), os.path.join(ED, "ED_Table9_exp6_summary.csv"))
    shutil.copy(os.path.join(e6d, "contrasts_bh.csv"), os.path.join(ED, "ED_Table9_exp6_contrasts.csv"))
# ED10 EXP-10
e10p = os.path.join(ROOT, "experiments/EXP-10/results/summary.csv")
if os.path.exists(e10p):
    s10 = pd.read_csv(e10p)
    L = ["# Extended Data Table 10 | EXP-10: allocation-rule sensitivity (rate 10%, delta 2 C, 30 draws)", "", md_table(s10, floatfmt="%.2f"), ""]
    open(os.path.join(ED, "ED_Table10_exp10_allocation.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(e10p, os.path.join(ED, "ED_Table10_exp10_summary.csv"))
# ED11 EXP-7
h7p = os.path.join(ROOT, "experiments/EXP-7/results/summary_heatmap.csv")
if os.path.exists(h7p):
    h7 = pd.read_csv(h7p); c7 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-7/results/contrasts_bh.csv"))
    L = ["# Extended Data Table 11 | EXP-7: full parameter sensitivity (delta 0.5-3.0 C x rate 1-20%, 3 cities x 3 models x 30 draws)", "",
         "## A. Heat-map cells: mean dropout by arm, delta and rate (pooled over cities and models)", "",
         md_table(h7[(h7.metric == "dropout_pct")], ["arm","delta","rate_pct","n","mean","boot_lo","boot_hi"], floatfmt="%.2f"), "",
         "## B. Paired contrasts (directional minus random) with BH q (first 60 rows)", "",
         md_table(c7[c7.metric == "dropout_pct"].head(60), ["city","model","delta","rate_pct","mean_dir","mean_rnd","contrast","boot_lo","boot_hi","wilcoxon_p","bh_q"], floatfmt="%.3g"), "",
         "Full table: `ED_Table11_exp7_contrasts.csv`."]
    open(os.path.join(ED, "ED_Table11_exp7_sensitivity.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(h7p, os.path.join(ED, "ED_Table11_exp7_heatmap.csv"))
    shutil.copy(os.path.join(ROOT, "experiments/EXP-7/results/contrasts_bh.csv"), os.path.join(ED, "ED_Table11_exp7_contrasts.csv"))
# ED12 EXP-9
e9p = os.path.join(ROOT, "experiments/EXP-9/results/summary.csv")
if os.path.exists(e9p):
    s9 = pd.read_csv(e9p)
    L = ["# Extended Data Table 12 | EXP-9: imperfect targeting and covariate contamination (rate 10%, delta 2 C, 30 draws)", "", md_table(s9, floatfmt="%.2f"), ""]
    open(os.path.join(ED, "ED_Table12_exp9_targeting.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(e9p, os.path.join(ED, "ED_Table12_exp9_summary.csv"))
# ED13 EXP-12
e12p = os.path.join(ROOT, "experiments/EXP-12/results/cross_coder_kappa.csv")
if os.path.exists(e12p):
    s12 = pd.read_csv(e12p)
    L = ["# Extended Data Table 13 | EXP-12: LLM-coding robustness across four prompt variants (same model family)", "",
         md_table(s12, floatfmt="%.3f"), "",
         "Pairwise Cohen's kappa (linear-weighted for the four ordinal mechanism scores); Fleiss' kappa across four raters; mean modal agreement. Human double coding not yet executed (`human_coding/`). Cross-family replication not performed (no external API access)."]
    open(os.path.join(ED, "ED_Table13_exp12_robustness.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(e12p, os.path.join(ED, "ED_Table13_exp12_cross_coder_kappa.csv"))


# ---------------- Round 3: ED Tables 14-20 ----------------
def _md(df, cols=None, fm="%.3g"):
    try: return md_table(df, cols, floatfmt=fm)
    except Exception: return "(table unavailable)"
r3 = os.path.join(ROOT, "experiments")
# ED14 EXP-14
p14 = os.path.join(r3, "EXP-14/results/detection_summary.csv")
if os.path.exists(p14):
    sm = pd.read_csv(os.path.join(r3, "EXP-14/results/summary_marginal.csv"))
    cd = pd.read_csv(os.path.join(r3, "EXP-14/results/contrasts_dir_vs_rnd.csv"))
    ci = pd.read_csv(os.path.join(r3, "EXP-14/results/contrasts_clustered_vs_independent.csv"))
    ds = pd.read_csv(p14); au = pd.read_csv(os.path.join(r3, "EXP-14/results/auc_summary.csv"))
    L = ["# Extended Data Table 14 | EXP-14: spatially clustered ('supplier service radius', 4 km) vs independent contamination", "",
         "## A. Dropout / budget by contamination mode, arm, delta and rate (pooled over cities and models; 30 draws)", "",
         _md(sm[sm.metric == "dropout_pct"], ["contamination","arm","delta","rate_pct","n","mean","boot_lo","boot_hi"], "%.2f"), "",
         "## B. Directional-minus-random contrasts at delta = 2 C, 10% contamination (bootstrap CI, BH q)", "",
         _md(cd[(cd.metric == "dropout_pct") & (cd.delta == 2.0) & (cd.rate_pct == 10.0)], ["contamination","city","model","mean_dir","mean_rnd","contrast","boot_lo","boot_hi","wilcoxon_p","bh_q"]), "",
         "## C. Clustered-minus-independent contrasts (directional arm, delta = 2 C, 10%)", "",
         _md(ci[(ci.metric == "dropout_pct") & (ci.delta == 2.0) & (ci.rate_pct == 10.0)], ["city","model","mean_clustered","mean_independent","contrast","boot_lo","boot_hi","wilcoxon_p"]), "",
         "## D. Detection strategies at 10% contamination by contamination mode (EXP-14b)", "",
         _md(ds[ds.audit_frac == 0.10], ["mode","strategy","TPR","PPV","audits_per_caught"], "%.3f"), "",
         "## E. Residual-screen ROC AUC by contamination mode", "", _md(au, ["mode","auc_mean","auc_lo","auc_hi"], "%.3f"), ""]
    open(os.path.join(ED, "ED_Table14_exp14_clustered.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(r3, "EXP-14/results/summary_marginal.csv"), os.path.join(ED, "ED_Table14_exp14_marginal.csv"))
    shutil.copy(os.path.join(r3, "EXP-14/results/contrasts_dir_vs_rnd.csv"), os.path.join(ED, "ED_Table14_exp14_contrasts.csv"))
# ED15 EXP-15
p15 = os.path.join(r3, "EXP-15/results/cost_benefit_summary.csv")
if os.path.exists(p15):
    cb = pd.read_csv(p15); opt = pd.read_csv(os.path.join(r3, "EXP-15/results/optimal_coverage.csv"))
    L = ["# Extended Data Table 15 | EXP-15: audit cost-recovery closed loop (explicit cost assumptions; not observed fees)", "",
         "## A. Coverage curves (selected: independent mode)", "",
         _md(cb[(cb["mode"] == "independent") & (cb.strategy.isin(["random","residual","combined"]))], ["strategy","audit_frac","cost_per_record","TPR","recovered_per_10k","audit_cost_per_10k","net_per_10k","recovered_per_10k_audit_budget","audit_cost_pct_of_budget"], "%.2f"), "",
         "## B. Optimal coverage (max net recovery) by mode, strategy and cost", "",
         _md(opt, ["mode","strategy","cost_per_record","audit_frac","TPR","recovered_per_10k","audit_cost_per_10k","net_per_10k","recovered_per_10k_audit_budget"], "%.2f"), "",
         "## C. Three-tier cost sensitivity at 10% coverage (independent mode; assumed costs, not observed fees) - the feasibility boundary", "",
         "Net recovery = recovered misallocation minus audit cost, per Y10,000 of programme budget. Positive only in the lower part of the assumed cost range; this is a set of scenarios under assumed costs, not an estimate of operating net benefit.", "",
         _md(cb[(cb["mode"] == "independent") & (cb.audit_frac == 0.10) & (cb.strategy.isin(["random","residual","combined"])) & (cb.cost_per_record.isin([50,200,500]))], ["strategy","cost_per_record","TPR","recovered_per_10k","audit_cost_per_10k","net_per_10k","recovered_per_10k_audit_budget"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table15_exp15_cost_recovery.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(p15, os.path.join(ED, "ED_Table15_exp15_cost_benefit.csv"))
# ED16 EXP-16
p16 = os.path.join(r3, "EXP-16/results/headline.json")
if os.path.exists(p16):
    h16 = json.load(open(p16, encoding="utf-8")); meta = pd.read_csv(os.path.join(r3, "EXP-16/results/meta_analysis_paired_contrasts.csv")); ties = pd.read_csv(os.path.join(r3, "EXP-16/results/tie_configs.csv"))
    dec = h16["variance_decomposition"]
    rows16 = []
    for o in ("dropout", "budget", "popdrop"):
        for fac in ("C(city)", "C(model)", "C(delta)", "C(rate_pct)", "Residual"):
            rows16.append(dict(outcome=o, factor=fac, eta2=dec[o][fac]["eta2"], SS=dec[o][fac]["SS"])); rows16.append(dict(outcome=o+"_R2", factor="model_R2", eta2=dec[o]["model_R2"], SS=""))
    L = ["# Extended Data Table 16 | EXP-16: variance decomposition and random-effects pooling of the EXP-7 grid (12,960 fits)", "",
         "## A. Type-II variance decomposition of configuration means (eta-squared; additive model)", "", _md(pd.DataFrame([r for r in rows16 if r["factor"] != "model_R2"]), ["outcome","factor","eta2","SS"], "%.3f"), "",
         "Model R2: dropout %.3f; budget %.3f; popdrop %.3f. Within-configuration draw variance share of total draw variance: %.3f." % (dec["dropout"]["model_R2"], dec["budget"]["model_R2"], dec["popdrop"]["model_R2"], dec["draw_variance_share_within_config"]), "",
         "## B. DerSimonian-Laird random-effects pooling of paired contrasts by delta and rate (k = 9 city x model units)", "",
         _md(meta, ["delta","rate_pct","k","pooled","se","ci_lo","ci_hi","tau2","I2","pi_lo","pi_hi","p_Q"], "%.2f"), "",
         "## C. Zero-event (tie) configurations: 15 of 216, all ridge, Beijing (13) and Nanjing (2)", "", _md(ties, ["city","model","delta","rate_pct","mean","std"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table16_exp16_decomposition.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(r3, "EXP-16/results/meta_analysis_paired_contrasts.csv"), os.path.join(ED, "ED_Table16_exp16_meta.csv"))
# ED17 EXP-21 OOF
p21 = os.path.join(r3, "EXP-21/results/draws.csv")
if os.path.exists(p21):
    d21 = pd.read_csv(p21)
    s21 = d21.groupby(["city","model","arm","rate_pct"]).agg(dropout_mean=("dropout_pct","mean"), dropout_sd=("dropout_pct","std"), budget_mean=("budget_shift_per_10k","mean"), popdrop_mean=("vuln_pop_dropped_per_100k","mean")).reset_index()
    L = ["# Extended Data Table 17 | EXP-21: out-of-fold (5-fold random CV) version of the primary design (200 trees; identical contamination index sets to EXP-1)", "", _md(s21, fm="%.2f"), ""]
    open(os.path.join(ED, "ED_Table17_exp21_oof.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(p21, os.path.join(ED, "ED_Table17_exp21_oof_draws.csv"))
# ED18 EXP-22
p22 = os.path.join(r3, "EXP-22/results/contrasts.csv")
if os.path.exists(p22):
    s22 = pd.read_csv(os.path.join(r3, "EXP-22/results/summary.csv")); c22 = pd.read_csv(p22)
    L = ["# Extended Data Table 18 | EXP-22: dose-matched controls (in-sample, 300 trees, delta = 2 C)", "",
         "## A. Summary by arm and rate", "", _md(s22, ["arm","rate_pct","metric","n","mean","boot_lo","boot_hi"], "%.2f"), "",
         "## B. Paired contrasts (directional minus control) at 10% contamination", "", _md(c22[(c22.rate_pct == 10) & (c22.metric == "dropout_pct")], ["city","model","control","mean_dir","mean_ctrl","contrast","boot_lo","boot_hi","wilcoxon_p","bh_q"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table18_exp22_dose_matched.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(p22, os.path.join(ED, "ED_Table18_exp22_contrasts.csv"))
# ED19 EXP-23
p23 = os.path.join(r3, "EXP-23/results/audit_strategy_paired.csv")
if os.path.exists(p23):
    al = pd.read_csv(os.path.join(r3, "EXP-23/results/allocation_exp1seeds_summary.csv")); ap = pd.read_csv(p23)
    L = ["# Extended Data Table 19 | EXP-23: reconciliation of allocation rules with EXP-1 draws, and paired audit-strategy comparisons", "",
         "## A. Allocation rules with EXP-1 contamination draws (delta = 2 C, 10% contamination; directional arm)", "", _md(al, ["top_frac","rule","budget_mean","budget_lo","budget_hi","popdrop","dropout"], "%.1f"), "",
         "## B. Paired audit-strategy contrasts vs random audit (same coverage; 90 city x draw units; bootstrap CI; sign-test p with BH q)", "",
         _md(ap, ["mode","audit_frac","strategy","n_units","mean_diff","ci_lo","ci_hi","frac_units_positive","sign_p","bh_q"], "%.3f"), ""]
    open(os.path.join(ED, "ED_Table19_exp23_reconciliation.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(p23, os.path.join(ED, "ED_Table19_exp23_audit_paired.csv"))
# ED20 EXP-18
p18 = os.path.join(r3, "EXP-18/results/headline.json")
if os.path.exists(p18):
    h18 = json.load(open(p18, encoding="utf-8")); cmp18 = pd.read_csv(os.path.join(r3, "EXP-18/results/second_snapshot_comparison.csv")); ex18 = pd.read_csv(os.path.join(r3, "EXP-18/results/extra_queries.csv"))
    L = ["# Extended Data Table 20 | EXP-18: second same-day snapshot of the public darknet index and channel checks", "",
         "## A. Baseline (first snapshot) vs second snapshot: match counts and top-10 item overlap (15 queries)", "", _md(cmp18, ["query","n_baseline","n_second","top10_overlap","top10_n"], "%.0f"), "",
         "Across the 15 queries, match counts were identical in %d of 15; mean top-10 overlap %.1f/10; %d queries had full top-10 overlap." % (h18["n_match_counts_identical"], h18["mean_top10_overlap"], h18["n_queries_full_top10_overlap"]), "",
         "## B. Additional query variants (English/Chinese/pinyin)", "", _md(ex18, ["query","n","n_relevant_in_top10","top1"], "%.0f"), "",
         "## C. Telegram public previews", "", _md(pd.DataFrame([dict(channel=k, **v) for k, v in h18["telegram"].items()])), ""]
    open(os.path.join(ED, "ED_Table20_exp18_second_snapshot.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(r3, "EXP-18/results/second_snapshot_comparison.csv"), os.path.join(ED, "ED_Table20_exp18_second_snapshot.csv"))

# ED21 interpretive field tabulation (exploratory; NOT used as evidence in the main results)
try:
    _R = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8")]
    import collections
    _role = collections.Counter(r["transaction_role"] for r in _R)
    _disputed = [r["record_id"] for r in _R if r.get("coding_audit", {}).get("disputed_fields")]
    _exc = [x for x in _disputed if any(f == "transaction_role" for f in next(r for r in _R if r["record_id"] == x)["coding_audit"]["disputed_fields"])]
    _tier = collections.Counter(r["chain_tier"] for r in _R)
    _comp = [r for r in _R if r["asset_type"] == "environmental_monitoring" and r["source_type"] != "news"]
    _actor = collections.Counter(r["actors"]["type"] for r in _comp)
    _rows = []
    for k in ["supply", "demand", "brokerage", "full_chain"]:
        _n = _role.get(k, 0) - (1 if (k == "brokerage" and _exc) else 0)
        _rows.append(dict(group="Transaction role (base 40)", category=k, n=_n, note=("excludes one disputed record (RED-INT-002; 4 raw)" if k == "brokerage" else "")))
    for k in ["acquisition", "processing", "monetization"]:
        _rows.append(dict(group="Chain tier (base 40)", category=k, n=_tier.get(k, 0), note=""))
    for k, v in _actor.items():
        _rows.append(dict(group="Actor type (18 compliance cases among base 21 env-monitoring)", category=k, n=v, note=""))
    for k in ["structural", "learning", "demand", "institutional"]:
        c = collections.Counter(r["framework_mechanism_evidence"][k] for r in _R)
        _rows.append(dict(group="Mechanism score = 0 / 1 / 2 (base 40)", category=k, n="%d / %d / %d" % (c.get(0, 0), c.get(1, 0), c.get(2, 0)), note="low cross-codebook agreement; exploratory"))
    _t21 = pd.DataFrame(_rows); _t21.to_csv(os.path.join(ED, "ED_Table21_interpretive_fields.csv"), index=False)
    _k = pd.read_csv(os.path.join(ED, "ED_Table13_exp12_cross_coder_kappa.csv"))
    L = ["# Extended Data Table 21 | Interpretive (LLM-coded) labels: exploratory only — NOT used as evidence in the main results", "",
         "These fields are analyst classifications of the source-verbatim records (Tier 2 in `data/field_tiers.md`). They were produced by language-model coders in separate contexts with blind arbitration; disagreements remained on two record-fields (RED-INT-001 institutional mechanism; RED-INT-002 transaction role). They describe the corpus; they are not inputs to any price, simulation or audit result.", "",
         "## A. Tabulation", "", _md(_t21, ["group", "category", "n", "note"]), "",
         "## B. Cross-prompt-variant reliability (four prompt variants, same model family; EXP-12)", "",
         "Fields with Fleiss' κ ≥ 0.75: asset type (0.93), evidence of an environmental link (0.79), cross-validation status (0.88). All other fields, including transaction role, chain tier, actor type and the four mechanism scores, were below 0.75 and are reported as exploratory.", "",
         _md(_k, ["field", "fleiss_kappa", "mean_modal_agreement"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table21_interpretive_fields.md"), "w", encoding="utf-8").write("\n".join(L))
    print("ED21 written", len(_t21), "rows")
except Exception as e:
    print("ED21 skipped:", repr(e))

# ED22 archived acquisition-date sensitivity (Nanjing, Landsat 8; ScienceDB archive)
try:
    _ds = pd.read_csv(os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "date_summary.csv"))
    _cols = ["date", "scene", "scene_cloud_pct", "cells", "vulnerable", "dir_drop10", "rnd_drop10", "gap_10", "ratio_10"]
    L = ["# Extended Data Table 22 | Archived acquisition-date sensitivity: Nanjing on four Landsat 8 dates (10% contamination, delta = 2 C)", "",
         "Source: Science Data Bank archive `10.57760/sciencedb.01dcm`, `nanjing/results/date_summary.csv` (archived protocol; not re-run here). The third row is the archive's original main-scene run (2021-08-01); the three further dates change the scene, cloud cover and clean-decile composition but not the directional-minus-random asymmetry (gap 22.5-34.6 pp).", "",
         _md(_ds[_cols], _cols, "%.2f"), ""]
    open(os.path.join(ED, "ED_Table22_acquired_date_sensitivity.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "date_summary.csv"), os.path.join(ED, "ED_Table22_acquired_date_sensitivity.csv"))
    print("ED22 written", len(_ds), "rows")
except Exception as e:
    print("ED22 skipped:", repr(e))

# ED23 EXP-24 Landsat 9 cross-validation (Nanjing)
try:
    _cv = pd.read_csv(os.path.join(ROOT, "experiments", "EXP-24", "results", "cross_validation.csv"))
    _cols = ["scene", "scene_datetime", "cloud_cover_pct", "n_cells", "n_cells_cloud_le_010", "n_valid", "alignment_max_dx_m", "alignment_max_dy_m",
             "lst_pearson_r", "lst_spearman_rho", "lst_mean_diff_l9_minus_l8_c", "lst_sd_diff_c", "lst_mae_c", "ndvi_pearson_r", "l8_mean_lst_c", "l9_mean_lst_c"]
    L = ["# Extended Data Table 23 | EXP-24: Landsat 9 same-path, same-season cross-validation of the Nanjing 1-km grid", "",
         "Two Landsat 9 Collection 2 Level-2 scenes from the same WRS-2 path/row as the Landsat 8 Nanjing scene (120/038) were read from the Microsoft Planetary Computer STAC API, decoded and reprojected with the archive's rules (average resampling; ST_B10 DN x 0.00341802 + 149.0 - 273.15; SR DN x 2.75e-5 - 0.2; QA_PIXEL bits 0-4). Agreement is computed over the Nanjing cells kept by the same cloud rule (cloud fraction <= 0.10). The Landsat 8 reference scene is LC08_L2SP_120038_20210801_02_T1 (1 August 2021). The Landsat 9 dates are one year later; absolute level offsets therefore mix sensor and weather/season, whereas the cell-level spatial pattern is the quantity the simulations rank on.", "",
         _md(_cv[_cols], _cols, "%.3f"), ""]
    open(os.path.join(ED, "ED_Table23_exp24_landsat9_crosscheck.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(ROOT, "experiments", "EXP-24", "results", "cross_validation.csv"), os.path.join(ED, "ED_Table23_exp24_landsat9_crosscheck.csv"))
    print("ED23 written", len(_cv), "rows")
except Exception as e:
    print("ED23 skipped:", repr(e))
# ED24 EXP-19 majority-vote ensemble
try:
    _h19 = json.load(open(os.path.join(ROOT, "experiments", "EXP-19", "results", "headline.json"), encoding="utf-8"))
    _s19 = pd.read_csv(os.path.join(ROOT, "experiments", "EXP-19", "results", "summary.csv"))
    L = ["# Extended Data Table 24 | EXP-19: majority-vote ensemble clean-ranking sensitivity (in-sample EXP-1 protocol, 10% contamination, delta = 2 C, 30 draws)", "",
         "Reference list = cells in the top decile of predicted LST in at least two of three model classes (random forest, gradient boosting, ridge; 300 trees; seed 7); the same rule is applied to clean and contaminated fits; contamination index sets are identical to EXP-1 (det_seed key). Overall directional dropout %.1f%% (95%% CI %.1f-%.1f) vs random %.1f%% (%.1f-%.1f); contrast %.1f pp (%.1f-%.1f); positive in %d of %d city-draw units; in-sample." % (
             _h19["directional_dropout_mean"], _h19["directional_ci"][0], _h19["directional_ci"][1], _h19["random_dropout_mean"], _h19["random_ci"][0], _h19["random_ci"][1],
             _h19["contrast_mean_pp"], _h19["contrast_ci"][0], _h19["contrast_ci"][1], _h19["n_units_positive"], _h19["n_units"]), "",
         _md(_s19, ["city", "arm", "n_draws", "dropout_mean", "ci_lo", "ci_hi", "jaccard_mean"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table24_exp19_ensemble.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(ROOT, "experiments", "EXP-19", "results", "summary.csv"), os.path.join(ED, "ED_Table24_exp19_ensemble.csv"))
    print("ED24 written", len(_s19), "rows")
except Exception as e:
    print("ED24 skipped:", repr(e))

# ED25 EXP-26 out-of-fold dose-matched controls
try:
    _h26 = json.load(open(os.path.join(ROOT, "experiments", "EXP-26", "results", "headline.json"), encoding="utf-8"))["rate10"]
    _c26 = pd.read_csv(os.path.join(ROOT, "experiments", "EXP-26", "results", "contrasts.csv"))
    _g26 = pd.read_csv(os.path.join(ROOT, "experiments", "EXP-26", "results", "by_config.csv"))
    _t26 = pd.DataFrame([dict(arm=a, dropout_mean=_h26[a]["dropout"], budget_per_10k=_h26[a]["budget"], popdrop_per_100k=_h26[a]["popdrop"]) for a in ("directional", "nonvuln", "randsign", "random")])
    L = ["# Extended Data Table 25 | EXP-26: dose-matched controls under the out-of-fold protocol (EXP-21), 10% contamination, delta = 2 C, 30 draws, 200 trees", "",
         "Arms at the same target count m as the directional arm: nonvuln = m non-vulnerable cells lowered by delta; randsign = m vulnerable cells shifted +delta/-delta at random. Out-of-fold 5-fold random CV (training-fold labels only), contamination index sets identical to EXP-22; directional and random arms from EXP-21 (identical folds and seed key).", "",
         "## A. Arm means (mean over the nine city-model configurations)", "", _md(_t26, ["arm", "dropout_mean", "budget_per_10k", "popdrop_per_100k"], "%.2f"), "",
         "## B. Paired contrasts (directional minus control; mean over nine city-model configurations, percentile bootstrap CI over configurations)", "", _md(_c26, ["control", "metric", "contrast", "ci_lo", "ci_hi", "n_pos", "n_configs"], "%.2f"), "",
         "## C. By configuration", "", _md(_g26, ["arm", "city", "model", "dropout_mean", "budget_mean"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table25_exp26_oof_dose.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(ROOT, "experiments", "EXP-26", "results", "contrasts.csv"), os.path.join(ED, "ED_Table25_exp26_oof_dose_contrasts.csv"))
    print("ED25 written")
except Exception as e:
    print("ED25 skipped:", repr(e))
# ED26 EXP-25 large blocks + buffers
try:
    _h25 = json.load(open(os.path.join(ROOT, "experiments", "EXP-25", "results", "headline.json"), encoding="utf-8"))
    _s25 = pd.read_csv(os.path.join(ROOT, "experiments", "EXP-25", "results", "summary.csv"))
    _d25 = _s25[_s25.metric == "dropout_pct"][["variant", "block_km", "buffer_km", "dir_mean", "rnd_mean", "contrast", "ci_lo", "ci_hi", "n_pos", "n_configs"]]
    _v25 = pd.DataFrame([dict(variant=k, block_km=v["block_km"], buffer_km=v["buffer_km"], n_blocks_mean=round(v["n_blocks_mean"], 1), n_train_mean=round(v["n_train_mean"], 0), n_vuln_top_mean=round(v["n_vuln_clean_mean"], 1)) for k, v in _h25["variants"].items()])
    L = ["# Extended Data Table 26 | EXP-25: larger spatial blocks (10, 20 km) and training-test buffers (2.5-5 km); 10% contamination, delta = 2 C, 30 draws, 200-300 trees, 3 cities x 3 models", "",
         "Spatial-block folds are assigned to blocks by the EXP-6 hash rule; the buffer excludes training cells whose centroid lies within buffer_km of any test-fold cell. Contrast = directional minus random dropout, mean over the nine city-model configurations; CI = percentile bootstrap over configurations. b5 (5 km, no buffer) reproduces the EXP-6 spatial-block arm: %s." % json.dumps(_h25.get("b5_vs_exp6", {})), "",
         "## A. Directional vs random dropout by variant", "", _md(_d25, ["variant", "block_km", "buffer_km", "dir_mean", "rnd_mean", "contrast", "ci_lo", "ci_hi", "n_pos", "n_configs"], "%.2f"), "",
         "## B. Fold geometry by variant", "", _md(_v25, ["variant", "block_km", "buffer_km", "n_blocks_mean", "n_train_mean", "n_vuln_top_mean"], "%.1f"), "",
         "## C. All metrics", "", _md(_s25, ["variant", "block_km", "buffer_km", "metric", "dir_mean", "rnd_mean", "contrast", "ci_lo", "ci_hi", "n_pos", "n_configs"], "%.2f"), ""]
    open(os.path.join(ED, "ED_Table26_exp25_blocks.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(ROOT, "experiments", "EXP-25", "results", "summary.csv"), os.path.join(ED, "ED_Table26_exp25_blocks_summary.csv"))
    print("ED26 written")
except Exception as e:
    print("ED26 skipped:", repr(e))
# ED27 EXP-27 validation-fold contamination
try:
    _h27 = json.load(open(os.path.join(ROOT, "experiments", "EXP-27", "results", "headline.json"), encoding="utf-8"))
    _s27 = pd.read_csv(os.path.join(ROOT, "experiments", "EXP-27", "results", "summary.csv"))
    _t27 = pd.DataFrame([dict(arm=a, **{k: v for k, v in _h27["rate10"][a].items() if k not in ("dropout_label_ci", "dropout_full_ci", "budget_label_ci", "budget_full_ci")}) for a in ("directional", "random")])
    L = ["# Extended Data Table 27 | EXP-27: validation-fold label contamination (exploratory; 5-fold random CV, 200 trees, 10% rate, delta = 2 C, 30 draws)", "",
         "Contamination acts on the labels of the validation fold only (training folds and clean reference predictions unchanged). delta_rmse = mean over models of (RMSE on contaminated validation labels - RMSE on clean validation labels); sel_changed_frac = share of city-draw units in which the model selected by validation RMSE changes; regret = clean-RMSE increase of the contaminated-selected model; dropout_label = top-decile dropout after refitting the clean-selected model on corrupted labels; dropout_full = after also switching to the contaminated-selected model. Bootstrap CIs over city-draw units (90).", "",
         "## A. Summary by arm", "", _md(_t27, list(_t27.columns), "%.3f"), ""]
    for a in ("directional", "random"):
        _t27b = pd.DataFrame([dict(arm=a, dropout_label_ci=str(_h27["rate10"][a]["dropout_label_ci"]), dropout_full_ci=str(_h27["rate10"][a]["dropout_full_ci"]), budget_label_ci=str(_h27["rate10"][a]["budget_label_ci"]), budget_full_ci=str(_h27["rate10"][a]["budget_full_ci"]))])
        L += ["## B%d. Interval detail (%s)" % (1 if a == "directional" else 2, a), "", _md(_t27b), ""]
    L += ["## C. By city", "", _md(_s27, ["arm", "city", "n", "sel_changed_frac", "regret_clean_rmse", "delta_rmse_mean", "dropout_label_pct", "dropout_full_pct", "budget_full_per_10k"], "%.3f"), ""]
    open(os.path.join(ED, "ED_Table27_exp27_valcontam.md"), "w", encoding="utf-8").write("\n".join(L))
    shutil.copy(os.path.join(ROOT, "experiments", "EXP-27", "results", "summary.csv"), os.path.join(ED, "ED_Table27_exp27_summary.csv"))
    print("ED27 written")
except Exception as e:
    print("ED27 skipped:", repr(e))

print("ED tables written:", len(os.listdir(ED)), "files")
