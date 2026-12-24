# -*- coding: utf-8 -*-
"""Build the Nature Sustainability manuscript from templates + experiment outputs + verified bibliography."""
import os, re, json, sys
import numpy as np, pandas as pd
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
NS = os.path.join(ROOT, "manuscript_ns")
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import importlib.util
spec = importlib.util.spec_from_file_location("v2b", os.path.join(ROOT, "pipeline", "manuscript_v2_build.py"))
v2b = importlib.util.module_from_spec(spec); spec.loader.exec_module(v2b)
BIB = dict(v2b.BIB)
BIB.update({
 "yu2023": "Yu, R., Zhang, D., Zhang, X. & Huang, X. Machine learning for data verification in emissions trading system. <i>Resour. Conserv. Recycl.</i> <b>199</b>, 107239 (2023). https://doi.org/10.1016/j.resconrec.2023.107239",
 "chichifoi2025": "Chichifoi, K., Merizzi, F. & Colajanni, M. Evaluating adversarial attacks on federated learning for temperature forecasting. Preprint at https://arxiv.org/abs/2512.13207 (2025).",
 "zhang2022": "Zhang, Y. & Liu, P. Common-agency relations and regulatory governance failure: evidence from enterprise-commissioned third-party testing. <i>J. Public Adm.</i> (公共行政评论) <b>15</b>, 69–88 (2022) (in Chinese). https://jpa.sysu.edu.cn/docs/20220225101415962828.pdf",
 "qu2026": "Qu, S. et al. Integrating machine learning-based variable selection into heat vulnerability index design. <i>Environ. Res. Health</i> <b>4</b>, 035023 (2026). https://doi.org/10.1088/2752-5309/ae9633",
 "sun2026": "Sun, Y., Chen, X., Zhao, Q., Xie, J. & Liu, Z. Toward sustainable and equitable heat mitigation: interpretable machine learning for urban heat governance in Houston. <i>Sustainability</i> <b>18</b>, 4772 (2026). https://doi.org/10.3390/su18104772",
 "chung2024": "Chung, H. C., Li, W. & Loh, C. Professionalism: bridging the missing link between environmental MRV and carbon neutrality. <i>Data Policy</i> <b>6</b>, e40 (2024). https://doi.org/10.1017/dap.2024.31",
 "tang2018": "Tang, R. et al. Key challenges for the establishment of the monitoring, reporting and verification (MRV) system in China’s national carbon emissions trading market. <i>Clim. Policy</i> <b>18</b>, 106–121 (2018). https://doi.org/10.1080/14693062.2018.1454882",
 "gilardi2023": "Gilardi, F., Alizadeh, M. & Kubli, M. ChatGPT outperforms crowd workers for text-annotation tasks. <i>Proc. Natl Acad. Sci. USA</i> <b>120</b>, e2305016120 (2023). https://doi.org/10.1073/pnas.2305016120",
 "ziems2024": "Ziems, C. et al. Can large language models transform computational social science? <i>Comput. Linguist.</i> <b>50</b>, 237–291 (2024). https://doi.org/10.1162/coli_a_00502",
 "duflo2013": "Duflo, E., Greenstone, M., Pande, R. & Ryan, N. Truth-telling by third-party auditors and the response of polluting firms: experimental evidence from India. <i>Q. J. Econ.</i> <b>128</b>, 1499–1545 (2013). https://doi.org/10.1093/qje/qjt024",
 "greenstone2022": "Greenstone, M., He, G., Jia, R. & Liu, T. Can technology solve the principal–agent problem? Evidence from China’s war on air pollution. <i>Am. Econ. Rev. Insights</i> <b>4</b>, 54–70 (2022). https://doi.org/10.1257/aeri.20200373",
 "eriksen2021": "Eriksen, S. et al. Adaptation interventions and their effect on vulnerability in developing countries: help, hindrance or irrelevance? <i>World Dev.</i> <b>141</b>, 105383 (2021). https://doi.org/10.1016/j.worlddev.2020.105383",
 "niu2020": "Niu, X., Wang, X., Gao, J. & Wang, X. Has third-party monitoring improved environmental data quality? An analysis of air pollution data in China. <i>J. Environ. Manage.</i> <b>253</b>, 109698 (2020). https://doi.org/10.1016/j.jenvman.2019.109698",
 "zhaoL2021": "Zhao, L., Hong, M. & Wang, X. Has third-party monitoring improved water pollution data quality? Evidence from national surface water assessment sections in China. <i>Water</i> <b>13</b>, 2917 (2021). https://doi.org/10.3390/w13202917",
 "wangma2024": "Wang, C. & Ma, L. Third-party monitoring and environmental data manipulation: the case of air quality control in Chinese cities. In <i>Handbook on Climate Change and Environmental Governance in China</i> 345–359 (Edward Elgar, 2024). https://doi.org/10.4337/9781035316359.00030",
 "liu2016": "Liu, J., Li, W. & Li, J. Quality screening for air quality monitoring data in China. <i>Environ. Pollut.</i> <b>216</b>, 720–723 (2016). https://doi.org/10.1016/j.envpol.2016.06.037",
 "wang2023": "Wang, Y., Sun, Y. & Miao, Y. Management of enterprise carbon emissions data falsification considering government regulation and media monitoring. <i>Front. Environ. Sci.</i> <b>11</b>, 1302089 (2023). https://doi.org/10.3389/fenvs.2023.1302089",
 "zaveri2026": "Zaveri, V. & Maiya, A. S. Towards a better characterization of adversarial attacks in geospatial imagery. <i>Remote Sens.</i> <b>18</b>, 2041 (2026). https://doi.org/10.3390/rs18122041",
 "hebei2025": "Department of Ecology and Environment of Hebei Province. <i>2025 Hebei Province typical ecological and environmental enforcement cases on third-party environmental service institutions</i> (1 July 2025). https://hbepb.hebei.gov.cn/hbhjt/wap/jhyw/101746236014584.html",
 "mee2022batch4": "Ministry of Ecology and Environment of the People’s Republic of China. <i>The 4th batch of typical ecological and environmental enforcement cases (automatic monitoring)</i> (9 June 2022). https://www.mee.gov.cn/ywgz/sthjzf/zfzdyxzcf/202206/t20220609_985021.shtml",
 "mee2023batch12": "Ministry of Ecology and Environment of the People’s Republic of China. <i>The 12th batch of typical ecological and environmental enforcement cases (automatic monitoring)</i> (15 February 2023). https://www.mee.gov.cn/ywgz/sthjzf/zfzdyxzcf/202302/t20230215_1016454.shtml",
 "epa_cummins": "U.S. Environmental Protection Agency. <i>United States and California announce diesel engine manufacturer Cummins Inc. agrees to pay a record $1.675 billion civil penalty in vehicle test cheating settlement</i>. EPA News Release (9 January 2024). https://www.epa.gov/newsreleases/united-states-and-california-announce-diesel-engine-manufacturer-cummins-inc-agrees",
 "mee2023batch13": "Ministry of Ecology and Environment of the People’s Republic of China. <i>The 13th batch of typical ecological and environmental enforcement cases (third-party environmental service institutions)</i> (28 February 2023). https://www.mee.gov.cn/ywgz/sthjzf/zfzdyxzcf/202302/t20230228_1017738.shtml",
 "mee2024batch20": "Ministry of Ecology and Environment of the People’s Republic of China. <i>The 20th batch of typical ecological and environmental enforcement cases (motor-vehicle emission testing institutions)</i> (30 October 2024). https://www.mee.gov.cn/ywgz/sthjzf/zfzdyxzcf/202410/t20241030_1090377.shtml",
 "mee2024fangchuang": "Ministry of Ecology and Environment of the People’s Republic of China. <i>Third-party institutions falsify monitoring data; nine people sentenced</i> (13 October 2024). https://www.mee.gov.cn/ywgz/sthjzf/zfzdyxzcf/202410/t20241013_1088969.shtml",
 "epa_vw": "U.S. Environmental Protection Agency. <i>Volkswagen agrees to plead guilty, pay $4.3 billion in criminal and civil penalties</i>. EPA News Release (11 January 2017). https://19january2017snapshot.epa.gov/newsreleases/volkswagen-agrees-plead-guilty-pay-43-billion-criminal-and-civil-penalties_.html",
 "bstger2025": "Bundesstrafgericht (Federal Criminal Court of Switzerland). <i>Judgment SK.2025.9</i> (2025). https://mcp.opencaselaw.ch/entscheid/bstger_SK.2025.9",
 "occrp2023": "Ljubas, Z. EU prosecutor probes greenhouse gas emissions fraud in Bulgaria. <i>OCCRP</i> (1 March 2023). https://www.occrp.org/en/news/eu-prosecutor-probes-greenhouse-gas-emissions-fraud-in-bulgaria",
 "irpi_ilva": "Cicculli, F. & Indiano, C. Ex-Ilva sotto inchiesta per manipolazione dei dati sulle emissioni di CO₂. <i>IRPI Media</i> (1 October 2025). https://irpimedia.irpi.eu/ilva-indagine-truffe-emissioni-co2/",
})

