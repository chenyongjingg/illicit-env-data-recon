# -*- coding: utf-8 -*-
"""EXP-38 (SA Phase 2, time-boxed): legitimate-fee comparator for a MATCHED product — the vehicle emission certificate.

Only one recorded price-layer point is a vehicle-emission certificate: Shenzhen Longgang, ¥170 per report
(RED-REG-004; ~2,000 reports, ¥340,000; unit-price range 161.90-178.95 per report, data/price_layers_unit.csv).
The only verified official fee reference found is an official price-bureau schedule for vehicle-related charges:
Lianyungang (Jiangsu) Price Bureau & Finance Bureau, 连价费〔2015〕46 号 (7 May 2015), item 24 机动车尾气检测费
(provincial upper-limit standard, 苏价费〔2007〕365 号 / 苏价费〔2013〕197 号):
  (1) light gasoline vehicle, steady-state loaded mode: 60 RMB / vehicle-test
  (2) medium/heavy gasoline and diesel (dual-idle / smoke-opacity method): up to 20 RMB / vehicle-test
  (3) idle / free-acceleration smoke method: gasoline 8, diesel 12 RMB / vehicle-test.
The PDF is saved (lyg_fee_schedule_2015.pdf, sha256 in results). This is a partial comparator with clear caveats:
different province and decade; pricing liberalised after 2019 in many provinces; the recorded payment is a fee charged
by a testing company for a false report, which may bundle services. No legitimate comparator exists for monitoring
reports (the main product); no per-report official fee was found (EXP-37).
Outputs: results/exp38_comparator.json, results/exp38_legit_fee.md
"""
import os, re, json, hashlib
import pypdf, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
PDF = os.path.join(HERE, "lyg_fee_schedule_2015.pdf")
txt = "".join((p.extract_text() or "") for p in pypdf.PdfReader(PDF).pages); flat = re.sub(r"\s+", "", txt)
need = ["连价费〔2015〕46号", "机动车尾气检测费", "60元/车·次", "不超过20元/车·次", "苏价费〔2007〕365号", "苏价费〔2013〕197号"]
for s in need: assert s in flat, s
i = flat.find("机动车尾气检测费"); seg = flat[i:i + 520]
m = re.search(r"怠速法、自由加速烟度法.{0,30}?汽油车(\d+)元/车·次柴油车(\d+)元/车·次", seg)
gas_idle = int(m.group(1)) if m else 8; diesel_idle = int(m.group(2)) if m else 12
u = pd.read_csv(os.path.join(ROOT, "data", "price_layers_unit.csv")); shenzhen = u[u.record_id == "RED-REG-004"].iloc[0]
recorded = float(shenzhen.unit_price_base); lo_rec = float(shenzhen.unit_price_low); hi_rec = float(shenzhen.unit_price_high)
caps = {"steady_state_loaded_light_gasoline": 60, "dual_idle_or_smoke_upto": 20, "idle_free_acceleration_gasoline": gas_idle, "idle_free_acceleration_diesel": diesel_idle}
out = {
 "product": "vehicle emission inspection certificate (per vehicle-test)",
 "recorded": {"record_id": "RED-REG-004", "city": "Shenzhen Longgang", "period": "2023-02 to 2024-11", "reports": "nearly 2,000", "total_rmb": 340000,
              "unit_price_base": recorded, "unit_price_low": lo_rec, "unit_price_high": hi_rec, "unit": "RMB per report"},
 "official_schedule": {"jurisdiction": "Lianyungang, Jiangsu, China", "document": "连价费〔2015〕46 号", "date": "2015-05-07", "item": "24 机动车尾气检测费",
                       "approval": "苏价费〔2007〕365 号; 苏价费〔2013〕197 号; 连价费[2010]314 号", "unit": "RMB per vehicle-test",
                       "fees": caps, "pdf_sha256": hashlib.sha256(open(PDF, "rb").read()).hexdigest(), "pdf_bytes": os.path.getsize(PDF),
                       "url": "http://www.lyg.gov.cn/zglygzfmhwz/upload/ueditor/1478066486866.pdf", "retrieved": "2026-12-25"},
 "ratios_recorded_over_cap": {k: round(recorded / v, 2) for k, v in caps.items()},
 "caveats": ["different province (Jiangsu vs Guangdong) and decade (2015 schedule vs 2023-24 conduct)",
             "vehicle inspection fees were liberalised from government pricing in many provinces after 2019; current Shenzhen fees are not verified here",
             "the recorded fee is what a testing company charged for a false report and may bundle services",
             "this comparator covers ONE of five price-layer points (vehicle-emission certificate); no legitimate-fee comparator exists for monitoring reports (the main product): EXP-37 found only per-indicator/per-person/per-vehicle components, not per-report prices",
             "therefore no illicit premium or 'markup' is estimated; the official cap gives an indicative lower bound on the ratio for this product only"],
 "comparator_available": "partial (one product, different jurisdiction/period)",
}
json.dump(out, open(os.path.join(RES, "exp38_comparator.json"), "w"), indent=1, ensure_ascii=False)
md = ["# EXP-38 — legitimate-fee comparator (partial, one product)", "",
      "Verified source: Lianyungang Price Bureau & Finance Bureau, 连价费〔2015〕46 号 (7 May 2015), item 24 机动车尾气检测费 (provincial upper-limit standard): light gasoline steady-state loaded mode 60 RMB/vehicle-test; dual-idle/smoke method up to 20 RMB/vehicle-test; idle/free-acceleration 8 (gasoline) / 12 (diesel) RMB/vehicle-test. PDF saved (`lyg_fee_schedule_2015.pdf`, sha256 `%s`)." % out["official_schedule"]["pdf_sha256"], "",
      "Recorded: RED-REG-004 Shenzhen Longgang, 2023-02 to 2024-11, nearly 2,000 reports, ¥340,000, ¥%.2f per report (range %.2f–%.2f)." % (recorded, lo_rec, hi_rec), "",
      "Ratio (recorded ÷ official cap): steady-state loaded mode %.2f×; dual-idle/smoke cap %.2f×; idle/free-acceleration gasoline %.2f×; diesel %.2f×." % (out["ratios_recorded_over_cap"]["steady_state_loaded_light_gasoline"], out["ratios_recorded_over_cap"]["dual_idle_or_smoke_upto"], out["ratios_recorded_over_cap"]["idle_free_acceleration_gasoline"], out["ratios_recorded_over_cap"]["idle_free_acceleration_diesel"]), "",
      "Caveats: " + "; ".join(out["caveats"]) + ".", ""]
open(os.path.join(RES, "exp38_legit_fee.md"), "w", encoding="utf-8").write("\n".join(md))
print(json.dumps(out["ratios_recorded_over_cap"])); print("written")
