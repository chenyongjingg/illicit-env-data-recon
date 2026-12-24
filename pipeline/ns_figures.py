# -*- coding: utf-8 -*-
"""Nature Sustainability (NS) main figures: vector PDF + 600-dpi PNG; 5-7 pt fonts; colour-blind safe."""
import os, json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from matplotlib.lines import Line2D
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
OUT = os.path.join(ROOT, "manuscript_ns", "figures"); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "axes.linewidth": 0.5, "axes.spines.top": False,
                     "axes.spines.right": False, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
                     "pdf.fonttype": 42, "savefig.bbox": "tight"})
C = {"price": "#0072B2", "proceeds": "#D55E00", "random": "#777777", "dir": "#009E73"}

def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".pdf")); fig.savefig(os.path.join(OUT, name + ".png"), dpi=600); plt.close(fig)

# ---------------- Fig 1: layered price ladder ----------------
base = [
 ("Shenzhen", "price", 170.0, 2000, "base"), ("Xiamen", "price", 2585.4, 205, "base"),
 ("Xi'an", "proceeds", 3432.4, 222, "base"), ("Nanjing", "price", 18576.5, 85, "base"),
 ("Guangdong Guohuan", "price", 8311.2, 80, "expansion"), ("Bengbu Zeyu", "proceeds", 108.5, 71, "expansion"),
 ("Kaifeng Guangyu", "proceeds", 30.0, 7382, "expansion"), ("Deyang Hengda", "proceeds", 45.6, 43, "expansion"),
 ("Shanxi Fangchuang", "proceeds", 6430.2, 172, "expansion"), ("Zhangzhou Mingjin", "price", 3000.0, 8, "expansion"),
]
bdf = pd.DataFrame(base, columns=["label", "layer", "price", "qty", "source"])
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw={"width_ratios": [1.9, 1], "wspace": 0.30})
sub = bdf.sort_values("price").reset_index(drop=True)
for i, r in sub.iterrows():
    y = i
    a1.plot([15, r["price"]], [y, y], color="#E3E3E3", lw=0.6, zorder=0)
    a1.scatter([r["price"]], [y], s=26, marker="o" if r["source"] == "base" else "s",
               facecolor=C[r["layer"]] if r["source"] == "base" else "white", edgecolor=C[r["layer"]], lw=0.9, zorder=3)
    a1.text(r["price"] * 1.15, y, "%s  ¥%s (n=%s)" % (r["label"], "{:,.0f}".format(r["price"]), "{:,}".format(int(r["qty"]))),
            fontsize=5.5, va="center", ha="left")
a1.set_xscale("log"); a1.set_xlim(15, 300000); a1.set_ylim(-0.6, len(sub) - 0.4)
a1.set_yticks([]); a1.set_xlabel("Unit price (RMB, log scale)", fontsize=6.8)
a1.legend(handles=[Line2D([], [], marker="o", ls="", color="#0072B2", label="price layer (base)"),
                   Line2D([], [], marker="s", ls="", markerfacecolor="white", markeredgecolor="#0072B2", color="#0072B2", label="price layer (expansion)"),
                   Line2D([], [], marker="o", ls="", color="#D55E00", label="proceeds layer (base)"),
                   Line2D([], [], marker="s", ls="", markerfacecolor="white", markeredgecolor="#D55E00", color="#D55E00", label="proceeds layer (expansion)")],
          fontsize=5.0, frameon=False, loc="lower right")
a1.grid(axis="x", color="#F0F0F0", lw=0.4, zorder=-2)
a1.set_title("a  Unit prices by evidence layer", loc="left", fontsize=7.4, fontweight="bold")
# panel b: medians computed WITHIN layer only (never pooled across layers)
groups = [("Price\nbase", [170.0, 2585.4, 18576.5], "price"), ("Price\n+exp", [170.0, 2585.4, 8311.2, 3000.0, 18576.5], "price"),
          ("Proceeds\nbase", [3432.4], "proceeds"), ("Proceeds\n+exp", [3432.4, 6430.2, 108.5, 45.6, 30.0], "proceeds")]
rng = np.random.default_rng(3)
for i, (lab, vals, layer) in enumerate(groups):
    xs = i + rng.uniform(-0.10, 0.10, len(vals))
    a2.scatter(xs, vals, s=18, color=C[layer], alpha=0.8, edgecolor="white", lw=0.4, zorder=3)
    med = np.median(vals); a2.plot([i - 0.24, i + 0.24], [med, med], color="#333333", lw=1.3, zorder=4)
    a2.text(i, med * 1.5, "¥%s" % "{:,.0f}".format(med), fontsize=5.6, ha="center", va="bottom")
