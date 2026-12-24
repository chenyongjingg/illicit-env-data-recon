# -*- coding: utf-8 -*-
"""Agreement between human coders and between humans and LLM coders.

Usage:
  python kappa_human_llm.py                      # auto-discovers human_coding/coding_coder*.csv
  python kappa_human_llm.py coder1.csv coder2.csv
Human coding sheets: columns = coding_sheet_template.csv (one row per record per coder).
LLM references: data/coding/coding_A.json, coding_B2.json, records_final.jsonl (consensus).
Outputs: human_coding/reliability_human.json + printed table.
"""
import os, sys, json, glob, itertools
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["asset_type","transaction_role","chain_tier","evidence_of_environmental_link","actors_type",
          "cross_validation_status","structural","learning","demand","institutional"]
FREE = ["price_or_quantity","actors_role"]
ORDINAL = {"structural","learning","demand","institutional"}

def kappa(a, b, weights=None):
    cats = sorted(set(a) | set(b)); idx = {c:i for i,c in enumerate(cats)}; k = len(cats)
    if k == 1: return 1.0, 1.0
    O = np.zeros((k,k))
    for x,y in zip(a,b): O[idx[x],idx[y]] += 1
    n = O.sum(); E = np.outer(O.sum(1), O.sum(0))/n
    if weights == "linear":
        W = 1.0 - np.abs(np.subtract.outer(np.arange(k), np.arange(k)))/(k-1)
        po = (W*O).sum()/n; pe = (W*E).sum()/n
    else:
        po = np.trace(O)/n; pe = np.trace(E)/n
    ka = (po-pe)/(1-pe) if pe < 1 else 1.0
    return float(ka), float(po)

def read_csv(path):
    import csv
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    d = {r["record_id"]: r for r in rows if r.get("record_id")}
    return d

def load_llm():
    p = os.path.join(ROOT, "data", "coding", "coding_B2.json")
    if not os.path.exists(p): p = os.path.join(ROOT, "data", "coding", "coding_B.json")
    B = {r["record_id"]: r for r in json.load(open(p, encoding="utf-8"))}
    A = {r["record_id"]: r for r in json.load(open(os.path.join(ROOT, "data", "coding", "coding_A.json"), encoding="utf-8"))}
    def flat(r):
        return {"asset_type": r["asset_type"], "transaction_role": r["transaction_role"], "chain_tier": r["chain_tier"],
                "evidence_of_environmental_link": r["evidence_of_environmental_link"],
                "actors_type": r["actors"].get("type", r["actors"].get("actors_type","")),
                "cross_validation_status": r["cross_validation_status"],
                "structural": r["framework_mechanism_evidence"]["structural"], "learning": r["framework_mechanism_evidence"]["learning"],
                "demand": r["framework_mechanism_evidence"]["demand"], "institutional": r["framework_mechanism_evidence"]["institutional"],
                "price_or_quantity": r.get("price_or_quantity",""), "actors_role": r["actors"].get("role","")}
    return {"A": {k: flat(v) for k,v in A.items()}, "B": {k: flat(v) for k,v in B.items()}}

def col(row, f):
    v = row.get(f, "")
    if f in ORDINAL:
        try: return int(float(v))
        except Exception: return v
    return (v or "").strip()

def compare(h1, h2, name):
    ids = sorted(set(h1) & set(h2)); out = []
    for f in FIELDS + FREE:
        a = [col(h1[i], f) for i in ids]; b = [col(h2[i], f) for i in ids]
        if f in FREE:
            po = float(np.mean([x==y for x,y in zip(a,b)])) if ids else None
            out.append({"field": f, "kappa": None, "agreement": round(po,3) if po is not None else None, "n": len(ids)})
        else:
            k, po = kappa(a, b, "linear" if f in ORDINAL else None)
            out.append({"field": f, "kappa": round(k,3), "agreement": round(po,3), "n": len(ids)})
    return {"pair": name, "n_records": len(ids), "fields": out}

def main():
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "human_coding", "coding_coder*.csv")))
    files = [f for f in files if os.path.basename(f) != "coding_sheet_template.csv"]
    if not files:
        print("No human coding sheets found (human_coding/coding_coder*.csv).")
        print("The two human coders have not yet coded; run this script after double coding to obtain human-human and human-LLM kappa.")
        llm = load_llm()
        rep = {"status": "pending human coding", "llm_pair_reference": compare(llm["A"], llm["B"], "LLM A vs LLM B2")}
        json.dump(rep, open(os.path.join(ROOT, "human_coding", "reliability_human.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        for r in rep["llm_pair_reference"]["fields"]:
            print("  LLM A vs B2 %-32s kappa=%s agree=%s" % (r["field"], r["kappa"], r["agreement"]))
        return
    sheets = {os.path.basename(f): read_csv(f) for f in files}
    llm = load_llm(); res = {"pairs": []}
    for (n1, s1), (n2, s2) in itertools.combinations(sheets.items(), 2):
        res["pairs"].append(compare(s1, s2, "human: %s vs %s" % (n1, n2)))
    for n, s in sheets.items():
        for lname, l in llm.items():
            res["pairs"].append(compare(s, l, "human %s vs LLM %s" % (n, lname)))
    json.dump(res, open(os.path.join(ROOT, "human_coding", "reliability_human.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for p in res["pairs"]:
        print("==", p["pair"], "n=", p["n_records"])
        for r in p["fields"]:
            print("   %-32s kappa=%-6s agree=%s" % (r["field"], r["kappa"], r["agreement"]))

if __name__ == "__main__":
    main()
