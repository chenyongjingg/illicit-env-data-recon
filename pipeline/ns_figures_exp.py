# -*- coding: utf-8 -*-
"""NS Fig 3 (EXP-1), Fig 4 (EXP-2), Fig 5 (EXP-3)."""
import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
OUT = os.path.join(ROOT, "manuscript_ns", "figures"); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 6.6, "axes.linewidth": 0.5, "axes.spines.top": False,
                     "axes.spines.right": False, "xtick.major.width": 0.5, "ytick.major.width": 0.5, "pdf.fonttype": 42,
                     "savefig.bbox": "tight", "legend.frameon": False})
CITY = {"nanjing": "#0072B2", "beijing": "#D55E00", "shanghai": "#009E73"}
def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".pdf")); fig.savefig(os.path.join(OUT, name + ".png"), dpi=600); plt.close(fig)

d = pd.read_csv(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")) if os.path.exists(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")) else pd.read_csv(os.path.join(ROOT, "experiments/EXP-1/results/draws.csv"))
print("Fig3/4 source:", "EXP-21 OOF" if os.path.exists(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")) else "EXP-1 in-sample")
def agg(df, by):
    g = df.groupby(by)["dropout_pct"]
    return g.mean().reset_index().assign(lo=g.quantile(.025).values, hi=g.quantile(.975).values)
# ---- Fig 3 ----
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.65), gridspec_kw={"wspace": 0.28})
rates = [1.0, 5.0, 10.0, 20.0]
for city, col in CITY.items():
    s = agg(d[(d.arm == "directional") & (d.city == city)], ["rate_pct"])
    a1.plot(s.rate_pct, s.dropout_pct, "-o", color=col, ms=3, lw=1.0, label=city.capitalize())
    a1.fill_between(s.rate_pct, s.lo, s.hi, color=col, alpha=0.15, lw=0)
for arm, ls, col, lab in [("random", "--", "#777777", "Random (pooled)"), ("threshold", ":", "#B8A100", "Threshold 'pass' (pooled)")]:
    s = agg(d[d.arm == arm], ["rate_pct"])
    a1.plot(s.rate_pct, s.dropout_pct, ls, color=col, lw=1.1, label=lab)
    a1.fill_between(s.rate_pct, s.lo, s.hi, color=col, alpha=0.10, lw=0)
a1.set_xscale("log"); a1.set_xticks(rates); a1.set_xticklabels(["1", "5", "10", "20"]); a1.set_xlabel("Contamination rate (%)")
a1.set_ylabel("Vulnerable cells dropped from\ntop-decile priority list (%)"); a1.legend(fontsize=5.3, loc="upper left")
a1.set_title("a  By city (mean over models)", loc="left", fontsize=7.0, fontweight="bold")
for model, ls in [("rf", "-"), ("gbm", "--"), ("ridge", "-.")]:
    s = agg(d[(d.arm == "directional") & (d.model == model)], ["rate_pct"])
    a2.plot(s.rate_pct, s.dropout_pct, ls, color="#333333", lw=1.0, label={"rf": "Random forest", "gbm": "Gradient boosting", "ridge": "Ridge"}[model])
    a2.fill_between(s.rate_pct, s.lo, s.hi, color="#333333", alpha=0.07, lw=0)
s = agg(d[d.arm == "random"], ["rate_pct"])
a2.plot(s.rate_pct, s.dropout_pct, ":", color="#777777", lw=1.1, label="Random (pooled)")
a2.set_xscale("log"); a2.set_xticks(rates); a2.set_xticklabels(["1", "5", "10", "20"]); a2.set_xlabel("Contamination rate (%)")
a2.set_ylabel("Vulnerable cells dropped (%)"); a2.legend(fontsize=5.3, loc="upper left")
a2.set_title("b  By model (mean over cities)", loc="left", fontsize=7.0, fontweight="bold")
save(fig, "Fig3_exp1_dose_response")

# ---- Fig 4 ----
d10 = d[d.rate_pct == 10.0]
fig, (b1, b2) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"wspace": 0.38})
x = np.arange(9); w = 0.36
combos = [(c, m) for c in ["nanjing", "beijing", "shanghai"] for m in ["rf", "gbm", "ridge"]]
def mean_sem(s):
    m = s.mean(); e = 1.96 * s.std(ddof=1) / np.sqrt(len(s)) if len(s) > 1 else 0.0
    return m, e
