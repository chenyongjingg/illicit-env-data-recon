# -*- coding: utf-8 -*-
"""Nature Cities main figures (Fig. 1-5) from Round-7 outputs; PNG (300 dpi) + PDF."""
import os, json
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; EXP = os.path.join(ROOT, "experiments"); OUT = os.path.join(ROOT, "manuscript_cities", "figures"); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 7, "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})
def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png"), dpi=300, bbox_inches="tight"); fig.savefig(os.path.join(OUT, name + ".pdf"), bbox_inches="tight"); plt.close(fig); print("wrote", name)

# ---------------- Fig 1: concept ----------------
def fig1():
    fig, ax = plt.subplots(figsize=(7.2, 4.6)); ax.set_xlim(0, 100); ax.set_ylim(0, 66); ax.axis("off")
    def box(x, y, w, h, title, sub="", fc="#f2f2f2", ec="#333333", ls="-", fs=7.0, tfs=None):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5,rounding_size=1.1", fc=fc, ec=ec, lw=0.9, ls=ls))
        ax.text(x + w / 2, y + h - 1.8, title, ha="center", va="top", fontsize=(tfs or fs), fontweight="bold")
        if sub: ax.text(x + w / 2, y + h - 5.6, sub, ha="center", va="top", fontsize=fs - 1.5, color="#222222")
    def arrow(x1, y1, x2, y2, ls="-", color="#222222", lw=1.1, rad=0.0, style="-|>"):
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=9, lw=lw, ls=ls, color=color, connectionstyle="arc3,rad=%.2f" % rad))
    box(2, 49, 21, 13, "Regulated sources", "firms, facilities, vehicles\n(emissions, wastewater,\ncarbon accounts)", fc="#e8eef5")
    box(27, 49, 22, 13, "Environmental records", "monitoring reports, emission\ncertificates, carbon accounts", fc="#e8eef5", tfs=6.6)
    box(27, 30, 22, 13, "Third-party suppliers", "testing, O&M, consulting firms;\nsubcontractors; split roles", fc="#fde9d9", tfs=6.6)
    box(53, 39, 21, 13, "City data systems", "Landsat 8/9, GHSL grids;\n1-km priority scores", fc="#e8f3e8", tfs=6.6)
    box(78, 39, 20, 13, "Cooling investment", "trees, parks, cool roofs,\ncooling centres", fc="#e8f3e8", tfs=6.6)
    arrow(23, 55.5, 27, 55.5); arrow(38, 49, 38, 43); arrow(49, 36.5, 53, 44); arrow(74, 45.5, 78, 45.5)
    ax.text(39.2, 45.6, "records", fontsize=5.8, style="italic", ha="left")
    ax.add_patch(FancyBboxPatch((1.5, 29), 22, 14, boxstyle="round,pad=0.5,rounding_size=1.1", fc="#fff4f4", ec="#b22222", lw=1.0, ls="--"))
    ax.text(12.5, 41.6, "Falsification (observed)", ha="center", va="top", fontsize=6.6, fontweight="bold", color="#b22222")
    ax.text(12.5, 37.9, "fees ¥170–¥18,576 / report\nproceeds ¥30–¥6,430 / report\nrecorded payments, n = 5 + 5", ha="center", va="top", fontsize=5.5, color="#5a1010")
    arrow(23.5, 33, 27, 33, color="#b22222"); ax.text(25.2, 34.4, "paid", fontsize=5.4, color="#b22222", ha="center")
    ax.add_patch(FancyBboxPatch((40, 15.5), 36, 10.5, boxstyle="round,pad=0.5,rounding_size=1.1", fc="#eef4fb", ec="#1f4e79", lw=1.0, ls="--"))
    ax.text(58, 24.4, "Scenario link (simulation-based, not observed)", ha="center", va="top", fontsize=6.6, fontweight="bold", color="#1f4e79")
    ax.text(58, 20.6, "directional label shift −2.0 °C at 10% of cells;\nfacility→grid kernel (1–5 km); no falsified record was\nobserved entering a planning model", ha="center", va="top", fontsize=5.6, color="#12385a")
    arrow(48, 30, 54, 25.8, ls="--", color="#1f4e79", lw=1.2)
    ax.text(1.5, 12.0, "Countermeasures evaluated on the scenario link (green):", fontsize=5.8, color="#2e7d32", ha="left")
    box(1.5, 0.5, 21.5, 10, "Residual-risk audit", "32% recall at 10% coverage;\nPPV 99.8%", fc="#eef7ee", ec="#2e7d32", fs=6.2)
    box(26, 0.5, 21.5, 10, "Repair", "re-measure correction recovers\n20% of lost list positions", fc="#eef7ee", ec="#2e7d32", fs=6.2)
    box(53, 0.5, 21, 10, "Robust retraining", "trimmed loss without audit:\nunstable (median 10%)", fc="#eef7ee", ec="#2e7d32", fs=6.2)
    box(78, 0.5, 20.5, 10, "Cross-city budget", "10% coverage: 468 records,\n¥0.76 million recovered", fc="#eef7ee", ec="#2e7d32", fs=6.2)
    ax.text(50, 64.6, "Solid arrows: observed in the coded records; dashed: scenario links evaluated by simulation. Numbers refer to Figs. 2–5.", ha="center", fontsize=6.0, color="#444444")
    save(fig, "Fig1_supply_chain_concept")

