# -*- coding: utf-8 -*-
"""Publication figures for manuscript v2 (300 dpi PNG + PDF; English labels)."""
import os, json, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.lines import Line2D
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
FIG = os.path.join(ROOT, "manuscript_v2", "figures"); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.bbox": "tight",
                     "pdf.fonttype": 42})
FX = 7.1429

# ---------------- Fig 1: compliance vs legal satellite prices ----------------
comp = [("Shenzhen", 170.0, "~2,000 reports", "#D55E00"),
        ("Xiamen", 2585.37, "205 reports", "#E69F00"),
        ("Xi'an", 3423.42, "222 reports", "#009E73"),
        ("Nanjing", 18576.51, "85 reports", "#0072B2"),
        ("Zhongshan (EIA package)", 86000.0, "1 package", "#CC79A7")]
sat = [("0.5 m archive", 500, 1200), ("0.5 m tasking", 2000, 3500),
       ("0.4 m archive", 800, 1800), ("0.4 m tasking", 2000, 3500),
       ("0.3 m archive", 1200, 2500), ("0.3 m tasking", 2800, 5000)]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.0, 3.4), gridspec_kw={"width_ratios": [1.25, 1], "wspace": 0.32})
ax1.axvspan(170, 18576.5, color="#F0E442", alpha=0.18, lw=0)
ys = np.arange(len(comp))[::-1]
for y, (lab, p, q, c) in zip(ys, comp):
    ax1.plot([100, p], [y, y], color="#CCCCCC", lw=0.8, zorder=1)
    ax1.scatter([p], [y], s=70 if "package" not in lab else 55, color=c, marker="o" if "package" not in lab else "D", zorder=3, edgecolor="white")
    if "package" in lab:
        ax1.text(p * 0.78, y + 0.02, "¥%s (%s)" % ("{:,.0f}".format(p), q), va="center", ha="right", fontsize=7)
    else:
        ax1.text(p * 1.25, y + 0.02, "¥%s (%s)" % ("{:,.0f}".format(p), q), va="center", fontsize=7)
ax1.set_yticks(ys); ax1.set_yticklabels([c[0] for c in comp], fontsize=8)
ax1.set_xscale("log"); ax1.set_xlim(100, 1000000); ax1.set_ylim(-0.7, len(comp) - 0.3)
ax1.set_xlabel("Price per report / package (RMB, log scale)")
ax1.set_title("a  Falsified compliance records", loc="left", fontsize=9, fontweight="bold")
ax1.text(175, len(comp) - 0.55, "compliance reports ¥170–¥18,576", fontsize=6.5, color="#7A6A00")
ys2 = np.arange(len(sat))[::-1]
for y, (lab, lo, hi) in zip(ys2, sat):
    ax2.plot([lo, hi], [y, y], color="#0072B2", lw=4, solid_capstyle="butt", alpha=0.85)
    ax2.text(hi * 1.12, y, "¥%s–%s" % ("{:,.0f}".format(lo), "{:,.0f}".format(hi)), va="center", fontsize=7)
ax2.set_yticks(ys2); ax2.set_yticklabels([s[0] for s in sat], fontsize=8)
ax2.set_xscale("log"); ax2.set_xlim(100, 1000000); ax2.set_ylim(-0.7, len(sat) - 0.3)
ax2.set_xlabel("Price per km² (RMB, log scale)")
ax2.set_title("b  Legal satellite imagery (vendor list, 2026)", loc="left", fontsize=9, fontweight="bold")
for ax in (ax1, ax2):
    ax.grid(axis="x", color="#EEEEEE", lw=0.5, zorder=0)
fig.text(0.5, -0.06, "Exchange rate 1 USD = ¥7.1429 (2025 annual average, NBS). Sources: coded records RED-REG-002/004, RED-CRT-006/007, RED-REG-005; legal price list (Beijing Maisi Technology, 2026-09-18).",
         ha="center", fontsize=6.5, color="#555555")
fig.savefig(os.path.join(FIG, "Fig1_price_comparison.png"), dpi=300)
fig.savefig(os.path.join(FIG, "Fig1_price_comparison.pdf")); plt.close(fig)

