# -*- coding: utf-8 -*-
"""ED Fig. 1: supply-chain network from coded fields only (base records + expansion cases).
Nodes: actor type x chain tier (base) and asset type; edges: co-occurrence within a record. No new facts introduced."""
import os, json, csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
OUT = os.path.join(ROOT, "manuscript_ns", "figures"); os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 6.5, "pdf.fonttype": 42, "savefig.bbox": "tight"})
R = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]
EXP = list(csv.DictReader(open(os.path.join(ROOT, "data", "expansion_records.csv"), encoding="utf-8")))
EXP = [e for e in EXP if e["exp_id"] != "EXP-R09"]
# nodes: tier (3) x actor type (4); asset type (5); edges record-wise between tier-node and asset-node
G = nx.Graph(); edge_w = {}
tiers = ["acquisition", "processing", "monetization"]; atypes = ["insider", "vendor", "broker", "unknown"]
assets = ["environmental_monitoring", "location_trace", "gis_layer", "remote_sensing", "other"]
for r in R:
    tn = (r["chain_tier"], r["actors"]["type"]); an = ("asset", r["asset_type"])
    G.add_node(tn); G.add_node(an)
    k = frozenset([tn, an]); edge_w[k] = edge_w.get(k, 0) + 1
for e in EXP:
    tn = ("processing", "vendor"); an = ("asset", e["asset_type"])
    G.add_node(tn); G.add_node(an); k = frozenset([tn, an]); edge_w[k] = edge_w.get(k, 0) + 1
pos = {}
for i, t in enumerate(tiers):
    for j, a in enumerate(atypes):
        if (t, a) in G: pos[(t, a)] = (i * 1.0, 1.6 - j * 1.1)
for i, a in enumerate(assets):
    if ("asset", a) in G: pos[("asset", a)] = (3.2, 1.8 - i * 0.9)
fig, ax = plt.subplots(figsize=(6.6, 3.6))
for (u, v), w in edge_w.items():
    ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color="#BBBBBB", lw=0.4 + 0.35 * w, alpha=0.55, zorder=1)
for n in G.nodes:
    x, y = pos[n]
    if n[0] == "asset":
        ax.scatter([x], [y], s=60 + 25 * sum(1 for r in R if r["asset_type"] == n[1]) + sum(1 for e in EXP if e["asset_type"] == n[1]) * 25, color="#009E73", alpha=0.8, zorder=3)
        ax.text(x + 0.12, y, n[1].replace("_", " "), fontsize=5.8, va="center")
    else:
        cnt = sum(1 for r in R if r["chain_tier"] == n[0] and r["actors"]["type"] == n[1]) + (len(EXP) if n == ("processing", "vendor") else 0)
        ax.scatter([x], [y], s=50 + 30 * cnt, color="#0072B2", alpha=0.8, zorder=3)
        ax.text(x, y - 0.22, "%s, %s\n(n=%d)" % (n[0][:5] + ".", n[1], cnt), fontsize=5.2, ha="center", va="top")
for i, t in enumerate(tiers): ax.text(i * 1.0, 2.25, t, ha="center", fontsize=7, fontweight="bold")
ax.text(3.2, 2.25, "asset type", ha="center", fontsize=7, fontweight="bold")
ax.set_xlim(-0.7, 4.6); ax.set_ylim(-2.1, 2.5); ax.axis("off")
ax.set_title("Supply-chain co-occurrence from coded fields (n = 53 records; edge width = co-occurrence)", loc="left", fontsize=7.4)
fig.savefig(os.path.join(OUT, "ED_Fig1_supply_network.png"), dpi=600); fig.savefig(os.path.join(OUT, "ED_Fig1_supply_network.pdf")); plt.close(fig)
print("ED Fig2 written")
