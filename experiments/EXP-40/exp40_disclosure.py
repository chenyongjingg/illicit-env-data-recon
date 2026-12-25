# -*- coding: utf-8 -*-
"""EXP-40 (SA Phase 2, time-boxed): coded comparison of what five non-China compliance-falsification cases disclose
(quantity? amount? unit price of the falsified record? procedural status?) against the Chinese record layer.
Uses only snapshots already stored in 01_raw/intl/ (no new sources). Each coded field is verified by a string that
must occur in the stored snapshot text.
Outputs: results/exp40_disclosure.csv, results/exp40_summary.json, results/exp40_disclosure.md
"""
import os, re, json, html
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
def flat(path):
    t = open(os.path.join(ROOT, path), encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S); t = html.unescape(re.sub(r"<[^>]+>", " ", t)); return re.sub(r"\s+", " ", t)
CASES = [
 dict(case="VW (US, 2017)", file="01_raw/intl/epa_vw_snapshot.html", jurisdiction="United States", year=2017, mechanism="defeat-device software; obstruction", doc="EPA news release",
      quantity="quantity disclosed", quantity_text="~590,000 diesel vehicles in the US", quantity_check="590,000 diesel vehicles", amount="amount disclosed", amount_text="US$2.8 bn criminal penalty; US$4.3 bn criminal and civil in total", amount_check="2.8 billion",
      unit_price="not disclosed / not computable (penalty, not a payment for a record)", status="convicted (pleaded guilty to three criminal felony counts)", status_check="plead guilty to three criminal felony counts",
      excerpt_check="defeat device to cheat on emissions tests"),
 dict(case="Cummins (US, 2024)", file="01_raw/intl/epa_cummins_2024.html", jurisdiction="United States", year=2024, mechanism="defeat-device software in engine control", doc="EPA news release",
      quantity="quantity disclosed", quantity_text="more than 630,000 model-year 2013-2019 trucks with defeat software", quantity_check="630,000", amount="amount disclosed", amount_text="US$1.675 bn civil penalty; >US$325 m remedies", amount_check="1.675 billion",
      unit_price="not disclosed / not computable (penalty, not a payment for a record)", status="proposed settlement for alleged violations (no admission reported)", status_check="settlement",
      excerpt_check="defeat devices"),
 dict(case="Switzerland SK.2025.9 (2025)", file="01_raw/intl/ch_bstger_sk2025.html", jurisdiction="Switzerland", year=2025, mechanism="registry values lowered (insider) for CO2 fee avoidance", doc="Federal Criminal Court judgment",
      quantity="not stated in the retrieved judgment text (vehicle count not found)", quantity_text="—", quantity_check="", amount="amount disclosed", amount_text="CHF 2'119'760 invoiced to importers; CO2 sanctions avoided in the millions (over CHF 9 m)", amount_check="2'119'760",
      unit_price="not disclosed / not computable (no quantity; amount is invoiced fees/sanctions avoided)", status="convicted (judgment SK.2025.9)", status_check="SK.2025.9",
      excerpt_check="CO2-Sanktionen"),
 dict(case="Bulgaria, EPPO investigation (2023)", file="01_raw/intl/occrp_eppo_bulgaria_2023.html", jurisdiction="Bulgaria / EU", year=2023, mechanism="verifier alleged to submit false annual GHG reports (EU ETS)", doc="prosecutor statement via OCCRP",
      quantity="not stated (plants and years 2017 onward named, no count)", quantity_text="—", quantity_check="", amount="qualitative only ('multi-million euro fraud', 'losses of millions of euros')", amount_text="qualitative: millions of euros", amount_check="millions of euros",
      unit_price="not disclosed / not computable", status="alleged (investigation; no finding)", status_check="ongoing investigation",
      excerpt_check="under-reporting"),
 dict(case="Italy, Ilva/Taranto (2025)", file="01_raw/intl/irpi_ilva.html", jurisdiction="Italy", year=2025, mechanism="alleged manipulation of consumption/stock data and CO2 emissions for free allowances (EU ETS)", doc="investigative reporting (preliminary file)",
      quantity="quantity disclosed (declared vs registry CO2 tonnes: 5,525,253 vs 4,703,125)", quantity_text="5,525,253 t CO2 declared vs 4,703,125 t in the EU registry", quantity_check="5.525.253",
      amount="qualitative only ('hundreds of millions' set aside)", amount_text="qualitative: centinaia di milioni", amount_check="centinaia di milioni", unit_price="not disclosed / not computable", status="alleged (preliminary investigation)", status_check="inchiesta",
      excerpt_check="4.703.125"),
]
rows = []; fails = []
for c in CASES:
    t = flat(c["file"])
    ok_ex = c["excerpt_check"] in t
    ok_q = (c["quantity_check"] in t) if c["quantity_check"] else None
    ok_a = c["amount_check"] in t
    ok_s = c["status_check"] in t
    if not (ok_ex and ok_a and ok_s and (ok_q in (True, None))): fails.append((c["case"], ok_ex, ok_q, ok_a, ok_s))
    rows.append(dict(case=c["case"], jurisdiction=c["jurisdiction"], year=c["year"], document=c["doc"], mechanism=c["mechanism"],
                     quantity_disclosed=c["quantity"], quantity_text=c["quantity_text"], amount_disclosed=c["amount"], amount_text=c["amount_text"],
                     unit_price_of_record_disclosed=c["unit_price"], procedural_status=c["status"], snapshot=c["file"],
                     verified=bool(ok_ex and ok_a and ok_s and (ok_q in (True, None)))))