# ---------------- Fig 2: supply chain networks (Shenzhen & Nanjing) ----------------
def box(ax, x, y, w, h, text, fc="#E8F0F8", ec="#0072B2", fs=6.0, bold=False):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
                       fc=fc, ec=ec, lw=0.9, zorder=2)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=3, fontweight="bold" if bold else "normal")

def arrow(ax, p1, p2, color="#333333", lw=1.0, ls="-"):
    a = FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=9, color=color, lw=lw, ls=ls,
                        connectionstyle="arc3,rad=0.0", zorder=1, shrinkA=3, shrinkB=3)
    ax.add_patch(a)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 4.0), gridspec_kw={"wspace": 0.10})
for ax, ttl in ((a1, "a  Shenzhen Longgang (RED-REG-004)"), (a2, "b  Nanjing (RED-CRT-007)")):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.6); ax.axis("off"); ax.set_title(ttl, loc="left", fontsize=8.4, fontweight="bold")
# ---- Shenzhen ----
box(a1, 1.7, 8.3, 2.7, 1.0, "Vehicle owners\n(OBD-failing)", fc="#FDEDE3", ec="#D55E00")
box(a1, 4.9, 8.3, 2.6, 1.0, "Testing company\n(reuses CALID)", fc="#E8F0F8")
box(a1, 8.3, 8.3, 2.5, 1.0, "Regulator\n(Longgang bureau)", fc="#F3F3F3", ec="#666666")
box(a1, 4.9, 4.4, 4.8, 0.95, "Detection: CALID code\nshared across vehicles", fc="#FFF7D6", ec="#B8A100", fs=6.2)
arrow(a1, (3.05, 8.3), (3.6, 8.3), color="#0072B2", lw=1.4)
arrow(a1, (6.2, 8.3), (7.05, 8.3), color="#666666", lw=1.0)
arrow(a1, (4.9, 7.8), (4.9, 4.9), color="#B8A100", ls="--", lw=1.0)
a1.text(3.3, 9.5, "¥340,000 fees\n(≈¥170/report; ~2,000 reports)", ha="center", fontsize=6.3, color="#0072B2")
a1.text(6.62, 9.5, "to police", ha="center", fontsize=6.0, color="#666666")
a1.text(5.0, 1.4, "Feb 2023–Nov 2024 (23 months); ~2,000 reports;\nno fine reported; criminal investigation accepted", ha="center", fontsize=6.1, color="#555555")
# ---- Nanjing ----
box(a2, 1.75, 8.4, 2.7, 1.0, "55 client firms\n(45 key units)", fc="#FDEDE3", ec="#D55E00")
box(a2, 4.95, 8.4, 2.5, 1.0, "Testing company\n(controller Cao)", fc="#E8F0F8")
box(a2, 8.3, 8.4, 2.5, 1.0, "MEE inspection\n→ referral", fc="#F3F3F3", ec="#666666")
box(a2, 4.95, 6.2, 2.6, 0.8, "Business head Qian", fc="#E8F0F8", fs=6.2)
box(a2, 2.2, 4.1, 2.0, 0.85, "Sampling staff\n('air sampling')", fc="#E8F0F8", fs=5.7)
box(a2, 4.95, 4.1, 2.0, 0.85, "Analysis staff\n(back-calculated)", fc="#E8F0F8", fs=5.7)
box(a2, 7.7, 4.1, 2.0, 0.85, "Report signers\n(quality/technical)", fc="#E8F0F8", fs=5.7)
box(a2, 4.95, 1.45, 9.2, 1.45, "Detection: MEE assistance inspection (Jul 2023)\n85 false reports / 55 firms / ¥1,579,003 fees\nCompany fined ¥1,000,000; 3 managers sentenced 2y3m–1y6m\nPrior penalties Nov 2021, Sep 2022; certificate revoked Aug 2024", fc="#FFF7D6", ec="#B8A100", fs=5.8)
arrow(a2, (3.1, 8.4), (3.7, 8.4), color="#0072B2", lw=1.4)
arrow(a2, (6.2, 8.4), (7.05, 8.4), color="#666666", lw=1.0)
arrow(a2, (4.95, 7.9), (4.95, 6.6), color="#333333")
for x in (2.2, 4.95, 7.7):
    arrow(a2, (4.95, 5.8), (x, 4.55), color="#333333")
