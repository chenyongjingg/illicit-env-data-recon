# -*- coding: utf-8 -*-
"""Science Advances main figures Fig. 1-6 (vector PDF + 300 dpi PNG) and Supplementary figs S5-S6."""
import os, json, shutil
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; EXP = os.path.join(ROOT, "experiments"); OUT = os.path.join(ROOT, "manuscript_sa", "figures"); CIF = os.path.join(ROOT, "manuscript_cities", "figures"); NF = os.path.join(ROOT, "manuscript_ns", "figures"); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 7, "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})
def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".pdf")); fig.savefig(os.path.join(OUT, name + ".png"), dpi=300, bbox_inches="tight"); plt.close(fig); print("wrote", name)

def fig1():
    fig, ax = plt.subplots(figsize=(7.4, 5.0)); ax.set_xlim(0, 100); ax.set_ylim(0, 72); ax.axis("off")
    def box(x, y, w, h, title, sub="", fc="#f2f2f2", ec="#333333", ls="-", fs=6.8, tfs=6.9, tag=""):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.1", fc=fc, ec=ec, lw=0.9, ls=ls))
        ax.text(x + w / 2, y + h - 1.6, title, ha="center", va="top", fontsize=tfs, fontweight="bold")
        if sub: ax.text(x + w / 2, y + h - 5.4, sub, ha="center", va="top", fontsize=fs - 0.9, color="#222222")
        if tag: ax.text(x + 0.8, y + 0.5, tag, ha="left", va="bottom", fontsize=5.2, color="#1f4e79", style="italic")
    def arrow(x1, y1, x2, y2, color="#222222", ls="-", lw=1.1, rad=0.0):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=9, lw=lw, ls=ls, color=color, connectionstyle="arc3,rad=%.2f" % rad))
    box(1.5, 55, 21, 13.5, "Regulated demand", "facilities, vehicles, clients\nneed a passing record", fc="#e8eef5", tag="Tier-1: narrative only")
    box(27, 55, 22, 13.5, "Third-party supply", "testing, O&M, consulting firms;\nsubcontractors; split roles", fc="#fde9d9", tag="Tier-1: source type, text")
    box(53.5, 55, 21, 13.5, "Technically complete\nfabrication", "no sampling; back-calculated\nanalysis; cheat devices", fc="#fde9d9", tag="Tier-1: verbatim conduct", tfs=6.4)
    box(78.5, 55, 20, 13.5, "Passes its own checks", "signed, stamped, credited", fc="#fde9d9", tag="Tier-1: case text", tfs=6.4)
    arrow(22.5, 61.8, 27, 61.8); arrow(49, 61.8, 53.5, 61.8); arrow(74.5, 61.8, 78.5, 61.8)
    ax.add_patch(FancyBboxPatch((0.3, 32), 25.2, 15, boxstyle="round,pad=0.5,rounding_size=1.1", fc="#fff4f4", ec="#b22222", lw=1.0, ls="--"))
    ax.text(12.9, 45.6, "Recorded market prices", ha="center", va="top", fontsize=6.8, fontweight="bold", color="#b22222")
    ax.text(12.9, 41.7, "fee layer ¥170–¥18,576 / report (n=5)\nproceeds ¥30–¥6,430 / report (n=5)\nrecorded payments; layers never pooled\n10 unit-price points in 31 cases", ha="center", va="top", fontsize=5.2, color="#5a1010")
    arrow(25.6, 41.5, 27, 55, color="#b22222", rad=-0.15); ax.text(26.6, 49.5, "paid", fontsize=5.2, color="#b22222", ha="left")
    box(27, 30.5, 22, 14, "External detection", "signals outside the record:\n7 of 18 compliance cases\n(video, CALID, logs, tests)", fc="#eef4fb", ec="#1f4e79", ls="--", tag="Tier-1: trigger field")
    box(53.5, 32.5, 21, 13, "Repeat offending", "yes 3 / no 4 / unknown 11\nof 18; administrative\npenalties before referral", fc="#eef4fb", ec="#1f4e79", ls="--", tag="Tier-1: repeat field")
    box(78.5, 32.5, 20, 13, "Institutional lag", "legal categories extended\n2017, 2021, 2023, 2026", fc="#eef4fb", ec="#1f4e79", ls="--", tag="primary instruments")
    arrow(49, 37.5, 53.5, 38.5, color="#1f4e79", ls="--", lw=1.0); arrow(74.5, 39, 78.5, 39, color="#1f4e79", ls="--", lw=1.0)
    arrow(65, 55, 60, 45.5, color="#1f4e79", ls="--", lw=1.0, rad=0.2)
    ax.add_patch(FancyBboxPatch((30, 12.5), 54, 12.5, boxstyle="round,pad=0.5,rounding_size=1.1", fc="#eef4fb", ec="#1f4e79", lw=1.0, ls="--"))
    ax.text(57, 23.6, "Scenario link (simulation-based; not observed)", ha="center", va="top", fontsize=6.6, fontweight="bold", color="#1f4e79")
    ax.text(57, 19.9, "directional \"compliance-pass\" label shift −2.0 °C at 10% of cells; facility→grid kernel 1–5 km;\n13 cities; no falsified record was observed entering a planning model", ha="center", va="top", fontsize=5.6, color="#12385a")
    arrow(88.5, 32.5, 76, 25.2, color="#1f4e79", ls="--", lw=1.2, rad=0.15); ax.text(86.5, 28.6, "propagation", fontsize=5.3, color="#1f4e79", ha="center")
    ax.text(1.5, 9.6, "Countermeasures (green):", fontsize=5.9, color="#2e7d32")
    box(1.5, 0.3, 21.5, 8.8, "Residual-risk audit", "recall 32%, PPV 99.8%;\northogonal statistical stream", fc="#eef7ee", ec="#2e7d32", fs=5.8, tfs=6.3)
    box(26.5, 0.3, 21.5, 8.8, "Repair", "re-measure correction:\n20% of lost list positions", fc="#eef7ee", ec="#2e7d32", fs=5.8, tfs=6.3)
    box(53.5, 0.3, 21.5, 8.8, "Robust retraining", "trimmed loss, no audit:\nmedian 10%, unstable", fc="#eef7ee", ec="#2e7d32", fs=5.8, tfs=6.3)
    box(78.5, 0.3, 20, 8.8, "Cross-city budget", "10% coverage: 468 labels,\n¥0.76 million recovered", fc="#eef7ee", ec="#2e7d32", fs=5.8, tfs=6.3)
    ax.text(50, 71.2, "Record fraud as supply-chain crime. Solid arrows: supported by source-verbatim records; dashed: interpretation or scenario. Tier-1 tags mark the evidence status of each node (EXP-39).", ha="center", fontsize=5.8, color="#444444")
    save(fig, "Fig1_supply_chain_concept")