# ---- values from experiment outputs ----
d1 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-1/results/draws.csv"))
def pool(arm, rate, metric):
    g = d1[(d1["arm"] == arm) & (d1["rate_pct"] == rate)][metric]
    m = float(g.mean()); e = 1.96 * float(g.std(ddof=1)) / np.sqrt(len(g))
    return m, m - e, m + e
def f1(x): return "%.1f" % x
V = {}
for rate in (1.0, 5.0, 10.0, 20.0):
    for arm, tag in (("directional", "drop"), ("random", "rdrop"), ("threshold", "tdrop")):
        m, lo, hi = pool(arm, rate, "dropout_pct")
        V["%s%d" % (tag, int(rate))] = f1(m); V["%s%d_lo" % (tag, int(rate))] = f1(lo); V["%s%d_hi" % (tag, int(rate))] = f1(hi)
for arm, tag in (("directional", "budget"), ("random", "rbudget"), ("threshold", "tbudget")):
    for rate in (10.0, 20.0):
        m, lo, hi = pool(arm, rate, "budget_shift_per_10k"); V["%s%d" % (tag, int(rate))] = "{:,.0f}".format(m)
for arm, tag in (("directional", "popdrop"), ("random", "rpopdrop"), ("threshold", "tpopdrop")):
    for rate in (10.0, 20.0):
        m, lo, hi = pool(arm, rate, "vuln_pop_dropped_per_100k"); V["%s%d" % (tag, int(rate))] = "{:,.0f}".format(m)
