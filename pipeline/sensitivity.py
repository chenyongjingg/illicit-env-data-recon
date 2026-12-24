# -*- coding: utf-8 -*-
"""Sensitivity of headline summaries to disputed fields: primary (final) vs A-value vs B-value."""
import os, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
RE = [json.loads(l) for l in open(os.path.join(ROOT, "data", "records_final.jsonl"), encoding="utf-8") if l.strip()]
B2 = None
p = os.path.join(ROOT, "data", "coding", "coding_B2.json")
B = {r["record_id"]: r for r in json.load(open(p if os.path.exists(p) else os.path.join(ROOT, "data", "coding", "coding_B.json"), encoding="utf-8"))}
A = {r["record_id"]: r for r in json.load(open(os.path.join(ROOT, "data", "coding", "coding_A.json"), encoding="utf-8"))}
mechs = ["structural", "learning", "demand", "institutional"]
disp = [(r["record_id"], f) for r in RE for f in r["coding_audit"]["disputed_fields"]]
out = {"n_disputed_record_fields": len(disp), "disputed": disp, "mechanisms": {}}
for m in mechs:
    base = sum(r["framework_mechanism_evidence"][m] for r in RE) / len(RE)
    a_vals = []; b_vals = []
    for r in RE:
        rid = r["record_id"]
        a_vals.append(A[rid]["framework_mechanism_evidence"][m] if ("%s" % rid, "mech." + m) in disp else r["framework_mechanism_evidence"][m])
        b_vals.append(B[rid]["framework_mechanism_evidence"][m] if ("%s" % rid, "mech." + m) in disp else r["framework_mechanism_evidence"][m])
    out["mechanisms"][m] = {"primary_mean": round(base, 3), "all_A_mean": round(sum(a_vals) / len(a_vals), 3),
                            "all_B_mean": round(sum(b_vals) / len(b_vals), 3),
                            "delta_if_all_A": round(sum(a_vals) / len(a_vals) - base, 3),
                            "delta_if_all_B": round(sum(b_vals) / len(b_vals) - base, 3)}
json.dump(out, open(os.path.join(ROOT, "data", "analysis", "sensitivity.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out["mechanisms"], ensure_ascii=False, indent=1)); print("disputed record-fields:", len(disp))
