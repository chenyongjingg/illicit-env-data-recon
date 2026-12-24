# -*- coding: utf-8 -*-
"""Dual-coder agreement, Cohen's kappa (weighted for ordinal), arbitration input builder, final merge."""
import os, json, sys
import numpy as np
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
C = os.path.join(ROOT, "data", "coding")
A = {r["record_id"]: r for r in json.load(open(os.path.join(C, "coding_A.json"), encoding="utf-8"))}
B1 = {r["record_id"]: r for r in json.load(open(os.path.join(C, "coding_B.json"), encoding="utf-8"))}
B2p = os.path.join(C, "coding_B2.json")
B = {r["record_id"]: r for r in json.load(open(B2p, encoding="utf-8"))} if os.path.exists(B2p) else B1
ROUND = "round2 (A vs B2)" if os.path.exists(B2p) else "round1 (A vs B)"
ids = sorted(set(A) & set(B))

def get(r, f):
    if f == "actors.type": return r["actors"]["type"]
    if f == "actors.role": return r["actors"]["role"]
    if f.startswith("mech."): return r["framework_mechanism_evidence"][f.split(".")[1]]
    return r[f]

FIELDS = ["asset_type", "transaction_role", "chain_tier", "evidence_of_environmental_link",
          "actors.type", "cross_validation_status",
          "mech.structural", "mech.learning", "mech.demand", "mech.institutional"]
FREE = ["price_or_quantity", "actors.role"]

def kappa(a, b, weights=None):
    cats = sorted(set(a) | set(b), key=str)
    idx = {c: i for i, c in enumerate(cats)}
    k = len(cats)
    O = np.zeros((k, k))
    for x, y in zip(a, b):
        O[idx[x], idx[y]] += 1
    n = O.sum()
    if k == 1: return 1.0, 1.0
    E = np.outer(O.sum(1), O.sum(0)) / n
    if weights == "linear":
        W = 1.0 - np.abs(np.subtract.outer(np.arange(k), np.arange(k))) / (k - 1)
        po = (W * O).sum() / n; pe = (W * E).sum() / n
    else:
        po = np.trace(O) / n; pe = np.trace(E) / n
    ka = (po - pe) / (1 - pe) if pe < 1 else 1.0
    return float(ka), float(po)

def compute(AA, BB):
    rows = []
    for f in FIELDS:
        a = [get(AA[i], f) for i in ids]; b = [get(BB[i], f) for i in ids]
        w = "linear" if f.startswith("mech.") else None
        k, po = kappa(a, b, w)
        dis = [i for i in ids if get(AA[i], f) != get(BB[i], f)]
        rows.append({"field": f, "kappa": round(k, 3), "agreement": round(po, 3), "n": len(ids),
                     "n_disagree": len(dis), "disagree_ids": dis, "gate_pass_075": k >= 0.75})
    for f in FREE:
        a = [str(get(AA[i], f)) for i in ids]; b = [str(get(BB[i], f)) for i in ids]
        po = float(np.mean([x == y for x, y in zip(a, b)]))
        rows.append({"field": f, "kappa": None, "agreement": round(po, 3), "n": len(ids),
                     "n_disagree": sum(x != y for x, y in zip(a, b)),
                     "disagree_ids": [i for i, x, y in zip(ids, a, b) if x != y], "gate_pass_075": None})
    nk = sum(1 for r in rows if r["gate_pass_075"] is not None)
    return {"n_records": len(ids), "round": ROUND, "fields": rows,
            "fields_kappa_ge_075": [r["field"] for r in rows if r["gate_pass_075"]],
            "fields_kappa_lt_075": [r["field"] for r in rows if r["gate_pass_075"] is False],
            "share_kappa_ge_075": round(sum(1 for r in rows if r["gate_pass_075"]) / nk, 3)}

rep = compute(A, B)
json.dump(rep, open(os.path.join(C, "reliability.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
r1 = compute(A, B1); r1["round"] = "round1 (A vs B)"
json.dump(r1, open(os.path.join(C, "reliability_round1.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# arbitration input: disagreements on fields with kappa < 0.75
need = [r for r in rep["fields"] if r["gate_pass_075"] is False]
arb = {}
for r in need:
    f = r["field"]
    for rid in r["disagree_ids"]:
        arb.setdefault(rid, {})[f] = {"A": get(A[rid], f), "B": get(B[rid], f)}
json.dump({"round": ROUND, "fields": [r["field"] for r in need], "items": arb},
          open(os.path.join(C, "arbitration_input.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("round:", ROUND, "| records:", len(ids))
for r in rep["fields"]:
    print("  %-32s kappa=%-6s agree=%-5s disagree=%d" % (r["field"], r["kappa"], r["agreement"], r["n_disagree"]))
print("kappa>=0.75 share:", rep["share_kappa_ge_075"], "| below:", rep["fields_kappa_lt_075"])
print("arbitration items:", sum(len(v) for v in arb.values()), "across", len(arb), "records")