a2.text(3.3, 9.6, "¥1,579,003 fees\n(≈¥18,576/report)", ha="center", fontsize=6.3, color="#0072B2")
a2.text(6.62, 9.6, "referred", ha="center", fontsize=6.0, color="#666666")
fig.savefig(os.path.join(FIG, "Fig2_supply_chains.png"), dpi=300)
fig.savefig(os.path.join(FIG, "Fig2_supply_chains.pdf")); plt.close(fig)

# ---------------- Fig 3: three-market price–quantity scatter ----------------
pts = [("Shenzhen (compliance)", 170.0, 2000, "compliance", "#D55E00", "o"),
       ("Xiamen (compliance)", 2585.37, 205, "compliance", "#D55E00", "o"),
       ("Xi'an (compliance)", 3423.42, 222, "compliance", "#D55E00", "o"),
       ("Nanjing (compliance)", 18576.51, 85, "compliance", "#D55E00", "o"),
       ("Zhongshan (package)", 86000.0, 1, "compliance", "#D55E00", "D"),
       ("Peixian (location)", 1.94, 70214, "location", "#0072B2", "s"),
       ("Minqing (location)", 9.22, 320, "location", "#0072B2", "s"),
       ("Shanghai Pudong (location)", 1140.0, 1000, "location", "#0072B2", "s"),
       ("Classified maps (geospatial)", 5714.29, 7, "geospatial", "#009E73", "^")]
fig, ax = plt.subplots(figsize=(6.9, 4.4))
xs = np.array([0.8, 200000])
for tot in (1e4, 1e5, 1e6, 1e7):
    ax.plot(xs, tot / xs, ls="--", color="#CCCCCC", lw=0.7, zorder=0)
    ax.text(1.0, tot / 1.0 * 1.3, "total ¥%s" % ("{:,.0f}".format(tot)), fontsize=6, color="#999999", rotation=0)
ax.axvspan(500, 2500, color="#999999", alpha=0.15, lw=0)
ax.text(1100, 4.5e5, "legal satellite imagery\n¥500–2,500 / km²\n(quantity not observed)", ha="center", va="top", fontsize=6.5, color="#555555")
for lab, x, y, fam, c, m in pts:
    ax.scatter([x], [y], s=52, color=c, marker=m, zorder=3, edgecolor="white", lw=0.6)
offs = {"Shenzhen (compliance)": (1.18, 1.45), "Xiamen (compliance)": (0.82, 1.7), "Xi'an (compliance)": (1.35, 0.62),
        "Nanjing (compliance)": (1.25, 1.35), "Zhongshan (package)": (0.8, 1.0), "Peixian (location)": (1.22, 0.85),
        "Minqing (location)": (1.25, 1.25), "Shanghai Pudong (location)": (1.25, 1.25), "Classified maps (geospatial)": (1.25, 1.25)}
for lab, x, y, fam, c, m in pts:
    ha = "right" if lab.startswith("Zhongshan") else "left"
    ax.text(x * offs[lab][0], y * offs[lab][1], lab, fontsize=6.5, color=c, ha=ha)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.7, 2e5); ax.set_ylim(0.5, 6e5)
ax.set_xlabel("Unit price (RMB, log scale)")
ax.set_ylabel("Quantity recorded (log scale)")
handles = [Line2D([], [], marker="o", ls="", color="#D55E00", label="falsified compliance report"),
           Line2D([], [], marker="D", ls="", color="#D55E00", label="EIA-acceptance package"),
           Line2D([], [], marker="s", ls="", color="#0072B2", label="location / vehicle-track record"),
           Line2D([], [], marker="^", ls="", color="#009E73", label="classified terrain map"),
           Line2D([], [], color="#999999", lw=6, alpha=0.3, label="legal satellite price band (per km²)")]
ax.legend(handles=handles, fontsize=6.3, frameon=False, loc="lower left", bbox_to_anchor=(1.01, 0.0))
ax.set_title("Three market domains: unit price versus recorded quantity", fontsize=9.5, loc="left")
fig.savefig(os.path.join(FIG, "Fig3_three_markets.png"), dpi=300)
fig.savefig(os.path.join(FIG, "Fig3_three_markets.pdf")); plt.close(fig)
print("figures written to", FIG)