# paired contrast directional - random at 10%
piv = d1[d1["rate_pct"] == 10.0].pivot_table(index=["city", "model", "draw"], columns="arm", values=["dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"])
diff = (piv[("dropout_pct", "directional")] - piv[("dropout_pct", "random")]).to_numpy()
from scipy.stats import wilcoxon
V["drdiff"] = f1(diff.mean()); V["drdiff_lo"] = f1(diff.mean() - 1.96 * diff.std(ddof=1) / np.sqrt(len(diff))); V["drdiff_hi"] = f1(diff.mean() + 1.96 * diff.std(ddof=1) / np.sqrt(len(diff)))
V["drp"] = "%.2g" % float(wilcoxon(diff).pvalue)
# per-config significance count
sig = 0; ncfg = 0
for (city, model), g in d1[d1["rate_pct"] == 10.0].groupby(["city", "model"]):
    p = g.pivot_table(index="draw", columns="arm", values="dropout_pct")
    ncfg += 1
    if wilcoxon(p["directional"] - p["random"]).pvalue < 0.05: sig += 1
V["n_configs_sig"] = str(sig)
V["n_configs"] = str(ncfg)
from scipy.stats import kruskal
g10 = d1[(d1["rate_pct"] == 10.0) & (d1["arm"] == "directional")]
Hc, pc = kruskal(*[g["dropout_pct"].to_numpy() for _, g in g10.groupby("city")])
Hm, pm = kruskal(*[g["dropout_pct"].to_numpy() for _, g in g10.groupby("model")])
V["het_city_H"] = "%.1f" % Hc; V["het_city_p"] = "%.2g" % pc; V["het_model_H"] = "%.1f" % Hm; V["het_model_p"] = "%.2g" % pm
V["rho_clean"] = "%.2f" % d1[d1["rate_pct"] == 10.0]["rho_clean"].mean()
V["rho_dir10"] = "%.2f" % g10["spearman_rho"].mean(); V["rho_rnd10"] = "%.2f" % d1[(d1["rate_pct"] == 10.0) & (d1["arm"] == "random")]["spearman_rho"].mean()
V["bias_dir10"] = "%.2f" % g10["bias_vulnerable_c"].mean(); V["bias_rnd10"] = "%.2f" % d1[(d1["rate_pct"] == 10.0) & (d1["arm"] == "random")]["bias_vulnerable_c"].mean()
# EXP-3
a3 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-3/results/detector_audit_summary.csv"))
r3 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-3/results/detector_residual_summary.csv"))
def a3get(arm, rate, f, tau, col): return float(a3[(a3.arm == arm) & (a3.rate_pct == rate) & (a3.audit_frac == f) & (a3.tau == tau)][col].iloc[0])
V["audit_tpr10"] = "%.1f" % (100 * a3get("directional", 10, 0.1, 1.5, "TPR"))
V["audit_ppv10"] = "%.1f" % (100 * a3get("directional", 10, 0.1, 1.5, "PPV"))
V["audit_tpr50"] = "%.1f" % (100 * a3get("directional", 10, 0.5, 1.5, "TPR"))
V["audit_tpr100"] = "%.1f" % (100 * a3get("directional", 10, 1.0, 1.5, "TPR"))
V["audit_per_caught"] = "%.1f" % a3get("directional", 10, 0.1, 1.5, "audits_per_poisoned_caught")
def r3auc(arm, rate): return float(r3[(r3.arm == arm) & (r3.rate_pct == rate)]["auc_mean"].iloc[0])
def r3tpr5(arm, rate): return float(r3[(r3.arm == arm) & (r3.rate_pct == rate)]["tpr5"].iloc[0])
V["auc_dir5"] = "%.2f" % r3auc("directional", 5); V["auc_dir10"] = "%.2f" % r3auc("directional", 10); V["auc_dir20"] = "%.2f" % r3auc("directional", 20)
V["auc_rnd10"] = "%.2f" % r3auc("random", 10); V["tpr5_dir5"] = "%.0f" % (100 * r3tpr5("directional", 5))
# EXP-4
s4 = json.load(open(os.path.join(ROOT, "experiments/EXP-4/results/exp4_summary.json"), encoding="utf-8"))
V["median_exp"] = "{:,.0f}".format(s4["median_expanded10"]); V["median_base"] = "{:,.0f}".format(s4["median_base4"])
# ---- EXP-6 ----
e6d = os.path.join(ROOT, "experiments/EXP-6/results")
if os.path.exists(os.path.join(e6d, "headline.json")):
    e6h = json.load(open(os.path.join(e6d, "headline.json"), encoding="utf-8")); s6 = pd.read_csv(os.path.join(e6d, "summary.csv"))
    mor = {m["city"]: m for m in e6h["moran"]}
    V["moran_nj"] = "%.2f" % mor["nanjing"]["moran_I_LST"]; V["moran_bj"] = "%.2f" % mor["beijing"]["moran_I_LST"]; V["moran_sh"] = "%.2f" % mor["shanghai"]["moran_I_LST"]
    V["moran_resid_rand"] = "%.2f" % np.mean([mor[c]["moran_I_resid_rf_randomcv"] for c in mor])
    V["moran_resid_spat"] = "%.2f" % np.mean([mor[c]["moran_I_resid_rf_spatialcv"] for c in mor])
    def s6v(scheme, model, arm): return float(s6[(s6.scheme == scheme) & (s6.model == model) & (s6.arm == arm)]["dropout_mean"].iloc[0])
    V["exp6_rf_dir"] = "%.1f" % s6v("spatialcv", "rf", "directional"); V["exp6_rf_rnd"] = "%.1f" % s6v("spatialcv", "rf", "random")
    V["exp6_rf_nc_dir"] = "%.1f" % s6v("spatialcv", "rf_nc", "directional"); V["exp6_rf_nc_rnd"] = "%.1f" % s6v("spatialcv", "rf_nc", "random")
    V["exp6_sp_dir"] = "%.1f" % s6v("spatialcv", "spatial", "directional"); V["exp6_sp_rnd"] = "%.1f" % s6v("spatialcv", "spatial", "random")
    c6 = pd.read_csv(os.path.join(e6d, "contrasts_bh.csv")); cd6 = c6[(c6.metric == "dropout_pct") & (c6.scheme == "spatialcv")]
    V["exp6_nsig_models"] = str(int(((cd6.contrast > 0) & (cd6.bh_q < 0.05)).sum())); V["exp6_ntests"] = str(len(cd6))