def fig3():
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
    stages = ["demand", "contract", "sampling", "analysis", "sign_off", "payment", "concealment", "repeat", "external", "outcome"]
    stage_lab = {"demand": "Demand", "contract": "Contract", "sampling": "Sampling/\ntest", "analysis": "Analysis", "sign_off": "Sign-off", "payment": "Payment",
                 "concealment": "Conceal-\nment", "repeat": "Repeat\noffence", "external": "External\ndiscovery", "outcome": "Outcome"}
    cases = [("Shenzhen Longgang\n(vehicle certificates)", {"sampling": "~2,000 reports\nsame CALID", "payment": "¥340,000\n(~¥170/rep.)", "external": "CALID match\nacross vehicles", "outcome": "referred to\npolice"}, "#e8eef5"),
             ("Nanjing\n(monitoring reports)", {"demand": "accept all\nwork", "sampling": "sampled in\noffice", "analysis": "back-calc. from\n“qualified”", "sign_off": "staff sign-off\ncoordinated", "payment": "¥1,579,003\n85 reports", "concealment": "dissolve groups\ndelete chats", "repeat": "2 admin\npenalties", "external": "Ministry check\nJul 2023", "outcome": "3 sentenced\nfine ¥1m"}, "#fde9d9"),
             ("Linfen (contrast)\n(public demand)", {"demand": "director\ndirects staff", "sampling": "blocked heads\n100+ times", "sign_off": "O&M staff\npaid tip-offs", "payment": "¥3,000/pers.-mo\nbribes ¥1–2k", "repeat": "2017 supervisory\nwarning", "external": "Ministry check\nMar 2018", "outcome": "16 convicted\nmax 2 years"}, "#e8f3e8")]
    fig, ax = plt.subplots(figsize=(8.4, 4.1)); ax.set_xlim(-3.9, 9.55); ax.set_ylim(-0.55, 3.3); ax.axis("off")
    for i, s in enumerate(stages): ax.text(i, 3.16, stage_lab[s], ha="center", va="bottom", fontsize=5.6, fontweight="bold")
    for r, (lab, cells, col) in enumerate(cases):
        y = 2.45 - r * 1.0
        ax.text(-3.85, y, lab, ha="left", va="center", fontsize=6.0, fontweight="bold")
        for i, s in enumerate(stages):
            if s in cells:
                ax.add_patch(FancyBboxPatch((i - 0.47, y - 0.36), 0.94, 0.72, boxstyle="round,pad=0.02,rounding_size=0.08", fc=col, ec="#333333", lw=0.5))
                _fs = 4.6 if max(len(x) for x in cells[s].split("\n")) <= 13 else 4.1
                ax.text(i, y, cells[s], ha="center", va="center", fontsize=_fs)
            else:
                ax.add_patch(FancyBboxPatch((i - 0.47, y - 0.36), 0.94, 0.72, boxstyle="round,pad=0.02,rounding_size=0.08", fc="white", ec="#bbbbbb", lw=0.4, ls=":"))
                ax.text(i, y, "n.s.", ha="center", va="center", fontsize=4.6, color="#999999")
            if i < len(stages) - 1: ax.annotate("", xy=(i + 0.55, y), xytext=(i + 0.47, y), arrowprops=dict(arrowstyle="-|>", lw=0.5, color="#555555", mutation_scale=5))
    ax.text(2.8, -0.5, "Short tags derived from source-verbatim excerpts (all 20 quotes for these cases verified and listed in Table S35); “n.s.” = not stated in the retrieved source. No interpretive scoring is used.", ha="center", fontsize=5.4, color="#444444")
    save(fig, "Fig3_crime_script")