for i, arm in enumerate(["directional", "random"]):
    vals, errs = [], []
    for c, m in combos:
        g = d10[(d10.city == c) & (d10.model == m) & (d10.arm == arm)]["budget_shift_per_10k"]
        mm, ee = mean_sem(g); vals.append(mm); errs.append(ee)
    b1.bar(x + (i - 0.5) * w, vals, width=w, color="#0072B2" if arm == "directional" else "#BBBBBB", yerr=errs, capsize=1.5, error_kw=dict(lw=0.6), label="Directional" if arm == "directional" else "Random")
b1.set_xticks(x); b1.set_xticklabels(["%s\n%s" % (c[:2].upper(), m) for c, m in combos], fontsize=4.8)
b1.axhline(0, color="#333333", lw=0.5); b1.set_ylabel("Budget shifted away from vulnerable\ncells per ¥10,000 (¥)"); b1.legend(fontsize=5.5)
b1.set_title("a  Budget shift at 10% contamination", loc="left", fontsize=7.0, fontweight="bold")
for i, arm in enumerate(["directional", "random"]):
    vals, errs = [], []
    for c, m in combos:
        g = d10[(d10.city == c) & (d10.model == m) & (d10.arm == arm)]["vuln_pop_dropped_per_100k"]
        mm, ee = mean_sem(g); vals.append(mm); errs.append(ee)
    b2.bar(x + (i - 0.5) * w, vals, width=w, color="#D55E00" if arm == "directional" else "#BBBBBB", yerr=errs, capsize=1.5, error_kw=dict(lw=0.6), label="Directional" if arm == "directional" else "Random")
b2.set_xticks(x); b2.set_xticklabels(["%s\n%s" % (c[:2].upper(), m) for c, m in combos], fontsize=4.8)
b2.set_ylabel("Vulnerable residents dropped from\npriority list per 100,000"); b2.legend(fontsize=5.5)
b2.set_title("b  Vulnerable residents displaced", loc="left", fontsize=7.0, fontweight="bold")
save(fig, "ED_Fig3_allocation_misallocation")

# ---- Fig 5 (Round 3): EXP-14 detection — independent vs clustered contamination ----
e14 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/detection_summary.csv"))
auc14 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/auc_summary.csv"))
fig, (c1, c2, c3) = plt.subplots(1, 3, figsize=(7.2, 2.55), gridspec_kw={"wspace": 0.34})
styles = {"random": ("#777777", "o", "Random"), "residual": ("#0072B2", "s", "Residual score"),
          "combined": ("#D55E00", "D", "Combined risk"), "local_moran": ("#009E73", "v", "Local Moran"), "uncertainty": ("#56B4E9", "^", "Uncertainty")}
for strat in ("random", "residual", "combined"):
    col, mk, lab = styles[strat]
    for mode, ls, alpha in (("independent", "-", 1.0), ("clustered", "--", 0.85)):
        s = e14[(e14["mode"] == mode) & (e14.strategy == strat) & (e14.audit_frac <= 0.30)].sort_values("audit_frac")
        c1.plot(100 * s.audit_frac, 100 * s.TPR, ls, marker=mk, color=col, ms=2.4, lw=0.9, alpha=alpha,
                label="%s (%s)" % (lab, "indep." if mode == "independent" else "clust."))