# ---- EXP-7 ----
e7h = json.load(open(os.path.join(ROOT, "experiments/EXP-7/results/headline.json"), encoding="utf-8"))
V["exp7_npos"] = str(e7h["n_positive"]); V["exp7_nonpos"] = str(e7h["n_nonpositive"]); V["exp7_ntests"] = str(e7h["n_contrast_tests"]); V["exp7_nsig"] = str(e7h["n_sig_bh05"])
bd = e7h["by_delta_directional_dropout"]; br = e7h["by_delta_random_dropout"]
def dget(d, k):
    for kk in (k, str(int(float(k)))):
        if kk in d: return float(d[kk])
    return float(d[str(float(k))])
V["exp7_delta05"] = "%.1f" % dget(bd, "0.5"); V["exp7_delta3"] = "%.1f" % dget(bd, "3.0")
V["exp7_delta05_rnd"] = "%.1f" % dget(br, "0.5"); V["exp7_delta3_rnd"] = "%.1f" % dget(br, "3.0")
# ---- EXP-8 ----
e8 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-8/results/summary.csv"))
def e8v(strat, col): return float(e8[(e8.arm == "directional") & (e8.strategy == strat) & (e8.audit_frac == 0.1)][col].iloc[0])
V["exp8_rand_tpr10"] = "%.1f" % (100 * e8v("random", "TPR")); V["exp8_rand_ppv10"] = "%.1f" % (100 * e8v("random", "PPV"))
V["exp8_comb_tpr10"] = "%.1f" % (100 * e8v("combined", "TPR")); V["exp8_comb_ppv10"] = "%.1f" % (100 * e8v("combined", "PPV"))
V["exp8_rand_audits"] = "%.1f" % e8v("random", "audits_per_caught"); V["exp8_comb_audits"] = "%.0f" % e8v("combined", "audits_per_caught")
V["exp8_resid_tpr10"] = "%.1f" % (100 * e8v("residual", "TPR")); V["exp8_resid_ppv10"] = "%.1f" % (100 * e8v("residual", "PPV")); V["exp8_resid_audits"] = "%.1f" % e8v("residual", "audits_per_caught"); V["exp8_lm_tpr10"] = "%.1f" % (100 * e8v("local_moran", "TPR")); V["exp8_unc_tpr10"] = "%.1f" % (100 * e8v("uncertainty", "TPR"))
# ---- EXP-9 ----
e9 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-9/results/summary.csv"))
def e9v(arm, col="dropout"): return float(e9[e9.arm == arm][col].iloc[0])
V["exp9_rho0"] = "%.1f" % e9v("target_rho0.00"); V["exp9_rho25"] = "%.1f" % e9v("target_rho0.25"); V["exp9_rho50"] = "%.1f" % e9v("target_rho0.50")
V["exp9_rho75"] = "%.1f" % e9v("target_rho0.75"); V["exp9_rho100"] = "%.1f" % e9v("target_rho1.00")
V["exp9_feat"] = "%.1f" % e9v("feature_pass"); V["exp9_label"] = "%.1f" % e9v("label_directional"); V["exp9_label_rnd"] = "%.1f" % e9v("label_random")
V["exp9_prec0"] = "%.0f" % (100 * e9v("target_rho0.00", "prec"))
# ---- EXP-10 ----
e10 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-10/results/summary.csv"))
def e10v(top, rule): return float(e10[(e10.arm == "directional") & (e10.top_frac == top) & (e10.rule == rule)]["budget_shift"].iloc[0])
V["exp10_top5"] = "{:,.0f}".format(e10v(0.05, "uniform")); V["exp10_top10"] = "{:,.0f}".format(e10v(0.10, "uniform")); V["exp10_top20"] = "{:,.0f}".format(e10v(0.20, "uniform"))
V["exp10_pop"] = "{:,.0f}".format(e10v(0.10, "population")); V["exp10_vuln"] = "{:,.0f}".format(e10v(0.10, "vulnerability"))
# ---- EXP-12 ----
p12 = os.path.join(ROOT, "experiments/EXP-12/results/headline.json")
if os.path.exists(p12):
    e12 = json.load(open(p12, encoding="utf-8")); V["exp12_mean_fleiss"] = "%.2f" % e12["mean_fleiss_kappa"]; V["exp12_min_fleiss"] = "%.2f" % e12["min_fleiss"]; V["exp12_fields_ge"] = str(e12["fields_fleiss_ge_075"])