# ---------------- Fig 2: price layers (a) + supply chains (b) ----------------
def fig2():
    a = Image.open(os.path.join(ROOT, "manuscript_ns", "figures", "Fig1_price_layers.png")).convert("RGB")
    b = Image.open(os.path.join(ROOT, "manuscript_ns", "figures", "Fig2_supply_chains.png")).convert("RGB")
    W = 4200; a = a.resize((W, int(a.height * W / a.width))); b = b.resize((W, int(b.height * W / b.width)))
    fig, axs = plt.subplots(2, 1, figsize=(7.4, (a.height + b.height) / W * 7.4 + 0.3)); 
    for ax, im, lab in zip(axs, (a, b), ("a", "b")):
        ax.imshow(im); ax.axis("off"); ax.text(-0.02, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="top")
    fig.subplots_adjust(hspace=0.04); save(fig, "Fig2_price_supply")

# ---------------- Fig 3: city typology ----------------
def fig3():
    cs = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "city_summary.csv")); cs = cs.sort_values("contrast_dr", ascending=False).reset_index(drop=True)
    cc = {"phoenix": (-112.07, 33.45), "delhi": (77.21, 28.61), "singapore": (103.82, 1.35), "athens": (23.73, 37.98), "berlin": (13.40, 52.52), "nanjing": (118.80, 32.06), "beijing": (116.41, 39.90), "shanghai": (121.47, 31.23), "hangzhou": (120.16, 30.27), "hefei": (117.23, 31.82), "wuhan": (114.30, 30.59), "xian": (108.94, 34.34), "zhengzhou": (113.63, 34.75)}
    fig = plt.figure(figsize=(7.4, 5.6)); gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1.0], hspace=0.45, wspace=0.28)
    ax = fig.add_subplot(gs[0, :]); ax.set_xlim(-130, 135); ax.set_ylim(-15, 62); ax.grid(color="#dddddd", lw=0.5)
    for _, r in cs.iterrows():
        x, y = cc[r.city]; v = r.contrast_dr
        col = plt.cm.viridis(min(v / 60.0, 1.0)) if v > 0 else "#bbbbbb"
        ax.scatter(x, y, s=30 + 90 * (r.n_cells / 1600.0), c=[col], edgecolor="#333333", lw=0.6, zorder=3)
        OFF = {"beijing": (6, 12), "zhengzhou": (-8, 14), "xian": (-36, -4), "wuhan": (-38, -16), "nanjing": (6, 15), "hefei": (-34, 6), "hangzhou": (30, -6), "shanghai": (38, 8)}
        off = OFF.get(r.city, (0, 10))
        ax.annotate("%s\n%.0f" % (r.city.capitalize(), v), (x, y), xytext=off, textcoords="offset points", ha="center", fontsize=5.4, zorder=5,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    sm = plt.cm.ScalarMappable(cmap="viridis", norm=plt.Normalize(0, 60)); cb = fig.colorbar(sm, ax=ax, fraction=0.02, pad=0.01); cb.set_label("contrast (pp)", fontsize=6)
    ax.set_xlabel("longitude (°E)"); ax.set_ylabel("latitude (°N)"); ax.set_title("a  City-level directional − random contrast in vulnerable-cell dropout (marker size: cells; grey: Athens, zero)", fontsize=7, loc="left")
    ax2 = fig.add_subplot(gs[1, 0]); y = np.arange(len(cs))
    ax2.barh(y, 100 * cs.clean_vuln_in_top / (0.10 * cs.n_cells), color="#4c72b0", height=0.7)
    ax2.set_yticks(y); ax2.set_yticklabels([c.capitalize() for c in cs.city], fontsize=6); ax2.invert_yaxis()
    ax2.set_xlabel("vulnerable share of clean top decile (%)", fontsize=6.5); ax2.set_title("b  Clean-list vulnerable coverage", fontsize=7, loc="left")
    for i, v in enumerate(100 * cs.clean_vuln_in_top / (0.10 * cs.n_cells)): ax2.text(v + 0.5, i, "%.0f" % v, va="center", fontsize=5.3)
    ax3 = fig.add_subplot(gs[1, 1])
    tr = pd.read_csv(os.path.join(EXP, "EXP-28", "results", "traits_moderation.csv")).set_index("trait")
    for trait, mk, col in (("lst_mean_c", "o", "#c44e52"), ("n_cells", "s", "#4c72b0"), ("pop_mean_per_km2", "^", "#55a868"), ("ndvi_mean", "D", "#8172b3")):
        x = cs[trait].astype(float); x = (x - x.mean()) / x.std(); ax3.scatter(x, cs.contrast_dr, s=14, marker=mk, color=col, alpha=0.85, label="%s (rho %.2f)" % (trait.replace("_mean_c", " mean T").replace("_mean_per_km2", " density").replace("_mean", " mean"), tr.loc[trait, "spearman_rho"]))
    ax3.axhline(0, color="#888888", lw=0.5); ax3.set_xlabel("city trait (z-score)", fontsize=6.5); ax3.set_ylabel("contrast (pp)", fontsize=6.5); ax3.set_title("c  Traits and magnitude (n = 13, descriptive)", fontsize=7, loc="left"); ax3.legend(fontsize=5.2, frameon=False, loc="upper right")
    save(fig, "Fig3_city_typology")

# ---------------- Fig 4: decision rule, mapping, scale ----------------
def fig4():
    mo = pd.read_csv(os.path.join(EXP, "EXP-29", "results", "mo_summary_city.csv")); ms = pd.read_csv(os.path.join(EXP, "EXP-34", "results", "mapping_summary.csv")); ms = ms[ms.model == "rf"].set_index("scenario")
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7), gridspec_kw={"width_ratios": [1.15, 1.15, 0.9], "wspace": 0.45})
    ax = axs[0]; rules = [("single_lst", "single", "heat only"), ("multiobjective", "heat_led", "heat-led"), ("multiobjective", "equal", "equal"), ("multiobjective", "equity_green", "equity–green")]
    for i, (rule, sch, lab) in enumerate(rules):
        s = mo[(mo.rule == rule) & (mo.scheme == sch)]; d = s.contrast_dr.to_numpy()
        ax.bar(i - 0.17, s.drop_dir.median(), 0.32, color="#c44e52", label="directional" if i == 0 else None)
        ax.bar(i + 0.17, s.drop_rnd.median(), 0.32, color="#8c8c8c", label="random" if i == 0 else None)
        ax.scatter(np.full(len(d), i - 0.17), s.drop_dir, s=4, color="#7a1f1f", alpha=0.6, zorder=3); ax.scatter(np.full(len(d), i + 0.17), s.drop_rnd, s=4, color="#444444", alpha=0.6, zorder=3)
        ax.text(i, max(s.drop_dir.max(), s.drop_rnd.max()) + 3, "%.1f" % d.mean() if False else "%d/13" % int((d > 0).sum()), ha="center", fontsize=5.8)
    ax.set_xticks(range(4)); ax.set_xticklabels([r[2] for r in rules], fontsize=6, rotation=15); ax.set_ylabel("dropout of vulnerable cells (%)", fontsize=6.5); ax.set_title("a  Priority rule (10% contam.; dots = cities)", fontsize=7, loc="left"); ax.legend(fontsize=5.5, frameon=False)
    ax = axs[1]; scen = [("point", "point"), ("buffer_1km", "1 km"), ("buffer_2km", "2 km*"), ("buffer_5km", "5 km"), ("pop_diffusion", "pop. diff."), ("built_diffusion", "built-up diff."), ("random_map", "random map")]
    vals = [ms.loc[s, "dropout_median"] for s, _ in scen]; shares = [ms.loc[s, "dose_vuln_share_median"] for s, _ in scen]; rnd = ms.loc["random_map", "random_drop_median"]
    cols = ["#4c72b0" if s != "buffer_2km" else "#dd8452" for s, _ in scen]
    ax.bar(range(len(scen)), vals, color=cols, width=0.7); ax.axhline(rnd, color="#333333", ls=":", lw=0.9); ax.text(-0.4, rnd + 1.0, "random arm", ha="left", fontsize=5.5)
    for i, sh in enumerate(shares): ax.text(i, vals[i] + 1.0, "%.0f%%" % (100 * sh), ha="center", fontsize=5.2)
    ax.set_xticks(range(len(scen))); ax.set_xticklabels([l for _, l in scen], fontsize=5.6, rotation=35, ha="right"); ax.set_ylabel("median directional dropout (%)", fontsize=6.5); ax.set_title("b  Mapping (labels: % dose on vulnerable)", fontsize=7, loc="left")
    ax = axs[2]
    p5 = os.path.join(EXP, "EXP-29", "results_500m", "mo_draws.csv")
    if os.path.exists(p5):
        d5 = pd.read_csv(p5); d5 = d5[(d5.rule == "single_lst") & (d5.arm.isin(["directional", "random"]))]
        pv = d5.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); pv["diff"] = pv["directional"] - pv["random"]
        c5 = pv.groupby(["city", "model"])["diff"].mean().reset_index()
        o1 = pd.concat([pd.read_csv(os.path.join(EXP, "EXP-21", "results", "draws.csv")), pd.read_csv(os.path.join(EXP, "EXP-28", "results", "oof_draws.csv"))]); o1 = o1[o1.rate_pct == 10.0]
        p1 = o1.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); p1["diff"] = p1["directional"] - p1["random"]
        c1 = p1.groupby(["city", "model"])["diff"].mean().reset_index(); m = c5.merge(c1, on=["city", "model"], suffixes=("_500m", "_1km"))
        for cm_ in m["model"].unique():
            s = m[m.model == cm_]; ax.scatter(s["diff_1km"], s["diff_500m"], s=12, label=cm_)
        ax.plot([0, 90], [0, 90], color="#888888", lw=0.6, ls="--"); ax.set_xlabel("1 km contrast (pp)", fontsize=6.5); ax.set_ylabel("500 m contrast (pp)", fontsize=6.5); ax.set_title("c  500 m vs 1 km", fontsize=7, loc="left"); ax.legend(fontsize=5.2, frameon=False)
        for _, r in m[m.model == "rf"].iterrows(): ax.annotate(r.city[:3], (r["diff_1km"], r["diff_500m"]), fontsize=4.8, xytext=(2, 2), textcoords="offset points")
    else:
        ax.text(0.5, 0.5, "500 m pending", ha="center")
    save(fig, "Fig4_decision_mapping")

