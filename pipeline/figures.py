# -*- coding: utf-8 -*-
"""Publication-style figures (300 dpi PNG + PDF). English labels, colour-blind safe palette."""
import os, json, csv, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
FIG = os.path.join(ROOT, "data", "figures"); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.bbox": "tight"})
PAL = {"court": "#0072B2", "procuratorate": "#56B4E9", "regulator": "#009E73", "news": "#E69F00",
       "darknet_index": "#CC79A7", "telegram": "#D55E00", "academic": "#7F7F7F", "ecommerce": "#999999"}

def load_records():
    fp = os.path.join(ROOT, "data", "records_final.jsonl")
    if os.path.exists(fp):
        return [json.loads(l) for l in open(fp, encoding="utf-8") if l.strip()]
    return json.load(open(os.path.join(ROOT, "data", "coding", "coding_A.json"), encoding="utf-8"))

R = load_records()
META = {m["record_id"]: m for m in json.load(open(os.path.join(ROOT, "data", "records_meta.json"), encoding="utf-8"))}
def st(r): return META[r["record_id"]]["source_type"]

# ---------- Fig 1: mechanism evidence matrix (mechanism x source_type) ----------
mechs = ["structural", "learning", "demand", "institutional"]
sts = ["court", "procuratorate", "regulator", "news", "darknet_index", "telegram", "academic"]
M = np.zeros((len(mechs), len(sts))); N = np.zeros_like(M)
for r in R:
    j = sts.index(st(r))
    for i, m in enumerate(mechs):
        M[i, j] += r["framework_mechanism_evidence"][m]; N[i, j] += 1
Mm = np.divide(M, N, out=np.full_like(M, np.nan), where=N > 0)
fig, ax = plt.subplots(figsize=(7.2, 3.2))
im = ax.imshow(Mm, cmap="YlGnBu", vmin=0, vmax=2, aspect="auto")
ax.set_xticks(range(len(sts))); ax.set_xticklabels([s.replace("_", "\n") for s in sts], fontsize=8)
ax.set_yticks(range(len(mechs))); ax.set_yticklabels([m.capitalize() for m in mechs])
for i in range(len(mechs)):
    for j in range(len(sts)):
        if N[i, j] > 0:
            ax.text(j, i, "%.2f\n(n=%d)" % (Mm[i, j], N[i, j]), ha="center", va="center", fontsize=7,
                    color="white" if Mm[i, j] > 1.2 else "black")
        else:
            ax.text(j, i, "—", ha="center", va="center", fontsize=8, color="#888888")
cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02); cb.set_label("Mean mechanism evidence score (0–2)")
ax.set_title("Mechanism evidence by source type (mean score; n records)", fontsize=10, loc="left")
fig.savefig(os.path.join(FIG, "fig1_mechanism_matrix.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig1_mechanism_matrix.pdf")); plt.close(fig)

# ---------- Fig 2: price landscape ----------
rows = list(csv.DictReader(open(os.path.join(ROOT, "data", "analysis", "prices.csv"), encoding="utf-8")))
cats = {"sale_price": "#0072B2", "testing_fees": "#009E73", "billing_amount": "#009E73", "service_fee": "#56B4E9",
        "illegal_gains": "#E69F00", "illicit_payment": "#CC79A7", "equipment_price": "#999999", "benchmark_price": "#BBBBBB",
        "penalty": "#D55E00", "damage": "#D55E00"}
fig, ax = plt.subplots(figsize=(7.2, 4.0))
assets = ["environmental_monitoring", "location_trace", "gis_layer", "other"]
for i, r in enumerate(rows):
    low = float(r["low_rmb"]); high = float(r["high_rmb"])
    x = assets.index(r["asset_type"]) + np.random.default_rng(i).uniform(-0.18, 0.18)
    col = cats.get(r["category"], "#777777")
    mk = "o" if r["category"] not in ("penalty", "damage") else "x"
    ax.plot([x, x], [low, high], color=col, lw=2, alpha=0.8)
    ax.scatter([x], [low], color=col, s=22, marker=mk, zorder=3)
    ax.scatter([x], [high], color=col, s=22, marker=mk, zorder=3)
