# -*- coding: utf-8 -*-
"""Round 4 Phase 3 edits: literature integration (verified references) and differentiation."""
import io, re
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"

# ---------- BIB ----------
p = ROOT + r"\pipeline\manuscript_ns_build.py"
s = io.open(p, encoding="utf-8").read()
anchor = "BIB.update({\n"
assert s.count(anchor) == 1
NEW = '''BIB.update({
 "yu2023": "Yu, R., Zhang, D., Zhang, X. & Huang, X. Machine learning for data verification in emissions trading system. <i>Resour. Conserv. Recycl.</i> <b>199</b>, 107239 (2023). https://doi.org/10.1016/j.resconrec.2023.107239",
 "chichifoi2025": "Chichifoi, K., Merizzi, F. & Colajanni, M. Evaluating adversarial attacks on federated learning for temperature forecasting. Preprint at https://arxiv.org/abs/2512.13207 (2025).",
 "zhang2022": "Zhang, Y. & Liu, P. Common-agency relations and regulatory governance failure: evidence from enterprise-commissioned third-party testing. <i>J. Public Adm.</i> (公共行政评论) <b>15</b>, 69–88 (2022) (in Chinese). https://jpa.sysu.edu.cn/docs/20220225101415962828.pdf",
 "qu2026": "Qu, S. et al. Integrating machine learning-based variable selection into heat vulnerability index design. <i>Environ. Res. Health</i> <b>4</b>, 035023 (2026). https://doi.org/10.1088/2752-5309/ae9633",
 "sun2026": "Sun, Y., Chen, X., Zhao, Q., Xie, J. & Liu, Z. Toward sustainable and equitable heat mitigation: interpretable machine learning for urban heat governance in Houston. <i>Sustainability</i> <b>18</b>, 4772 (2026). https://doi.org/10.3390/su18104772",
 "chung2024": "Chung, H. C., Li, W. & Loh, C. Professionalism: bridging the missing link between environmental MRV and carbon neutrality. <i>Data Policy</i> <b>6</b>, e40 (2024). https://doi.org/10.1017/dap.2024.31",
 "tang2018": "Tang, R. et al. Key challenges for the establishment of the monitoring, reporting and verification (MRV) system in China’s national carbon emissions trading market. <i>Clim. Policy</i> <b>18</b>, 106–121 (2018). https://doi.org/10.1080/14693062.2018.1454882",
 "gilardi2023": "Gilardi, F., Alizadeh, M. & Kubli, M. ChatGPT outperforms crowd workers for text-annotation tasks. <i>Proc. Natl Acad. Sci. USA</i> <b>120</b>, e2305016120 (2023). https://doi.org/10.1073/pnas.2305016120",
 "ziems2024": "Ziems, C. et al. Can large language models transform computational social science? <i>Comput. Linguist.</i> <b>50</b>, 237–291 (2024). https://doi.org/10.1162/coli_a_00502",
'''
s = s.replace(anchor, NEW, 1)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---------- main template ----------
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 # Intro P1: priority lists / ML heat-vulnerability indices
 ("resilience spending {{hsu2021,anguelovski2019,yin2024,zhang2024,chen2020}}. Heat burden falls",
  "resilience spending {{hsu2021,anguelovski2019,yin2024,zhang2024,chen2020}}. Machine-learning heat-vulnerability indices now rank neighbourhoods for cooling investment, and their priority maps differ with the variables and method chosen {{qu2026,sun2026}}. Heat burden falls"),
 # Intro P2: MRV / third-party monitoring evidence and the precise gap
 ("Environmental criminology treats data as evidence about extraction or discharge, not as the object of the offence {{south1998}}; algorithmic governance research concentrates on state capacity {{zuo2026}}; and the monitoring literature asks whether third-party monitoring and audits improve data quality {{niu2020,zhaoL2021,wangma2024,liu2016,duflo2013,greenstone2022,wang2023}}, not what a falsified record costs or who sells it.",
  "Environmental criminology treats data as evidence about extraction or discharge, not as the object of the offence {{south1998}}; algorithmic governance research concentrates on state capacity {{zuo2026}}. The measurement, reporting and verification (MRV) literature examines how emissions data are produced and assured {{tang2018,chung2024}}, and research on third-party monitoring documents manipulation and its incentives in Chinese air-quality control {{wangma2024}} and firm-commissioned testing {{zhang2022}}, asking whether third-party monitoring and audits improve data quality {{niu2020,zhaoL2021,liu2016,duflo2013,greenstone2022,wang2023}}. What this literature does not provide is systematic unit-price evidence for falsified records, or an account of who sells them."),
 # Intro P3
 ("First, compliance records are traded at quantifiable prices, separated into a price layer (fees, receipts, contract prices) and a proceeds layer (illegal gains). Second, the supply chain is modular and detection comes from outside the record. Third, a multi-city, multi-model simulation shows that directional \"compliance-pass\" contamination of training labels removes vulnerable neighbourhoods from a priority list and shifts budget away from them. Fourth, searches of accessible darknet, Telegram and e-commerce channels found no evidence of an illicit market in environmental training data.",
  "First, compliance records are traded at quantifiable prices, separated into a price layer (fees, receipts, contract prices) and a proceeds layer (illegal gains)—unit-price evidence that monitoring research does not report. Second, the supply chain is modular and detection comes from outside the record. Third, a multi-city, multi-model simulation shows that directional \"compliance-pass\" contamination of training labels removes vulnerable neighbourhoods from a priority list and shifts budget away from them. This differs from machine-learning verification of emissions data, which checks whether reported values are internally consistent {{yu2023}}, and from poisoning attacks on temperature forecasts, which target forecast error {{chichifoi2025}}; here the outcome is the allocation of adaptation funds. Fourth, a residual-risk audit is evaluated as a computable countermeasure with explicit cost assumptions, and searches of accessible darknet, Telegram and e-commerce channels found no evidence of an illicit market in environmental training data."),
 # Discussion: new opening paragraph on the three gaps
 ("## Discussion\n\nThe records meet the four scope conditions proposed in our framework. Value: recorded fees and illegal gains run from ¥170 to ¥18,576 per report in the price layer and from ¥30 to ¥6,430 in the proceeds layer (Fig. 1); a carbon-consulting contract promised in writing to turn an allowance deficit into a surplus, amount undisclosed (RED-REG-001). The records are enforcement-selected and no legitimate-fee counterfactual is available, so these are recorded payments, not an estimated illicit premium.",
  "## Discussion\n\nThree gaps frame our contribution. First, research on monitoring and MRV documents manipulation and its incentives {{wangma2024,zhang2022,tang2018,chung2024}} but does not price falsified records; we provide a record-level unit-price schedule for compliance-record falsification. Second, machine learning in emissions trading verifies reported values {{yu2023}} and poisoning studies measure forecast error {{chichifoi2025}}; neither estimates the distributional consequence of directional contamination for adaptation priority lists, which our simulation quantifies. Third, audit studies examine whether verification works {{duflo2013,greenstone2022}}; we connect detection to misallocation and to an explicit cost–recovery boundary.\n\nThe records meet the four scope conditions proposed in our framework. Value: recorded fees and illegal gains run from ¥170 to ¥18,576 per report in the price layer and from ¥30 to ¥6,430 in the proceeds layer (Fig. 1). The records are enforcement-selected and no legitimate-fee counterfactual exists, so these are recorded payments, not an estimated illicit premium."),
 # Discussion P2 trims
 ("and our perturbations act on land-surface-temperature labels rather than on monitoring reports, which map to 1-km cells only by assumption.",
  "and our perturbations act on land-surface-temperature labels rather than on monitoring reports."),
 # Results sensitivity trims
 ("at 10% contamination the random forest lost {{exp6_rf_dir}}% under directional contamination against {{exp6_rf_rnd}}% under random; without coordinate features",
  "at 10% contamination the random forest lost {{exp6_rf_dir}}% against {{exp6_rf_rnd}}% (directional vs random); without coordinate features"),
 ("Sweeping shift 0.5–3 °C and rate 1–20% (EXP-7; 216 paired contrasts at 150 trees) gave {{exp7_npos}} positive contrasts of {{exp7_ntests}}, {{exp7_nonpos}} exact ties, none reversed; {{exp7_nsig}} remained significant after Benjamini–Hochberg correction.",
  "Sweeping shift 0.5–3 °C and rate 1–20% (EXP-7; 216 paired contrasts at 150 trees) gave {{exp7_npos}} positive contrasts of {{exp7_ntests}}, {{exp7_nonpos}} exact ties (none reversed), {{exp7_nsig}} significant after Benjamini–Hochberg correction."),
 ("Corrupting covariates in the compliant direction (raising NDVI to the 75th percentile and lowering built-up fraction to the 25th for targeted cells) removed",
  "Corrupting covariates in the compliant direction removed"),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---------- Methods: one-sentence positioning of LLM coding ----------
p = ROOT + r"\manuscript_ns\methods_template.md"
s = io.open(p, encoding="utf-8").read()
a = "The source-verbatim fields on which the main results rest are anchored directly to quoted snapshot spans (next paragraph)."
b = "The source-verbatim fields on which the main results rest are anchored directly to quoted snapshot spans (next paragraph). Language-model text coding has been evaluated against human annotators for classification tasks {{gilardi2023}} and discussed for computational social science {{ziems2024}}; because our coders are prompt variants of one model family, the interpretive fields are treated as exploratory."
assert s.count(a) == 1; s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("phase3 edits applied")
