# -*- coding: utf-8 -*-
"""Round-3 main-text trim, pass 3: sentence-level deletions/compressions (assert each old occurs exactly once)."""
import io, os, re, sys
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
p = os.path.join(ROOT, "manuscript_ns", "manuscript_ns_template.md")
txt = io.open(p, encoding="utf-8").read()
R = [
 # line 13
 ("When a priority list decides which districts receive cooling infrastructure, the record becomes the operative description of the city, and a district under-estimated in the record is under-funded",
  "When a priority list decides which districts receive cooling infrastructure, a district under-estimated in the record is under-funded"),
 # line 15
 ("Neither literature examines the record that environmental governance itself generates: the monitoring report, the emission certificate and the carbon account. Environmental criminology treats data as evidence about extraction or discharge, not as the object of the offence {{south1998}}; work on algorithmic environmental governance concentrates on state capacity {{zuo2026}}; and the monitoring literature asks whether third-party monitoring and audits improve data quality {{niu2020,zhaoL2021,wangma2024,liu2016,duflo2013,greenstone2022,wang2023}}, without asking what a falsified record costs or who sells it.",
  "Neither literature examines the record that environmental governance itself generates: the monitoring report, the emission certificate and the carbon account. Environmental criminology treats data as evidence about extraction or discharge, not as the object of the offence {{south1998}}; algorithmic governance research concentrates on state capacity {{zuo2026}}; and the monitoring literature asks whether third-party monitoring and audits improve data quality {{niu2020,zhaoL2021,wangma2024,liu2016,duflo2013,greenstone2022,wang2023}}, not what a falsified record costs or who sells it."),
 # line 17
 ("We code 53 public records: 40 documented Chinese cases, two Chinese press investigations of adjacent certification products, and 11 market-index, Telegram, academic or non-China enforcement records (coded years 2011–2026). Four results follow. First, compliance records are traded at quantifiable prices, separated into a price layer (fees, receipts, contract prices) and a proceeds layer (illegal gains).",
  "We code 53 public records: 40 documented Chinese cases, two Chinese press investigations, and 11 market-index, Telegram, academic or non-China enforcement records (coded years 2011–2026). Four results follow. First, compliance records are traded at quantifiable prices, separated into a price layer (fees, receipts, contract prices) and a proceeds layer (illegal gains)."),
 # line 23
 ("These are recorded payments, not an estimated illicit premium; no legitimate-fee counterfactual exists and the sample is enforcement-selected.",
  "These are recorded payments, not an estimated illicit premium."),
 ("issued 85 false reports to 55 clients in seven months; fees of ¥1,579,003 (US$221,061) were treated as illegal gains, ¥18,576 per report",
  "issued 85 false reports to 55 clients; fees of ¥1,579,003 (US$221,061) were treated as illegal gains, ¥18,576 per report"),
 ("(RED-REG-002 {{mee2024b18}}), and because receipts are a lower bound on fees this unit price is an upper bound (¥3,232 if they cover 80% of fees).",
  "(RED-REG-002 {{mee2024b18}}); as receipts are a lower bound on fees, this is an upper bound (¥3,232 if they cover 80% of fees)."),
 ("Further releases add third-party cases without an amount—Anhui Lüshi (EXP-R11 {{mee2022batch4}}), Jiangsu Kunyi (EXP-R12 {{mee2023batch12}})—and two Hebei testing-company cases fined ¥200,000 and ¥165,000 (EXP-R13, EXP-R14 {{hebei2025}}); the same batch reports 269 automatic-monitoring falsification cases nationwide by October 2022, fines above ¥20 million {{mee2023batch12}}.",
  "Further releases add cases without an amount (Anhui Lüshi, EXP-R11 {{mee2022batch4}}; Jiangsu Kunyi, EXP-R12 {{mee2023batch12}}) and two Hebei testing-company cases fined ¥200,000 and ¥165,000 (EXP-R13, EXP-R14 {{hebei2025}}); by October 2022, 269 automatic-monitoring falsification cases had been punished nationwide, fines above ¥20 million {{mee2023batch12}}."),
 # line 25
 (" A 2026 vendor list quotes legal 0.3–0.5 m satellite imagery at ¥500–2,500 per km² {{maisi2026}}; the units differ and we draw no price comparison.", " A 2026 vendor list quotes legal 0.3–0.5 m satellite imagery at ¥500–2,500 per km² {{maisi2026}}; units differ and no price comparison is drawn."),
 ("Carbon accounting shows the value at stake: a consulting contract promised in writing to turn a client's allowance position \"from deficit into surplus\" without changing the accounting rules, amount undisclosed (RED-REG-001 {{mee2022carbon}}); a manager was fined ¥146,000 for prepared coal samples that did not match the coal burned (RED-REG-006).",
  "Carbon accounting shows the value at stake: a consulting contract promised in writing to turn a client's allowance position \"from deficit into surplus\" without changing the accounting rules, amount undisclosed (RED-REG-001 {{mee2022carbon}})."),
 # line 31
 ("detection came from cross-vehicle comparison—online screening for shared \"celebrity\" codes—not from the report, which appeared complete.",
  "detection came from cross-vehicle comparison, not from the report, which appeared complete."),
 # line 33
 ("In Linfen, the demand side was the local environmental bureau: six national air-monitoring stations were interfered with more than 100 times and data were severely distorted on 53 occasions; 16 people were convicted, including the bureau's former director (RED-CRT-001 {{linfen2018}}).",
  "In Linfen, the demand side was the local environmental bureau: six national air-monitoring stations were interfered with more than 100 times and data distorted on 53 occasions; 16 people were convicted, including the bureau's former director (RED-CRT-001 {{linfen2018}})."),
 ("a survey of more than 700 administrative penalty documents in one district found that more than one quarter of over 100 technical-service firms had previously been penalised for data falsification",
  "a survey of more than 700 administrative penalty documents found that more than one quarter of over 100 technical-service firms had previously been penalised for data falsification"),
 # line 35
 ("The remaining records document adjacent configurations (location and geospatial data; unauthorised acquisition or export of environmental and meteorological data), reported separately and not treated as compliance-market prices (Extended Data Table 4).",
  "Adjacent configurations (location and geospatial data; unauthorised acquisition or export of environmental and meteorological data) are reported separately, not as compliance-market prices (Extended Data Table 4)."),
 # line 39
 ("We therefore model compliance-pass perturbations, bracketing the contamination rate by the shares observed in the records (222 of 3,076 reports in Xi'an, 7.2%; 80 of more than 300 reviewed reports in Guangdong Guohuan).",
  "We therefore model compliance-pass perturbations, bracketing the rate by the shares in the records (Xi'an: 222 of 3,076 reports, 7.2%; Guangdong Guohuan: 80 of more than 300 reviewed)."),
 ("the threshold arm relabels over-threshold vulnerable cells to the city's 75th-percentile land-surface temperature (a record made to \"pass\"); the random arm",
  "the threshold arm relabels over-threshold vulnerable cells to the city's 75th-percentile temperature; the random arm"),
 ("Because directional targeting concentrates the dose on vulnerable cells (45–53% of vulnerable cells at 10%, against about 10% under random contamination), two dose-matched controls were added (EXP-22; Fig. 6): the same number of non-vulnerable cells lowered, and the same number of vulnerable cells lowered or raised with random sign.",
  "Because directional targeting concentrates the dose on vulnerable cells (45–53% at 10%, against about 10% under random contamination), two dose-matched controls were added (EXP-22; Fig. 6): the same number of non-vulnerable cells lowered, and the same number of vulnerable cells lowered or raised at random sign."),
 # line 41
 (" The in-sample design gave {{drop10}}% against {{rdrop10}}% ({{drdiff}} pp; Extended Data Table 5), and the archived out-of-fold random-forest model {{exp6_rcv_rf_dir}}% against {{exp6_rcv_rf_rnd}}% (Extended Data Table 9). At matched dose,",
  " The in-sample design gave {{drop10}}% against {{rdrop10}}% ({{drdiff}} pp; Extended Data Table 5). At matched dose,"),
 ("Direction therefore matters at matched vulnerable-cell dose; targeting the vulnerable set accounts for most of the difference between the directional and the all-cell random arm.",
  "Direction matters at matched vulnerable-cell dose; targeting the vulnerable set accounts for most of the gap between the directional and the all-cell random arm."),
 # line 43
 ("Land-surface temperature is strongly spatially autocorrelated (Moran's I = {{moran_nj}}, {{moran_bj}} and {{moran_sh}}), and clean residuals remain clustered (mean residual Moran's I {{moran_resid_rand}} under random folds, {{moran_resid_spat}} under 5-km spatial-block folds).",
  "Land-surface temperature is strongly spatially autocorrelated (Moran's I = {{moran_nj}}, {{moran_bj}} and {{moran_sh}}), and clean residuals remain clustered."),
 (" Ties arose only for ridge in Beijing and Nanjing, where the clean top decile contains very few vulnerable cells (a coarsened-denominator floor effect). At 10% contamination directional dropout rose from {{exp7_delta05}}% at δ = 0.5 °C to {{exp7_delta3}}% at δ = 3 °C (random: {{exp7_delta05_rnd}}% to {{exp7_delta3_rnd}}%). Across the 216 configuration means,",
  " The 15 ties arose only for ridge (Beijing, Nanjing), where the clean top decile contains very few vulnerable cells (a coarsened-denominator floor effect). Across the 216 configuration means,"),
 # line 45
 ("—a dose–response in which precision and recall move together. Corrupting covariates", ". Corrupting covariates"),
 # line 51
 (" At ¥50 per record the net benefit rises to ¥830 per ¥10,000 at 30% coverage; at ¥500 it is near zero (about ¥8 at 10%). Under the uniform rule (misallocation ¥1,277), recovered amounts scale by about 0.8.",
  " At ¥50 the net benefit rises to ¥830 at 30% coverage; at ¥500 it is near zero (¥8 at 10%)."),
 # line 57
 (" The documented integrity threat is located at the compliance layer rather than the training-data layer.", ""),
 # line 61
 ("so these are recorded payments rather than an estimated illicit premium. Dispersed provenance", "so these are recorded payments, not an estimated illicit premium. Dispersed provenance"),
 ("Weak verification: products are technically complete and detection arises from external cross-checks (RED-REG-004; RED-REG-009; RED-CRT-003). Legitimate demand: regulated firms need a passing number to operate. Where all four hold, the records document a priced, recurrent practice—a recorded market—rather than isolated deviance. The four mechanisms also find expression—structural division of labour (RED-CRT-007; RED-REG-005), learning through repeat offending and methods tuned to inspection routines (RED-REG-003; RED-CRT-002; RED-CRT-003), demand from polluters and allowance holders (RED-REG-001; RED-CRT-006), and institutional lag as legal categories were extended in 2017, 2021, 2023 and 2026, with a dedicated monitoring regulation taking effect on 1 January 2026 {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}—but cross-codebook agreement on mechanism scores was low (Fleiss κ 0.31–0.54), so these labels are exploratory and not used as evidence for the main results.",
  "Weak verification: products are technically complete and detection arises from external cross-checks (RED-REG-004; RED-REG-009; RED-CRT-003). Legitimate demand: regulated firms need a passing number to operate. Where all four hold, the records document a priced, recurrent practice—a recorded market—rather than isolated deviance. The four mechanisms also find expression—structural division of labour (RED-CRT-007; RED-REG-005), learning through repeat offending (RED-REG-003; RED-CRT-002; RED-CRT-003), demand from polluters and allowance holders (RED-REG-001; RED-CRT-006), and institutional lag as legal categories were extended in 2017, 2021, 2023 and 2026, a dedicated monitoring regulation taking effect on 1 January 2026 {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}—but cross-codebook agreement on mechanism scores was low (Fleiss κ 0.31–0.54), so these labels are exploratory and not used as evidence for the main results."),
 # line 63
 (" The compliance layer is therefore a plausible, not an observed, entry point for integrity failure in adaptation models; the record is a recorded commodity before it can be a model input.",
  " The compliance layer is therefore a plausible, not an observed, entry point for integrity failure in adaptation models."),
 # line 65
 ("although the five cases differ mechanistically: a global manufacturer built test-detection software into its vehicles (United States, Volkswagen; US$2.8 billion criminal penalty {{epa_vw}}); a second US settlement reached US$1.675 billion in civil penalties for defeat-device software in more than 630,000 trucks (Cummins; alleged violations, proposed settlement {{epa_cummins}}); a state employee lowered CO2 values in a type-approval registry for an importer (Switzerland {{bstger2025}}); and a verification company is alleged to have under-reported emissions for power plants under the EU ETS (Bulgaria, alleged {{occrp2023}}; Italy, Ilva, preliminary {{irpi_ilva}}).",
  "although the five cases differ mechanistically: Volkswagen (United States; US$2.8 billion criminal penalty {{epa_vw}}); Cummins (United States; US$1.675 billion proposed civil penalty, more than 630,000 trucks; alleged violations {{epa_cummins}}); a state employee lowering CO2 values in a type-approval registry (Switzerland {{bstger2025}}); a verification company alleged to have under-reported power-plant emissions under the EU ETS (Bulgaria {{occrp2023}}; Italy, Ilva, preliminary {{irpi_ilva}})."),
 # line 67
 ("Because the yield falls under clustered contamination ({{e14d_res_clu}}%), risk scores should combine residual, uncertainty and spatial signals and be retrained as contamination geometry changes.",
  "Because the yield falls under clustered contamination ({{e14d_res_clu}}%), risk scores should combine residual, uncertainty and spatial signals and be retrained as geometry changes."),
 # line 71
 ("(d) Derived unit prices divide reported totals by reported quantities that are sometimes rounded (Shenzhen \"nearly 2,000\") or lower bounds (Xiamen bank receipts; Pudong \"1,000+\"); the Xi'an amount is a refinement from an official news article; no legitimate-fee counterfactual is available, so the illicit premium is unobserved.",
  "(d) Derived unit prices divide reported totals by quantities that are sometimes rounded (Shenzhen \"nearly 2,000\") or lower bounds (Xiamen bank receipts; Pudong \"1,000+\"); the Xi'an amount is refined from an official news article; no legitimate-fee counterfactual is available, so the illicit premium is unobserved."),
 ("(g) The mapping from a falsified certificate or report to a 1-km training label is assumed; the audit model uses σ = 0.5 °C and τ = 1.5 °C; and the cost–recovery analysis relies on assumed audit costs (¥50–¥500 per record), a 10,000-RMB budget normalisation and linearity of misallocation in contamination rate.",
  "(g) The mapping from a falsified certificate or report to a 1-km training label is assumed; the audit model uses σ = 0.5 °C and τ = 1.5 °C; the cost–recovery analysis relies on assumed audit costs (¥50–¥500 per record), a 10,000-RMB budget normalisation and linearity of misallocation in contamination rate."),
]
for old, new in R:
    n = txt.count(old)
    assert n == 1, (n, old[:70])
    txt = txt.replace(old, new)
if "--apply" in sys.argv:
    io.open(p, "w", encoding="utf-8", newline="\n").write(txt); print("applied", len(R))
# report word count of main
body = txt.split("## Introduction")[1].split("## References")[0]
body = re.sub(r"</?sup>", "", body)
print("main words now:", len(body.split()))