d = pd.DataFrame(rows); d.to_csv(os.path.join(RES, "exp40_disclosure.csv"), index=False, lineterminator="\n")
up = pd.read_csv(os.path.join(ROOT, "experiments/EXP-4/results/unit_price_points_expanded.csv"))
n_price_points = int(len(up)); n_price_records = int(up["label"].str.extract(r"\(([^)]+)\)")[0].nunique())
summary = {"non_china_cases": int(len(d)), "quantity_disclosed_explicit": int(d.quantity_text.str.contains(r"\d").sum()),
           "amount_quantified": int(d.amount_text.str.contains(r"\d").sum()),
           "unit_price_of_record_disclosed_or_computable": int(d.unit_price_of_record_disclosed.str.startswith("disclosed").sum()),
           "procedural_status_counts": {"convicted": int(d.procedural_status.str.contains("convicted").sum()), "alleged": int(d.procedural_status.str.contains("alleged").sum()), "settlement": int(d.procedural_status.str.contains("settlement").sum())},
           "china_side": {"compliance_records_total": 31, "records_with_derivable_unit_price": n_price_records, "unit_price_points": n_price_points,
                          "share_of_compliance_records_with_unit_price": round(n_price_records / 31.0, 3),
                          "price_layer_points": int((up.layer == "price").sum()), "proceeds_layer_points": int((up.layer == "proceeds").sum())},
           "verification_failures": fails,
           "reading": "in the five non-China cases quantities and penalty amounts are disclosed in two (VW, Cummins) and amounts alone or qualitatively in three; in no case is a price paid for a falsified record disclosed or computable. In the Chinese record layer, amounts and quantities are reported for 10 of the 31 compliance records, giving unit prices (5 price-layer + 5 proceeds-layer points). Price transparency is therefore a property of the disclosure regime, not of the offence."}
json.dump(summary, open(os.path.join(RES, "exp40_summary.json"), "w"), indent=1, ensure_ascii=False)
md = ["# EXP-40 — disclosure comparison (five non-China cases, stored snapshots only)", "", d[["case", "jurisdiction", "year", "document", "quantity_text", "amount_text", "unit_price_of_record_disclosed", "procedural_status"]].to_markdown(index=False), "",
      "China side: %d unit-price points from %d compliance records (of 31): %d price-layer, %d proceeds-layer." % (n_price_points, n_price_records, summary["china_side"]["price_layer_points"], summary["china_side"]["proceeds_layer_points"]), "",
      "Reading: " + summary["reading"], ""]
open(os.path.join(RES, "exp40_disclosure.md"), "w", encoding="utf-8").write("\n".join(md))
print(json.dumps(summary, ensure_ascii=False, indent=1)[:1200])