c1.set_xlabel("Audited fraction of records (%)"); c1.set_ylabel("Poisoned cells detected (%)")
c1.legend(fontsize=3.8, loc="upper left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="none"); c1.set_title("a  Detection at equal audit budget", loc="left", fontsize=6.6, fontweight="bold")
sub = e14[e14.audit_frac == 0.10]
xs = np.arange(5); w = 0.38; order = ["random", "uncertainty", "local_moran", "combined", "residual"]
for i, mode in enumerate(("independent", "clustered")):
    vals = [100 * float(sub[(sub["mode"] == mode) & (sub.strategy == st)]["TPR"].iloc[0]) for st in order]
    c2.bar(xs + (i - 0.5) * w, vals, width=w, color="#0072B2" if mode == "independent" else "#E69F00",
           label="Independent" if mode == "independent" else "Clustered", alpha=0.9)
c2.set_xticks(xs); c2.set_xticklabels(["Rand.", "Unc.", "L.Moran", "Comb.", "Resid."], fontsize=5.0)
c2.set_ylabel("Detection rate at 10% coverage (%)"); c2.legend(fontsize=4.8, loc="upper left")
c2.set_title("b  Strategies at 10% coverage", loc="left", fontsize=6.6, fontweight="bold")
for mode, col, mk in (("independent", "#0072B2", "o"), ("clustered", "#E69F00", "s")):
    r = auc14[auc14["mode"] == mode].iloc[0]
    c3.bar([0 if mode == "independent" else 1], [r.auc_mean], color=col, width=0.55,
           yerr=[[r.auc_mean - r.auc_lo], [r.auc_hi - r.auc_mean]], capsize=2, error_kw=dict(lw=0.6))
    c3.text(0 if mode == "independent" else 1, r.auc_hi + 0.02, "%.2f" % r.auc_mean, ha="center", fontsize=5.6)
c3.set_xticks([0, 1]); c3.set_xticklabels(["Independent", "Clustered"], fontsize=5.4); c3.set_ylim(0.5, 1.0)
c3.set_ylabel("Residual-screen ROC AUC"); c3.set_title("c  Residual screen (3 cities)", loc="left", fontsize=6.6, fontweight="bold")
save(fig, "Fig4_detection")

# ---- Fig 6: contamination geometry, targeting and direction ----
e22 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-22/results/summary.csv"))
arms_plot = [("Random (all cells)", 8.91, "#BBBBBB", None), ("Non-vulnerable\ntargets", float(e22[(e22.arm == "nonvuln") & (e22.rate_pct == 10) & (e22.metric == "dropout_pct")]["mean"].iloc[0]), "#9E9E9E", None),
             ("Vulnerable,\nrandom sign", float(e22[(e22.arm == "randsign") & (e22.rate_pct == 10) & (e22.metric == "dropout_pct")]["mean"].iloc[0]), "#56B4E9", None),
             ("Directional\n(in-sample)", float(e22[(e22.arm == "directional") & (e22.rate_pct == 10) & (e22.metric == "dropout_pct")]["mean"].iloc[0]), "#0072B2", None),
             ("Threshold\n'pass'", 62.32, "#009E73", None)]
e14s = pd.read_csv(os.path.join(ROOT, "experiments/EXP-14/results/summary_marginal.csv"))
clu_dir = float(e14s[(e14s.contamination == "clustered") & (e14s.arm == "directional") & (e14s.delta == 2.0) & (e14s.rate_pct == 10.0) & (e14s.metric == "dropout_pct")]["mean"].iloc[0])
arms_plot.append(("Directional\nclustered*", clu_dir, "#E69F00", "//"))
fig, (d1, d2) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"wspace": 0.3, "width_ratios": [1.15, 1]})
xs = np.arange(len(arms_plot))
for i, (lab, v, col, hatch) in enumerate(arms_plot):
    d1.bar(i, v, color=col, width=0.66, hatch=hatch, edgecolor="white")
    d1.text(i, v + 1.5, "%.1f" % v, ha="center", fontsize=5.2)
d1.set_xticks(xs); d1.set_xticklabels([a[0] for a in arms_plot], fontsize=4.6); d1.set_ylabel("Vulnerable cells dropped (%)")
d1.set_title("a  Targeting and direction at 10% contamination", loc="left", fontsize=6.8, fontweight="bold")
# budget panel for arms (population-weighted share, 10k)
bud = [("Random (all cells)", -12.0), ("Non-vulnerable", float(e22[(e22.arm == "nonvuln") & (e22.rate_pct == 10) & (e22.metric == "budget_shift_per_10k")]["mean"].iloc[0])),
       ("Vulnerable, random sign", float(e22[(e22.arm == "randsign") & (e22.rate_pct == 10) & (e22.metric == "budget_shift_per_10k")]["mean"].iloc[0])),
       ("Directional", float(e22[(e22.arm == "directional") & (e22.rate_pct == 10) & (e22.metric == "budget_shift_per_10k")]["mean"].iloc[0])),
       ("Threshold", 2911.0)]