# ---------------- Round 3 values ----------------
def _cluster_ci(per_cfg, n_boot=2000, seed=17):
    arr = np.asarray(per_cfg, float); rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(arr), size=(n_boot, len(arr))); m = arr[idx].mean(axis=1)
    return float(arr.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))

p21 = os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")
if os.path.exists(p21):
    d21 = pd.read_csv(p21)
    cfgs = sorted(set(zip(d21.city, d21.model)))
    def oof_arm(arm, rate, metric):
        vals = [d21[(d21.arm == arm) & (d21.rate_pct == rate) & (d21.city == c) & (d21.model == m)][metric].mean() for c, m in cfgs]
        return _cluster_ci(vals)
    dm, dlo, dhi = oof_arm("directional", 10.0, "dropout_pct"); V["oof_drop10"] = "%.1f" % dm; V["oof_drop10_lo"] = "%.1f" % dlo; V["oof_drop10_hi"] = "%.1f" % dhi
    rm, rlo, rhi = oof_arm("random", 10.0, "dropout_pct"); V["oof_rdrop10"] = "%.1f" % rm
    tm, _, _ = oof_arm("threshold", 10.0, "dropout_pct"); V["oof_tdrop10"] = "%.1f" % tm
    pv = d21[d21.rate_pct == 10.0].pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct")
    dif = (pv["directional"] - pv["random"]).groupby(["city", "model"]).mean().to_numpy()
    cm, clo, chi = _cluster_ci(dif); V["oof_diff"] = "%.1f" % cm; V["oof_diff_lo"] = "%.1f" % clo; V["oof_diff_hi"] = "%.1f" % chi
    V["oof_npos"] = str(int((dif > 0).sum()))
