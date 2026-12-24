# CASE-08 — Xiamen Kailixin: 205 false monitoring reports for 75 polluting units (2022-2024)

- Record: `RED-REG-002` | asset: `environmental_monitoring` | corpus docs: regulator__mee_2024_batch18
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2022-01 to 2024-03 | Company issues 205 false monitoring reports to 75 polluting units across 5 cities in Fujian; bank receipts > RMB 530,000 |
| 2023-09 | Zhangzhou inspectors find sampling time on a self-monitoring report does not match plant video; no sampling performed |
| 2024-03-27 | Province-wide screening of sales staff and coverage prompts a special task force; surprise inspection finds altered lab data, false spectra, shortened sampling, fabricated records and times |
| 2024-08-08 | MEE publishes the case in the 18th batch of typical enforcement cases against third-party service institutions |

## Role network

| Role | Actor | Type |
|---|---|---|
| Testing company (supply) | Xiamen Kailixin Testing Technology Co. — lab data altered, false spectra, fabricated sampling records | vendor |
| Polluting units (demand) | 75 regulated discharge units across 5 cities | vendor |
| Regulator | Zhangzhou and Xiamen ecology and environment bureaus; Fujian enforcement corps | insider |

Edges: 75 polluting units (demand) -> Kailixin testing company (supply); Kailixin testing company (supply) -> Sales staff; Kailixin testing company (supply) -> Sampling/analysis staff; Regulator -> Kailixin testing company (supply)

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 530,000+ | bank receipts identified (derived ~2,585 RMB per report) |
| 205 false reports / 75 firms | Jan 2022-Mar 2024 |
| Criminal referral threshold | illegal gains > RMB 300,000 under the 2023 interpretation |

## Evidence anchors (verbatim)

1. “经查，凯力信公司存在修改实验室分析数据、使用虚假谱图、缩短采样时长、篡改采样原始记录、伪造时间等多种造假痕迹，2022年1月至2024年3月期间，共向全省5个地市75家排污单位出具虚假监测报告205份，初步查到银行回执金额53万余元，初步判断符合“违法所得三十万元以上的”刑事责任追究条件。”  — `regulator__mee_2024_batch18`
2. “2023年9月，漳州市生态环境局执法人员对某企业进行现场检查发现，该企业委托厦门凯力信检测技术有限公司（以下简称凯力信公司）开展的自行监测报告采样时间和厂区监控视频显示时间不符，存在未实施采样、伪造监测数据的违法行为，随即调查取证并依法实施行政处罚。”  — `regulator__mee_2024_batch18`
3. “福建省生态环境保护综合执法总队收到相关信息后，从全省范围摸排凯力信公司业务员数量、业务覆盖范围等情况，初步判断存在业务能力与业务量不匹配问题，遂将有关线索移交至厦门市生态环境局开展专案查办。”  — `regulator__mee_2024_batch18`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