def fig4():
    ms = pd.read_csv(os.path.join(EXP, "EXP-34", "results", "mapping_summary.csv")); msrf = ms[ms.model == "rf"].set_index("scenario")
    th = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "threshold_table.csv"))
    cs = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "city_summary.csv")).sort_values("contrast_dr", ascending=False).reset_index(drop=True)
    cc = {"phoenix": (-112.07, 33.45), "delhi": (77.21, 28.61), "singapore": (103.82, 1.35), "athens": (23.73, 37.98), "berlin": (13.40, 52.52), "nanjing": (118.80, 32.06), "beijing": (116.41, 39.90), "shanghai": (121.47, 31.23), "hangzhou": (120.16, 30.27), "hefei": (117.23, 31.82), "wuhan": (114.30, 30.59), "xian": (108.94, 34.34), "zhengzhou": (113.63, 34.75)}
    fig = plt.figure(figsize=(7.6, 5.9)); gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.25], hspace=0.45, wspace=0.28)
    ax = fig.add_subplot(gs[0, 0]); scen = [("point", "point"), ("buffer_1km", "1 km"), ("buffer_2km", "2 km*"), ("buffer_5km", "5 km"), ("pop_diffusion", "pop."), ("built_diffusion", "built-up"), ("random_map", "random")]
    vals = [msrf.loc[s, "dropout_median"] for s, _ in scen]; shares = [msrf.loc[s, "dose_vuln_share_median"] for s, _ in scen]; rnd = msrf.loc["random_map", "random_drop_median"]
    cols = ["#4c72b0" if s != "buffer_2km" else "#dd8452" for s, _ in scen]
    ax.bar(range(len(scen)), vals, color=cols, width=0.7); ax.axhline(rnd, color="#333333", ls=":", lw=0.9); ax.text(-0.4, rnd + 1.0, "random arm", ha="left", fontsize=5.3)
    for i, sh in enumerate(shares): ax.text(i, vals[i] + 1.0, "%.0f%%" % (100 * sh), ha="center", fontsize=5.0)
    ax.set_xticks(range(len(scen))); ax.set_xticklabels([l for _, l in scen], fontsize=5.6, rotation=35, ha="right"); ax.set_ylabel("median directional dropout (%)", fontsize=6.4); ax.set_title("a  Facility→grid mapping (labels: % dose on vulnerable)", fontsize=6.8, loc="left")
    ax = fig.add_subplot(gs[0, 1])
    colors = {"rf": "#c44e52", "gbm": "#4c72b0", "ridge": "#55a868"}
    for _, r in th.iterrows():
        if r.city == "athens": continue
        ax.plot([0.5, 1.0, 2.0, 3.0], [r["contrast_delta0.5"], r["contrast_delta1.0"], r["contrast_delta2.0"], r["contrast_delta3.0"]], color=colors.get(r.model, "#888888"), lw=0.7, alpha=0.6)
    ax.axhline(0, color="#333333", lw=0.5); ax.set_xlabel("assumed shift δ (°C)", fontsize=6.4); ax.set_ylabel("contrast (pp)", fontsize=6.4); ax.set_title("b  Threshold inversion (8 cities × 3 models; lines per config.)", fontsize=6.8, loc="left")
    ax = fig.add_subplot(gs[1, :]); ax.set_xlim(-135, 162); ax.set_ylim(-18, 64); ax.grid(color="#dddddd", lw=0.5)
    for _, r in cs.iterrows():
        x, y = cc[r.city]; v = r.contrast_dr
        col = plt.cm.viridis(min(v / 60.0, 1.0)) if v > 0 else "#bbbbbb"
        ax.scatter(x, y, s=30 + 90 * (r.n_cells / 1600.0), c=[col], edgecolor="#333333", lw=0.6, zorder=3)
        OFF = {"beijing": (4, 14), "zhengzhou": (-10, 14), "xian": (-36, -4), "wuhan": (-36, -16), "nanjing": (22, 13), "hefei": (-36, 8), "hangzhou": (36, -12), "shanghai": (44, 6)}
        off = OFF.get(r.city, (0, 10))
        ax.annotate("%s\n%.0f" % (r.city.capitalize(), v), (x, y), xytext=off, textcoords="offset points", ha="center", fontsize=5.4, zorder=5, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    sm = plt.cm.ScalarMappable(cmap="viridis", norm=plt.Normalize(0, 60)); cb = fig.colorbar(sm, ax=ax, fraction=0.02, pad=0.01); cb.set_label("contrast (pp)", fontsize=6)
    ax.set_xlabel("longitude (°E)"); ax.set_ylabel("latitude (°N)"); ax.set_title("c  City-level directional − random contrast in vulnerable-cell dropout, 13 cities (size: cells; grey: Athens, zero)", fontsize=6.8, loc="left")
    save(fig, "Fig4_propagation")

def fig5():
    cs = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "city_summary.csv")).sort_values("contrast_dr", ascending=True).reset_index(drop=True)
    mo = pd.read_csv(os.path.join(EXP, "EXP-29", "results", "mo_summary_city.csv")); qs = pd.read_csv(os.path.join(EXP, "EXP-36", "results", "quintile_summary.csv"))
    fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.8), gridspec_kw={"width_ratios": [1.0, 1.25, 1.0], "wspace": 0.5})
    ax = axs[0]; y = np.arange(len(cs)); ax.barh(y, cs.contrast_dr, color=["#bbbbbb" if c == "athens" else "#4c72b0" for c in cs.city], height=0.65)
    ax.set_yticks(y); ax.set_yticklabels([c.capitalize() for c in cs.city], fontsize=5.8); ax.set_xlabel("contrast (pp)", fontsize=6.3); ax.set_title("a  13 cities (10% contam.)", fontsize=6.8, loc="left")
    for i, v in enumerate(cs.contrast_dr): ax.text(v + 1.0, i, "%.0f" % v, va="center", fontsize=5.0)
    ax.set_xlim(0, 68)
    ax = axs[1]; rules = [("single_lst", "single", "heat only"), ("multiobjective", "heat_led", "heat-led"), ("multiobjective", "equal", "equal"), ("multiobjective", "equity_green", "equity–green")]
    for i, (rule, sch, lab) in enumerate(rules):
        s = mo[(mo.rule == rule) & (mo.scheme == sch)]; d = s.contrast_dr.to_numpy()
        ax.bar(i - 0.17, s.drop_dir.median(), 0.32, color="#c44e52", label="directional" if i == 0 else None); ax.bar(i + 0.17, s.drop_rnd.median(), 0.32, color="#8c8c8c", label="random" if i == 0 else None)
        ax.scatter(np.full(len(d), i - 0.17), s.drop_dir, s=4, color="#7a1f1f", alpha=0.6, zorder=3); ax.scatter(np.full(len(d), i + 0.17), s.drop_rnd, s=4, color="#444444", alpha=0.6, zorder=3)
        ax.text(i, max(s.drop_dir.max(), s.drop_rnd.max()) + 3, "%d/13" % int((d > 0).sum()), ha="center", fontsize=5.6)
    ax.set_xticks(range(4)); ax.set_xticklabels([r[2] for r in rules], fontsize=5.8, rotation=15); ax.set_ylabel("dropout of vulnerable cells (%)", fontsize=6.3); ax.set_title("b  Priority rule", fontsize=6.8, loc="left"); ax.legend(fontsize=5.0, frameon=False, loc="upper right")
    ax = axs[2]; q = qs[qs.arm.isin(["directional", "random", "threshold"])]
    wd = 0.26
    for k, (arm, col) in enumerate([("directional", "#c44e52"), ("threshold", "#dd8452"), ("random", "#8c8c8c")]):
        s = q[q.arm == arm].sort_values("quintile"); ax.bar(s.quintile + (k - 1) * wd, s.dmean_mean, wd, color=col, label=arm)
    ax.axhline(0, color="#333333", lw=0.5); ax.set_xticks([1, 2, 3, 4, 5]); ax.set_xticklabels(["Q1", "Q2", "Q3", "Q4", "Q5"], fontsize=5.8); ax.set_xlabel("population-density quintile", fontsize=6.3); ax.set_ylabel("Δ predicted heat (°C)", fontsize=6.3); ax.set_title("c  Group profile", fontsize=6.8, loc="left"); ax.legend(fontsize=4.8, frameon=False)
    save(fig, "Fig5_allocation")