clu_bud = float(e14s[(e14s.contamination == "clustered") & (e14s.arm == "directional") & (e14s.delta == 2.0) & (e14s.rate_pct == 10.0) & (e14s.metric == "budget_shift_per_10k")]["mean"].iloc[0])
bud.append(("Directional clustered*", clu_bud))
for i, (lab, v) in enumerate(bud):
    col = ["#BBBBBB", "#9E9E9E", "#56B4E9", "#0072B2", "#009E73", "#E69F00"][i]
    d2.bar(i, v, color=col, width=0.66, hatch="//" if i == 5 else None, edgecolor="white")
    d2.text(i, v + (60 if v >= 0 else -160), "%.0f" % v, ha="center", fontsize=4.9)
d2.axhline(0, color="#333333", lw=0.5); d2.set_xticks(range(len(bud))); d2.set_xticklabels(["Rand.", "Non-vuln", "Rand. sign", "Dir.", "Thresh.", "Dir. clust.*"], fontsize=4.8)
d2.set_ylabel("Budget shifted from vulnerable cells\nper ¥10,000 (population-weighted)")
d2.set_title("b  Allocation shift by arm", loc="left", fontsize=6.8, fontweight="bold")
fig.text(0.01, -0.10, "Simulation-based. Random (all cells), non-vulnerable targets, vulnerable random-sign and directional arms use the EXP-1/EXP-22 in-sample protocol (300 trees, δ = 2 °C, 10% of cells). *Clustered directional: 150-tree EXP-7/EXP-14 protocol (same colour as directional; not directly comparable in level).", fontsize=4.8, color="#555555")
save(fig, "ED_Fig2_targeting_geometry")

# ---- Fig 7: audit cost - recovery closed loop (EXP-15) ----
cb = pd.read_csv(os.path.join(ROOT, "experiments/EXP-15/results/cost_benefit_summary.csv"))
fig, (f1, f2) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"wspace": 0.34})
for c, ls, col in ((50, "-", "#009E73"), (200, "-", "#0072B2"), (500, "-", "#D55E00")):
    s = cb[(cb["mode"] == "independent") & (cb.strategy == "residual") & (cb.cost_per_record == c)].sort_values("audit_frac")
    f1.plot(100 * s.audit_frac, s.net_per_10k, ls, marker="o", ms=2.4, color=col, lw=1.0, label="Residual, ¥%d/audit" % c)
s = cb[(cb["mode"] == "independent") & (cb.strategy == "random") & (cb.cost_per_record == 200)].sort_values("audit_frac")
f1.plot(100 * s.audit_frac, s.net_per_10k, "--", marker="s", ms=2.2, color="#777777", lw=0.9, label="Random, ¥200/audit")
f1.axhline(0, color="#333333", lw=0.5); f1.set_xlabel("Audited fraction of records (%)"); f1.set_ylabel("Net benefit per ¥10,000 budget (¥)")
f1.legend(fontsize=4.5, loc="lower right", frameon=True, facecolor="white", framealpha=0.92, edgecolor="none"); f1.set_title("a  Net benefit vs audit coverage", loc="left", fontsize=6.8, fontweight="bold")
s10 = cb[(cb.audit_frac == 0.10) & (cb["mode"] == "independent") & (cb.strategy.isin(["random", "combined", "residual"]))]
xs = np.arange(3); w = 0.26
for j, c in enumerate((50, 200, 500)):
    vals = [float(s10[(s10.strategy == st) & (s10.cost_per_record == c)]["recovered_per_10k_audit_budget"].iloc[0]) for st in ("random", "combined", "residual")]
    f2.bar(xs + (j - 1) * w, vals, width=w, color=["#009E73", "#0072B2", "#D55E00"][j], label="¥%d per audit" % c)
f2.set_xticks(xs); f2.set_xticklabels(["Random", "Combined", "Residual"], fontsize=5.6); f2.set_ylabel("Recovered misallocation per\n¥10,000 audit budget (¥)")
f2.legend(fontsize=4.8, loc="upper left"); f2.set_title("b  Recovery at 10% coverage", loc="left", fontsize=6.8, fontweight="bold")
fig.text(0.01, -0.10, "Assumptions (not observed fees): cost per re-measured record c ∈ {¥50, ¥200, ¥500}; uniform budget of ¥10,000 per priority cell; detected records corrected; misallocation linear in rate (R² = 0.997). Population-weighted misallocation ¥1,575 per ¥10,000 at 10% contamination.", fontsize=4.8, color="#555555")
save(fig, "Fig5_cost_recovery")
print("Fig3-7 written")