a2.set_yscale("log"); a2.set_xticks(range(len(groups))); a2.set_xticklabels([g[0] for g in groups], fontsize=5.8)
a2.set_xlim(-0.5, 3.5); a2.set_ylim(15, 90000); a2.set_ylabel("Unit price (RMB, log scale)", fontsize=6.8)
a2.set_title("b  Median within layer", loc="left", fontsize=7.4, fontweight="bold")
fig.text(0.01, -0.12, "Filled markers: base records; open squares: expansion cases (MEE batches 4, 12, 13 and 20; Fangchuang article; Hebei 2025). Unit prices are amount/quantity derived by the authors. Price and proceeds layers are never pooled: panel b medians are computed within each layer (base and base + expansion).", fontsize=5.0, color="#555555")
save(fig, "Fig1_price_layers")

# ---------------- Fig 2: supply chains (Shenzhen, Nanjing) ----------------
def box(ax, x, y, w, h, text, fc="#E8F0F8", ec="#0072B2", fs=5.8, bold=False):
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.02,rounding_size=0.04", fc=fc, ec=ec, lw=0.7, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=3, fontweight="bold" if bold else "normal", linespacing=1.2)
def arrow(ax, p1, p2, color="#333333", lw=0.8, ls="-"):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=7, color=color, lw=lw, ls=ls,
                                 connectionstyle="arc3,rad=0.0", zorder=1, shrinkA=2, shrinkB=2))
fig, (b1, b2) = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={"wspace": 0.08})
for ax, ttl in ((b1, "a  Shenzhen Longgang (scale market)"), (b2, "b  Nanjing (high-value market)")):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.8); ax.axis("off"); ax.set_title(ttl, loc="left", fontsize=7.4, fontweight="bold")
box(b1, 1.7, 8.6, 2.9, 1.05, "Vehicle owners\n(OBD-failing)", fc="#FDEDE3", ec="#D55E00")
box(b1, 4.95, 8.6, 2.7, 1.05, "Testing company\nreuses one CALID code")
box(b1, 8.3, 8.6, 2.6, 1.05, "Regulator\n(Longgang bureau)", fc="#F3F3F3", ec="#666666")
box(b1, 4.95, 4.9, 5.0, 0.95, "Detection: CALID code shared\nacross vehicles (online screening)", fc="#FFF7D6", ec="#B8A100", fs=5.8)
arrow(b1, (3.15, 8.6), (3.6, 8.6), color="#0072B2", lw=1.0); arrow(b1, (6.3, 8.6), (7.0, 8.6), color="#666666")
arrow(b1, (4.95, 8.05), (4.95, 5.4), color="#B8A100", ls="--")
b1.text(2.6, 9.85, "¥340,000 fees\n(≈¥170 per report; ~2,000 reports)", ha="center", fontsize=5.8, color="#0072B2")
b1.text(8.3, 9.85, "leads to police", ha="center", fontsize=5.6, color="#666666")
b1.text(4.95, 1.8, "Feb 2023–Nov 2024; no fine amount reported;\ncriminal investigation accepted", ha="center", fontsize=5.4, color="#555555")
box(b2, 1.75, 8.7, 2.9, 1.05, "55 client firms\n(45 key units)", fc="#FDEDE3", ec="#D55E00")
box(b2, 4.95, 8.7, 2.5, 1.05, "Testing company\n(controller Cao)")
box(b2, 8.3, 8.7, 2.6, 1.05, "MEE inspection\n→ case referral", fc="#F3F3F3", ec="#666666")
box(b2, 4.95, 6.6, 2.7, 0.8, "Business head Qian", fs=5.8)
box(b2, 2.0, 4.5, 2.1, 0.9, "Sampling staff\n('air sampling')", fs=5.5)
box(b2, 4.95, 4.5, 2.1, 0.9, "Analysis staff\n(back-calculated)", fs=5.5)
box(b2, 7.9, 4.5, 2.1, 0.9, "Report signers\n(quality/technical)", fs=5.5)
box(b2, 4.95, 1.6, 9.4, 1.5, "Detection: MEE inspection (Jul 2023)\n85 false reports / 55 firms / ¥1,579,003 fees\nCompany fined ¥1,000,000; 3 managers 2y3m–1y6m\nPrior penalties Nov 2021, Sep 2022; certificate revoked 2024", fc="#FFF7D6", ec="#B8A100", fs=5.5)
arrow(b2, (3.2, 8.7), (3.7, 8.7), color="#0072B2", lw=1.0); arrow(b2, (6.2, 8.7), (7.0, 8.7), color="#666666")
arrow(b2, (4.95, 8.15), (4.95, 7.0)); [arrow(b2, (4.95, 6.2), (x, 4.95)) for x in (2.0, 4.95, 7.9)]
b2.text(3.45, 9.85, "¥1,579,003 fees\n(≈¥18,576 per report)", ha="center", fontsize=5.8, color="#0072B2")
b2.text(6.65, 9.85, "referred", ha="center", fontsize=5.6, color="#666666")
save(fig, "Fig2_supply_chains")
print("Fig1, Fig2 written")