def supp_figs():
    # S5: clean-list coverage + traits; S6: spatial scale
    cs = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "city_summary.csv")).sort_values("contrast_dr", ascending=False).reset_index(drop=True)
    tr = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "traits_moderation.csv")).set_index("trait")
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.9), gridspec_kw={"width_ratios": [1.0, 1.1], "wspace": 0.35})
    ax = axs[0]; y = np.arange(len(cs)); ax.barh(y, 100 * cs.clean_vuln_in_top / (0.10 * cs.n_cells), color="#4c72b0", height=0.7)
    ax.set_yticks(y); ax.set_yticklabels([c.capitalize() for c in cs.city], fontsize=5.8); ax.invert_yaxis(); ax.set_xlabel("vulnerable share of clean top decile (%)", fontsize=6.3); ax.set_title("a  Clean-list vulnerable coverage", fontsize=6.8, loc="left")
    for i, v in enumerate(100 * cs.clean_vuln_in_top / (0.10 * cs.n_cells)): ax.text(v + 0.5, i, "%.0f" % v, va="center", fontsize=5.0)
    ax = axs[1]
    for trait, mk, col in (("lst_mean_c", "o", "#c44e52"), ("n_cells", "s", "#4c72b0"), ("pop_mean_per_km2", "^", "#55a868"), ("ndvi_mean", "D", "#8172b3")):
        x = cs[trait].astype(float); x = (x - x.mean()) / x.std(); ax.scatter(x, cs.contrast_dr, s=12, marker=mk, color=col, alpha=0.85, label="%s (rho %.2f)" % (trait.replace("_mean_c", " mean T").replace("_mean_per_km2", " density").replace("_mean", " mean"), tr.loc[trait, "spearman_rho"]))
    ax.axhline(0, color="#888888", lw=0.5); ax.set_xlabel("city trait (z-score)", fontsize=6.3); ax.set_ylabel("contrast (pp)", fontsize=6.3); ax.set_title("b  City traits (n = 13, descriptive)", fontsize=6.8, loc="left"); ax.legend(fontsize=4.8, frameon=False, loc="upper right")
    save(fig, "FigS5_clean_coverage_traits")
    p5 = os.path.join(EXP, "EXP-29", "results_500m", "mo_draws.csv")
    if os.path.exists(p5):
        d5 = pd.read_csv(p5); d5 = d5[(d5.rule == "single_lst") & (d5.arm.isin(["directional", "random"]))]
        pv = d5.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); pv["diff"] = pv["directional"] - pv["random"]
        c5 = pv.groupby(["city", "model"])["diff"].mean().reset_index()
        o1 = pd.concat([pd.read_csv(os.path.join(EXP, "EXP-21", "results", "draws.csv")), pd.read_csv(os.path.join(EXP, "EXP-28", "results", "oof_draws.csv"))]); o1 = o1[o1.rate_pct == 10.0]
        p1 = o1.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); p1["diff"] = p1["directional"] - p1["random"]
        c1 = p1.groupby(["city", "model"])["diff"].mean().reset_index(); m = c5.merge(c1, on=["city", "model"], suffixes=("_500m", "_1km"))
        fig, ax = plt.subplots(figsize=(3.6, 3.2))
        for cm_ in m["model"].unique():
            s = m[m.model == cm_]; ax.scatter(s["diff_1km"], s["diff_500m"], s=16, label=cm_)
        ax.plot([0, 90], [0, 90], color="#888888", lw=0.6, ls="--"); ax.set_xlabel("1 km contrast (pp)", fontsize=6.5); ax.set_ylabel("500 m contrast (pp)", fontsize=6.5); ax.set_title("Spatial scale, five new cities", fontsize=7, loc="left"); ax.legend(fontsize=5.2, frameon=False)
        for _, r in m[m.model == "rf"].iterrows(): ax.annotate(r.city[:3], (r["diff_1km"], r["diff_500m"]), fontsize=4.8, xytext=(2, 2), textcoords="offset points")
        save(fig, "FigS6_spatial_scale")

if __name__ == "__main__":
    fig1(); shutil.copy(os.path.join(CIF, "Fig2_price_supply.png"), os.path.join(OUT, "Fig2_price_supply.png")); shutil.copy(os.path.join(CIF, "Fig2_price_supply.pdf"), os.path.join(OUT, "Fig2_price_supply.pdf")); print("wrote Fig2_price_supply")
    fig3(); fig4(); fig5(); shutil.copy(os.path.join(CIF, "Fig5_repair_budget.png"), os.path.join(OUT, "Fig6_repair_budget.png")); shutil.copy(os.path.join(CIF, "Fig5_repair_budget.pdf"), os.path.join(OUT, "Fig6_repair_budget.pdf")); print("wrote Fig6_repair_budget")
    supp_figs()