# EXP-6 random-CV RF (out-of-fold, 300 trees) from summary
e6s = pd.read_csv(os.path.join(ROOT, "experiments/EXP-6/results/summary.csv"))
V["exp6_rcv_rf_dir"] = "%.1f" % float(e6s[(e6s.scheme == "randomcv") & (e6s.model == "rf") & (e6s.arm == "directional")]["dropout_mean"].iloc[0])
V["exp6_rcv_rf_rnd"] = "%.1f" % float(e6s[(e6s.scheme == "randomcv") & (e6s.model == "rf") & (e6s.arm == "random")]["dropout_mean"].iloc[0])
# EXP-14
s14 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/summary_marginal.csv"))
def s14v(cont, arm, metric):
    return float(s14[(s14.contamination == cont) & (s14.arm == arm) & (s14.delta == 2.0) & (s14.rate_pct == 10.0) & (s14.metric == metric)]["mean"].iloc[0])
V["e14_dir_clu"] = "%.1f" % s14v("clustered", "directional", "dropout_pct"); V["e14_rnd_clu"] = "%.1f" % s14v("clustered", "random", "dropout_pct")
V["e14_dir_ind"] = "%.1f" % s14v("independent", "directional", "dropout_pct"); V["e14_rnd_ind"] = "%.1f" % s14v("independent", "random", "dropout_pct")
V["e14_bud_clu"] = "{:,.0f}".format(s14v("clustered", "directional", "budget_shift_per_10k"))
h14 = json.load(open(os.path.join(ROOT, "experiments/EXP-14/results/headline.json"), encoding="utf-8"))
V["e14_cluster_size"] = "%.1f" % h14["clustered_cluster_size_mean"]; V["e14_ncenters"] = "%.1f" % h14["clustered_n_centers_mean"]
ds14 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/detection_summary.csv"))
def d14v(mode, strat, col): return float(ds14[(ds14["mode"] == mode) & (ds14.strategy == strat) & (ds14.audit_frac == 0.10)][col].iloc[0])
V["e14d_res_clu"] = "%.1f" % (100 * d14v("clustered", "residual", "TPR")); V["e14d_rand_clu"] = "%.1f" % (100 * d14v("clustered", "random", "TPR"))
V["e14d_lm_clu"] = "%.1f" % (100 * d14v("clustered", "local_moran", "TPR")); V["e14d_lm_ind"] = "%.1f" % (100 * d14v("independent", "local_moran", "TPR"))
au14 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/auc_summary.csv"))
V["e14d_auc_ind"] = "%.2f" % float(au14[au14["mode"] == "independent"]["auc_mean"].iloc[0]); V["e14d_auc_clu"] = "%.2f" % float(au14[au14["mode"] == "clustered"]["auc_mean"].iloc[0])
# EXP-16
h16 = json.load(open(os.path.join(ROOT, "experiments/EXP-16/results/headline.json"), encoding="utf-8"))
m16 = h16["meta_main_delta2_rate10"]
V["e16_pool"] = "%.1f" % m16["pooled"]; V["e16_ci_lo"] = "%.1f" % m16["ci_lo"]; V["e16_ci_hi"] = "%.1f" % m16["ci_hi"]
V["e16_pi_lo"] = "%.1f" % m16["pi_lo"]; V["e16_pi_hi"] = "%.1f" % m16["pi_hi"]; V["e16_tau2"] = "%.0f" % m16["tau2"]; V["e16_I2"] = "%.1f" % m16["I2"]
# EXP-18
h18 = json.load(open(os.path.join(ROOT, "experiments/EXP-18/results/headline.json"), encoding="utf-8"))
V["e18_overlap"] = "%.1f" % h18["mean_top10_overlap"]
# EXP-22
h22 = json.load(open(os.path.join(ROOT, "experiments/EXP-22/results/headline.json"), encoding="utf-8"))
V["e22_dir"] = "%.1f" % h22["rate10"]["directional"]["dropout"]; V["e22_nonvuln"] = "%.1f" % h22["rate10"]["nonvuln"]["dropout"]; V["e22_randsign"] = "%.1f" % h22["rate10"]["randsign"]["dropout"]
c22 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-22/results/contrasts.csv"))
V["e22_diff_rs"] = "%.1f" % float(c22[(c22.rate_pct == 10) & (c22.control == "randsign") & (c22.metric == "dropout_pct")]["contrast"].mean())
# EXP-26 (out-of-fold dose-matched controls)
h26 = json.load(open(os.path.join(ROOT, "experiments/EXP-26/results/headline.json"), encoding="utf-8"))
r26 = h26["rate10"]
V["e26_dir"] = "%.1f" % r26["directional"]["dropout"]; V["e26_nonvuln"] = "%.1f" % r26["nonvuln"]["dropout"]; V["e26_randsign"] = "%.1f" % r26["randsign"]["dropout"]
V["e26_diff_rs"] = "%.1f" % r26["contrasts_dir_minus_randsign"]["dropout"]["mean"]
V["e26_diff_rs_lo"] = "%.1f" % r26["contrasts_dir_minus_randsign"]["dropout"]["ci_lo"]; V["e26_diff_rs_hi"] = "%.1f" % r26["contrasts_dir_minus_randsign"]["dropout"]["ci_hi"]
V["e26_diff_nv"] = "%.1f" % r26["contrasts_dir_minus_nonvuln"]["dropout"]["mean"]
V["e26_bud_rs"] = "{:,.0f}".format(r26["contrasts_dir_minus_randsign"]["budget"]["mean"]); V["e26_bud_nv"] = "{:,.0f}".format(r26["contrasts_dir_minus_nonvuln"]["budget"]["mean"])
# EXP-25 (large blocks + buffers): contrast per variant loaded in block 25 below (file guard)
p25 = os.path.join(ROOT, "experiments/EXP-25/results/headline.json")
if os.path.exists(p25):
    h25 = json.load(open(p25, encoding="utf-8"))["variants"]
    for vk, tag in (("b10", "e25_b10"), ("b10_buf5", "e25_b10b5"), ("b20", "e25_b20"), ("b20_buf5", "e25_b20b5"), ("b5_buf2.5", "e25_b5b25")):
        if vk in h25:
            V[tag + "_dir"] = "%.1f" % h25[vk]["dir_mean"]; V[tag + "_rnd"] = "%.1f" % h25[vk]["rnd_mean"]; V[tag + "_diff"] = "%.1f" % h25[vk]["contrast"]
            V[tag + "_npos"] = str(int(h25[vk]["n_pos"]))
    V["e25_min_npos"] = str(int(min(v["n_pos"] for v in h25.values()))); V["e25_n_variants"] = str(len(h25))
    V["e25_contrast_min"] = "%.1f" % min(v["contrast"] for v in h25.values()); V["e25_contrast_max"] = "%.1f" % max(v["contrast"] for v in h25.values())
    V["e25_b20b5_dir"] = "%.1f" % h25["b20_buf5"]["dir_mean"]; V["e25_b5_dir"] = "%.1f" % h25["b5"]["dir_mean"]
