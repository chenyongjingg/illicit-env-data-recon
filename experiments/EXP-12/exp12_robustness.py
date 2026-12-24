# -*- coding: utf-8 -*-
"""EXP-12: LLM-coding robustness across prompt/codebook variants (Coders A, B, B2, D; same model family).
Computes pairwise Cohen's kappa (linear-weighted for mechanism scores), pairwise agreement, Fleiss' kappa
(4 raters) and the modal agreement rate per field. No human coding is included."""
import os, json, itertools
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
FIELDS = ["asset_type", "transaction_role", "chain_tier", "evidence_of_environmental_link", "actors.type", "cross_validation_status",
          "mech.structural", "mech.learning", "mech.demand", "mech.institutional"]
ORD = {"mech.structural", "mech.learning", "mech.demand", "mech.institutional"}
def load(name):
    d = {r["record_id"]: r for r in json.load(open(os.path.join(ROOT, "data", "coding", name), encoding="utf-8"))}
    return d
coders = {"A": load("coding_A.json"), "B": load("coding_B.json"), "B2": load("coding_B2.json")}
pd_path = os.path.join(ROOT, "data", "coding", "coding_D.json")
if os.path.exists(pd_path): coders["D"] = load("coding_D.json")
ids = sorted(set.intersection(*[set(v) for v in coders.values()]))
def get(r, f):
    if f == "actors.type": return r["actors"]["type"]
    if f.startswith("mech."): return r["framework_mechanism_evidence"][f.split(".")[1]]
    return r[f]
def kappa(a, b, w=None):
    cats = sorted(set(a) | set(b)); idx = {c: i for i, c in enumerate(cats)}; k = len(cats)
    if k == 1: return 1.0
    O = np.zeros((k, k))
    for x, y in zip(a, b): O[idx[x], idx[y]] += 1
    n = O.sum(); E = np.outer(O.sum(1), O.sum(0)) / n
    if w == "linear":
        W = 1 - np.abs(np.subtract.outer(np.arange(k), np.arange(k))) / (k - 1); po = (W * O).sum() / n; pe = (W * E).sum() / n
    else: po = np.trace(O) / n; pe = np.trace(E) / n
    return float((po - pe) / (1 - pe)) if pe < 1 else 1.0
def fleiss(mat):
    # mat: records x raters, categories pooled
    cats = sorted(set(mat.flatten())); k = len(cats)
    n = mat.shape[1]
    counts = np.array([[np.sum(row == c) for c in cats] for row in mat]); N = len(mat)
    P_i = (np.sum(counts ** 2, axis=1) - n) / (n * (n - 1))
    Pbar = P_i.mean(); p_j = counts.sum(axis=0) / (N * n); Pe = np.sum(p_j ** 2)
    return float((Pbar - Pe) / (1 - Pe)) if Pe < 1 else 1.0
rows = []
for f in FIELDS:
    pairs = {}
    for c1, c2 in itertools.combinations(coders.keys(), 2):
        a = [get(coders[c1][i], f) for i in ids]; b = [get(coders[c2][i], f) for i in ids]
        pairs["%s_%s" % (c1, c2)] = round(kappa(a, b, "linear" if f in ORD else None), 3)
    mat = np.array([[get(coders[c][i], f) for c in coders.keys()] for i in ids])
    modal = np.array([np.bincount(pd.factorize(row)[0]).max() / mat.shape[1] for row in mat])
    rows.append(dict(field=f, n_coders=len(coders), **pairs, fleiss_kappa=round(fleiss(mat), 3), mean_modal_agreement=round(float(modal.mean()), 3)))
df = pd.DataFrame(rows); df.to_csv(os.path.join(HERE, "results", "cross_coder_kappa.csv"), index=False)
json.dump({"coders": list(coders.keys()), "n_records": len(ids), "model_family": "Claude (Anthropic), multiple prompt/codebook variants; cross-family replication not performed",
           "mean_fleiss_kappa": round(float(df.fleiss_kappa.mean()), 3), "min_fleiss": round(float(df.fleiss_kappa.min()), 3),
           "fields_fleiss_ge_075": int((df.fleiss_kappa >= 0.75).sum())}, open(os.path.join(HERE, "results", "headline.json"), "w"), indent=1)
print(df.round(3).to_string(index=False))