ax.set_yscale("log"); ax.set_xticks(range(len(assets))); ax.set_xticklabels([a.replace("_", " ") for a in assets], fontsize=8)
ax.set_ylabel("RMB (log scale)")
handles = [Patch(color="#0072B2", label="sale price"), Patch(color="#009E73", label="testing fees / billing"),
           Patch(color="#56B4E9", label="service fee per order"), Patch(color="#E69F00", label="illegal gains (aggregate)"),
           Patch(color="#CC79A7", label="illicit payment to insider"), Patch(color="#999999", label="equipment / benchmark"),
           plt.Line2D([], [], color="#D55E00", marker="x", ls="", label="penalty / damage (not price)")]
ax.legend(handles=handles, fontsize=6.5, ncol=2, frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1.0))
ax.set_title("Price and value points recorded in coded cases", fontsize=10, loc="left")
fig.savefig(os.path.join(FIG, "fig2_price_landscape.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig2_price_landscape.pdf")); plt.close(fig)

# ---------- Fig 3: market structure network (tiers x roles) ----------
import networkx as nx
tiers = ["acquisition", "processing", "monetization"]
G = nx.DiGraph(); pos = {}
order = {"acquisition": ["insider", "vendor", "unknown"], "processing": ["insider", "vendor", "broker"],
         "monetization": ["vendor", "broker", "insider", "unknown"]}
for ti, t in enumerate(tiers):
    for ri, rk in enumerate(order[t]):
        n = sum(1 for r in R if r["chain_tier"] == t and r["actors"]["type"] == rk)
        if n:
            G.add_node((t, rk), n=n); pos[(t, rk)] = (ti * 2.4, 2.0 - ri * 1.0)
fig, ax = plt.subplots(figsize=(7.2, 4.0))
for (t, lab), data in list(G.nodes(data=True)):
    x, y = pos[(t, lab)]
    ax.scatter([x], [y], s=90 + 55 * data["n"], color="#0072B2", alpha=0.8, edgecolor="white", zorder=3)
    ax.text(x + 0.16, y, "%s (n=%d)" % (lab, data["n"]), ha="left", va="center", fontsize=8)
for ti, t in enumerate(tiers):
    ax.text(ti * 2.4, 2.55, t, ha="center", fontsize=10, fontweight="bold")
    sub = [r for r in R if r["chain_tier"] == t]
    ax.text(ti * 2.4, -1.35, "records: %d" % len(sub), ha="center", fontsize=8, color="#555555")
ax.set_xlim(-0.9, 5.6); ax.set_ylim(-1.6, 2.85); ax.axis("off")
ax.set_title("Recorded actor roles by chain tier (node size = records; no actor-to-actor edges implied)", fontsize=10, loc="left")
fig.savefig(os.path.join(FIG, "fig3_market_structure.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig3_market_structure.pdf")); plt.close(fig)

# ---------- Fig 5: cases by year and asset type ----------
YEARS = {"RED-CRT-001": 2018, "RED-CRT-002": 2024, "RED-CRT-003": 2025, "RED-CRT-004": 2023, "RED-CRT-005": 2025,
         "RED-CRT-006": 2024, "RED-CRT-007": 2024, "RED-CRT-008": 2025, "RED-CRT-009": 2011, "RED-CRT-010": 2025,
         "RED-CRT-011": 2026, "RED-CRT-012": 2025, "RED-REG-001": 2022, "RED-REG-002": 2024, "RED-REG-003": 2024,
         "RED-REG-004": 2026, "RED-REG-005": 2026, "RED-REG-006": 2025, "RED-REG-007": 2026, "RED-REG-008": 2026,
         "RED-REG-009": 2026, "RED-SEC-001": 2004, "RED-SEC-002": 2024, "RED-SEC-003": 2026, "RED-SEC-004": 2026,
         "RED-SEC-005": 2026, "RED-SEC-006": 2026, "RED-ECM-001": 2026, "RED-ECM-002": 2025, "RED-DRK-007": 2025,
         "RED-DRK-008": 2026, "RED-TLG-001": 2026, "RED-TLG-002": 2026, "RED-INT-001": 2026, "RED-INT-002": 2026,
         "RED-DRK-001": 2026, "RED-DRK-002": 2026, "RED-DRK-003": 2026, "RED-DRK-004": 2026, "RED-DRK-005": 2026}
