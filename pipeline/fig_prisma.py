# -*- coding: utf-8 -*-
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
OUT = os.path.join(ROOT, "manuscript_ns", "figures"); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7, "pdf.fonttype": 42})
fig, ax = plt.subplots(figsize=(7.4, 5.4)); ax.set_xlim(0, 12); ax.set_ylim(0, 11); ax.axis("off")
def box(x, y, w, h, text, fc="#EAF0F6", ec="#2C5F8A", fs=6.8, bold=False):
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.02,rounding_size=0.10", fc=fc, ec=ec, lw=0.9))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", linespacing=1.25)
def arrow(x1, y1, x2, y2, ls="-"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color="#444444", lw=1.0, linestyle=ls))
box(6.0, 9.9, 10.6, 1.0, "IDENTIFICATION\nBase corpus: 103 public snapshots retrieved 2026-12-24  |  Expansion: 7 documents\n(MEE batches 4, 12, 13, 20; MEE article; 12309 page; Hebei 2025)", bold=True)
box(4.0, 7.9, 5.6, 0.9, "SCREENING\n72 usable documents (HTTP 200, ≥300 characters)")
box(9.8, 7.9, 3.8, 0.9, "Excluded at screening: 28\n(price lists, search pages,\npolicy texts, duplicates)", fc="#F6EDEA", ec="#8A4B2C")
arrow(4.5, 9.4, 2.8, 8.35); arrow(7.5, 9.4, 9.2, 8.35)
box(4.0, 5.8, 5.6, 0.9, "INCLUDED\n40 coded base records  +  13 expansion cases  =  53 records", fc="#EEF6EA", ec="#3C7A2C")
box(9.8, 5.8, 3.8, 0.9, "Expansion pass\n14 entries → 13 new cases\n+ 1 duplicate refinement", fc="#EEF6EA", ec="#3C7A2C")
arrow(3.6, 7.45, 3.6, 6.25)
arrow(11.75, 9.4, 11.75, 6.25, ls="--"); 
arrow(9.5, 5.35, 6.8, 5.35)
box(6.0, 3.8, 10.6, 0.95, "CODING\nSource-verbatim fields anchored to snapshot quotes (58/58 traceable)  |  interpretive labels LLM-coded (exploratory)\nTraceability registry: validation/claim_traceability.csv", bold=True)
arrow(4.0, 5.35, 4.0, 4.3)
box(6.0, 1.5, 10.6, 0.9, "ACCESS-BLOCKED (not screened, reported as coverage limits)\nwenshu judgment texts (0 retrieved)  |  12309 indictment texts  |  Taobao/Xianyu listings  |  creditchina systematic search", fc="#F3F3F3", ec="#666666")
arrow(4.0, 3.3, 4.0, 1.95)
fig.savefig(os.path.join(OUT, "ED_Fig4_PRISMA.png"), dpi=300); fig.savefig(os.path.join(OUT, "ED_Fig4_PRISMA.pdf")); plt.close(fig)
print("prisma written")