# EXP-27 (validation-fold contamination): loaded if present
p27 = os.path.join(ROOT, "experiments/EXP-27/results/headline.json")
if os.path.exists(p27):
    h27 = json.load(open(p27, encoding="utf-8"))["rate10"]
    for arm in ("directional", "random"):
        V["e27_%s_dlabel" % arm] = "%.1f" % h27[arm]["dropout_label_pct"]; V["e27_%s_dfull" % arm] = "%.1f" % h27[arm]["dropout_full_pct"]
        V["e27_%s_sel" % arm] = "%.0f" % (100 * h27[arm]["sel_changed_frac"]); V["e27_%s_drmse" % arm] = "%.3f" % h27[arm]["delta_rmse_mean"]
        V["e27_%s_regret" % arm] = "%.3f" % h27[arm]["regret_clean_rmse"]
# EXP-23
al23 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-23/results/allocation_exp1seeds_summary.csv"))
def a23(top, rule): return "{:,.0f}".format(float(al23[(al23.top_frac == top) & (al23.rule == rule)]["budget_mean"].iloc[0]))
V["e23_uniform10"] = a23(0.10, "uniform"); V["e23_uniform5"] = a23(0.05, "uniform"); V["e23_uniform20"] = a23(0.20, "uniform")
V["e23_vuln10"] = a23(0.10, "vulnerability"); V["e23_pop10"] = a23(0.10, "population")
ap23 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-23/results/audit_strategy_paired.csv"))
row23 = ap23[(ap23["mode"] == "independent") & (ap23.audit_frac == 0.10) & (ap23.strategy == "residual")].iloc[0]
V["e23_diff_res"] = "%.1f" % (100 * float(row23.mean_diff)); V["e23_diff_res_lo"] = "%.1f" % (100 * float(row23.ci_lo)); V["e23_diff_res_hi"] = "%.1f" % (100 * float(row23.ci_hi))