# ---------------- Fig 5: repair and budget ----------------
def fig5():
    ro = pd.read_csv(os.path.join(EXP, "EXP-35", "results", "repair_overall.csv")); ro = ro[ro.scope == "rf_all_cities"].set_index("arm")
    al = pd.read_csv(os.path.join(EXP, "EXP-30", "results", "allocation_summary.csv")); al = al[al.strategy == "residual"]
    fig, axs = plt.subplots(1, 3, figsize=(7.6, 2.8), gridspec_kw={"width_ratios": [1.05, 1.05, 1.05], "wspace": 0.55})
    ax = axs[0]; arms = [("correct", "re-measure"), ("drop", "drop flagged"), ("downweight", "down-weight"), ("trimmed", "trimmed (no audit)")]; y = np.arange(len(arms))
    ax.barh(y, [ro.loc[a, "recovery_mean"] for a, _ in arms], color=["#2e7d32", "#2e7d32", "#66a661", "#bbbbbb"], height=0.65)
    for i, (a, _) in enumerate(arms):
        xr = max(ro.loc[a, "recovery_max"], ro.loc[a, "recovery_mean"]); xl = min(ro.loc[a, "recovery_min"], 0)
        ax.text(xr + 2.0, i, "%.1f%% (med. %.1f)" % (ro.loc[a, "recovery_mean"], ro.loc[a, "recovery_median"]), va="center", fontsize=5.2)
        ax.scatter(ro.loc[a, "recovery_min"], i, marker="|", color="#333333", s=22); ax.scatter(ro.loc[a, "recovery_max"], i, marker="|", color="#333333", s=22)
        if a == "trimmed (no audit)": ax.set_xlim(-42, 62)
    ax.axvline(0, color="#333333", lw=0.6); ax.set_yticks(y); ax.set_yticklabels([l for _, l in arms], fontsize=6); ax.invert_yaxis(); ax.set_xlabel("list recovery (%)", fontsize=6.5)
    ax.set_title("a  Repair after 10% residual-risk audit", fontsize=7, loc="left")
    ax = axs[1]; rules = ["equal_share", "risk_weighted", "equity_weighted", "combined"]; cols = {"equal_share": "#8c8c8c", "risk_weighted": "#4c72b0", "equity_weighted": "#55a868", "combined": "#c44e52"}; lab = {"equal_share": "equal", "risk_weighted": "risk", "equity_weighted": "equity", "combined": "combined"}
    for r in rules:
        s = al[al.rule == r].sort_values("F_total"); ax.plot(100 * s.F_total, s.detected_mean, marker="o", ms=2.5, color=cols[r], lw=1.0, label=lab[r])
    rnd = pd.read_csv(os.path.join(EXP, "EXP-30", "results", "allocation_summary.csv")); rnd = rnd[(rnd.strategy == "random") & (rnd.rule == "combined")].sort_values("F_total")
    ax.plot(100 * rnd.F_total, rnd.detected_mean, ls=":", color="#333333", lw=0.9, label="random audit")
    ax.set_xlabel("audit coverage (% of records)", fontsize=6.5); ax.set_ylabel("poisoned records detected", fontsize=6.5); ax.set_title("b  Cross-city audit yield", fontsize=7, loc="left"); ax.legend(fontsize=5.2, frameon=False)
    ax = axs[2]
    for r in rules:
        s = al[al.rule == r].sort_values("F_total"); ax.plot(100 * s.F_total, s.net_rmb_200 / 1000.0, marker="o", ms=2.5, color=cols[r], lw=1.0)
        ax.plot(100 * s.F_total, s.net_rmb_500 / 1000.0, ls="--", color=cols[r], lw=0.8)
    ax.axhline(0, color="#333333", lw=0.6); ax.set_xlabel("audit coverage (% of records)", fontsize=6.5); ax.set_ylabel("net return (thousand RMB)", fontsize=6.5)
    ax.set_title("c  Net return (solid ¥200; dashed ¥500 per record)", fontsize=6.4, loc="left")
    save(fig, "Fig5_repair_budget")

if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4(); fig5() if os.path.exists(os.path.join(EXP, "EXP-35", "results", "repair_overall.csv")) else print("fig5 skipped")
