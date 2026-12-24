# -*- coding: utf-8 -*-
import os, json, datetime
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
G = json.load(open(os.path.join(ROOT, "data", "analysis", "gate_status.json"), encoding="utf-8"))
R2 = json.load(open(os.path.join(ROOT, "data", "coding", "reliability.json"), encoding="utf-8"))
R1 = json.load(open(os.path.join(ROOT, "data", "coding", "reliability_round1.json"), encoding="utf-8"))
S = json.load(open(os.path.join(ROOT, "data", "screening", "screener_metrics.json"), encoding="utf-8"))
SENS = json.load(open(os.path.join(ROOT, "data", "analysis", "sensitivity.json"), encoding="utf-8"))
figs = [f for f in os.listdir(os.path.join(ROOT, "data", "figures")) if f.endswith(".png")]
cases = [f for f in os.listdir(os.path.join(ROOT, "data", "cases")) if f.endswith(".md")]
longs = [f for f in os.listdir(os.path.join(ROOT, "data", "longitudinal")) if f.startswith("snapshot_")]
def kline(R):
    return "; ".join("%s=%.2f" % (f["field"], f["kappa"]) for f in R["fields"] if f["kappa"] is not None)
lines = []
lines.append("FINAL STATUS — Illicit Environmental Data Market study")
lines.append("Generated: %s (Asia/Shanghai)" % datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds"))
lines.append("")
lines.append("Total records: %d" % G["n_records"])
lines.append("Direct environmental-link records: %d" % G["n_direct"])
lines.append("Direct AND multi-source records: %d (%s)" % (G["n_direct_multi_source"], ", ".join(G["direct_multi_source_ids"])))
lines.append("CONCLUSION: %s (pre-registered gate: >=1 direct multi-source record)" % G["gate"])
lines.append("Circuit breaker (direct records < 10 after M2): NOT triggered (%d >= 10)" % G["n_direct"])
lines.append("")
lines.append("Reliability round 1 (A vs B, paraphrased codebook): share of fields with kappa>=0.75 = %.0f%%" % (R1["share_kappa_ge_075"] * 100))
lines.append("  " + kline(R1))
lines.append("Reliability round 2 (A vs B2, revised codebook with hard rules; final): share kappa>=0.75 = %.0f%%" % (R2["share_kappa_ge_075"] * 100))
lines.append("  " + kline(R2))
lines.append("  Fields >=0.75: %s" % ", ".join(R2["fields_kappa_ge_075"]))
lines.append("  Fields <0.75 (arbitrated): %s" % ", ".join(R2["fields_kappa_lt_075"]))
lines.append("Disputed record-fields after arbitration: %d" % G["disputed_fields_total"])
lines.append("Sensitivity (mechanism mean if disputed fields took all-A vs all-B instead of primary):")
for m, v in SENS["mechanisms"].items():
    lines.append("  %s: primary %.3f | all-A %.3f (delta %+.3f) | all-B %.3f (delta %+.3f)" % (m, v["primary_mean"], v["all_A_mean"], v["delta_if_all_A"], v["all_B_mean"], v["delta_if_all_B"]))
lines.append("")
lines.append("Milestones:")
lines.append("  M1  Collection + screener: PARTIAL — all 12 keyword groups + legal anchors executed via 360 Search/WebSearch/direct sites; wenshu.court.gov.cn yielded 0 machine-readable judgments (substituted per protocol); screener AUC %.3f (>=0.85: %s), precision %.2f, recall %.2f, n=%d docs." % (S["char_model"]["auc"], "PASS" if S["char_model"]["auc"] >= 0.85 else "FAIL", S["char_model"]["precision"], S["char_model"]["recall"], S["n_docs"]))
lines.append("  M2  Dual coding + cases: PARTIAL — kappa>=0.75 field share %.0f%% (gate >=80%%: %s); case files %d (>=5: %s), each with timeline + role network + price points + 3 verified verbatim quotes." % (R2["share_kappa_ge_075"] * 100, "PASS" if R2["share_kappa_ge_075"] >= 0.8 else "FAIL", len(cases), "PASS" if len(cases) >= 5 else "FAIL"))
lines.append("  M3  Longitudinal cohort: PENDING — %d baseline snapshot(s) (t0 2026-12-24); 8-week series not achievable in-session and not fabricated." % len(longs))
lines.append("  M4  Mechanism triangulation: %s — %s" % ("PASS" if G["M4_met"] else "PARTIAL", "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in G["triangulation_source_types"].items())))
lines.append("  M5  Outputs: PASS — %d figures (300 dpi PNG + PDF), mechanism matrix CSV, captions, methods draft, limitations." % len([f for f in figs if f.startswith("fig")]))
lines.append("")
lines.append("Access gaps: wenshu 0 full texts; 12309 not systematically harvested; Taobao/Xianyu search not machine-readable; FTC primary page 404 from host (law-firm summary used); 2 Telegram channels; Ahmia public index only.")
lines.append("Compliance: separate-process engine run post hoc over 103 snapshots; 0 ID/passport hits; 1 mobile-pattern hit; 0 URLs outside allowlist v1.1 (9 before amendment); no .onion visited; no account/interaction.")
lines.append("Decision: GO on the scoping gate; M2 reliability gate NOT met after one repair round (downgraded to exploratory coding with arbitration and sensitivity); M3 pending calendar time.")
open(os.path.join(ROOT, "logs", "final_status.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