years = sorted(set(YEARS[r["record_id"]] for r in R))
assets2 = ["environmental_monitoring", "location_trace", "gis_layer", "remote_sensing", "other"]
fig, ax = plt.subplots(figsize=(7.2, 3.2))
bottom = np.zeros(len(years))
cols = {"environmental_monitoring": "#009E73", "location_trace": "#E69F00", "gis_layer": "#0072B2",
        "remote_sensing": "#CC79A7", "other": "#999999"}
for a in assets2:
    vals = np.array([sum(1 for r in R if YEARS[r["record_id"]] == y and r["asset_type"] == a) for y in years])
    ax.bar(range(len(years)), vals, bottom=bottom, color=cols[a], label=a.replace("_", " "), width=0.62)
    bottom += vals
ax.set_xticks(range(len(years))); ax.set_xticklabels([str(y) for y in years], rotation=45, ha="right", fontsize=8)
from matplotlib.ticker import MaxNLocator
ax.yaxis.set_major_locator(MaxNLocator(integer=True))
ax.set_ylabel("Records"); ax.legend(fontsize=6.5, frameon=False, ncol=3, loc="upper left")
ax.set_title("Records by case year and asset type", fontsize=10, loc="left")
fig.savefig(os.path.join(FIG, "fig5_timeline.png"), dpi=300)
fig.savefig(os.path.join(FIG, "fig5_timeline.pdf")); plt.close(fig)

# ---------- Fig 4: reliability (kappa per field) ----------
relp = os.path.join(ROOT, "data", "coding", "reliability.json")
if os.path.exists(relp):
    REL = json.load(open(relp, encoding="utf-8"))
    fl = [f for f in REL["fields"] if f["kappa"] is not None]
    fl = sorted(fl, key=lambda x: x["kappa"])
    fig, ax = plt.subplots(figsize=(7.0, 3.4))
    vals = [f["kappa"] for f in fl]
    bars = ax.barh(range(len(fl)), vals, color=["#009E73" if v >= 0.75 else "#D55E00" for v in vals], height=0.62)
    ax.set_yticks(range(len(fl))); ax.set_yticklabels([f["field"].replace("mech.", "").replace("_", " ") for f in fl], fontsize=8)
    ax.axvline(0.75, color="#333333", ls="--", lw=1)
    ax.text(0.755, len(fl) - 0.4, "gate κ = 0.75", fontsize=7, color="#333333")
    for i, f in enumerate(fl):
        ax.text(max(f["kappa"], 0) + 0.02, i, "κ=%.2f  agree=%.2f" % (f["kappa"], f["agreement"]), va="center", fontsize=7)
    ax.set_xlim(0, 1.18); ax.set_xlabel("Cohen's κ (linear weighted for ordinal mechanism scores)")
    ax.set_title("Inter-coder agreement, round 2 (Encoder A vs Encoder B2, n=%d)" % REL["n_records"], fontsize=10, loc="left")
    fig.savefig(os.path.join(FIG, "fig4_reliability.png"), dpi=300)
    fig.savefig(os.path.join(FIG, "fig4_reliability.pdf")); plt.close(fig)

print("figures written to", FIG)