def render(template_path, order=None):
    text = open(template_path, encoding="utf-8").read()
    order = [] if order is None else order   # Round 5: shared numbering sequence across main text and Methods
    def cite(keys):
        nums = []
        for k in keys:
            if k not in BIB: raise KeyError("unknown cite " + k)
            if k not in order: order.append(k)
            nums.append(order.index(k) + 1)
        return "<sup>%s</sup>" % ",".join(str(n) for n in sorted(set(nums)))
    def repl(m):
        raw = m.group(1).strip()
        if raw == "REFS": return "{{REFS}}"
        keys = [k.strip() for k in raw.split(",")]
        if len(keys) > 1 or any(k in BIB for k in keys):
            if all(k in BIB for k in keys): return cite(keys)
        if raw in V: return str(V[raw])
        if raw in BIB: return cite([raw])
        raise KeyError("unknown placeholder " + raw)
    text = re.sub(r"\{\{([^{}]+)\}\}", repl, text)
    return text, order

main_txt, order = render(os.path.join(NS, "manuscript_ns_template.md"), [])
meth_txt, order_m = render(os.path.join(NS, "methods_template.md"), order)   # same list: Methods numbers continue the main sequence
assert order_m is order
refs = "\n".join("%d. %s" % (i, BIB[k]) for i, k in enumerate(order, 1))
main_txt = main_txt.replace("{{REFS}}", refs)
body = main_txt + "\n\n" + meth_txt
body += "\n\n## Extended Data\n\nExtended Data Figs. 1–4 and Extended Data Tables 1–27 are provided as separate files in `manuscript_ns/extended_data/` and `submission_package_nc/`.\n"
open(os.path.join(NS, "manuscript_ns.md"), "w", encoding="utf-8").write(body)
# word counts
def wc(s):
    # whitespace-delimited tokens after removing superscript tags and images (does NOT strip "< 0.05 ... >" spans)
    s = re.sub(r"</?sup>", "", s); s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    return len(s.split())
abstract = body.split("## Abstract")[1].split("## Introduction")[0]
main = body.split("## Introduction")[1].split("## References")[0]
methods = body.split("## Methods")[1]
print("refs cited:", len(order), "| abstract words:", wc(abstract), "| main words (Intro-Limitations):", wc(main), "| methods words:", wc(methods))
json.dump({"refs": len(order), "abstract_words": wc(abstract), "main_words": wc(main), "methods_words": wc(methods), "values": V},
          open(os.path.join(NS, "build", "build_report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(order, open(os.path.join(NS, "build", "reference_keys.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
