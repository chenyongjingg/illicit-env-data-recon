# CASE-07 — Shenzhen Longgang: motor-vehicle emission testing certificates at scale (~2,000 reports, 2023-2024)

- Record: `RED-REG-004` | asset: `environmental_monitoring` | corpus docs: regulator__gd_2026_batch3
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2023-02 to 2024-11 | Testing company issues motor-vehicle inspection reports in which nearly 2,000 vehicles of different makes/models share the same OBD CALID code |
| 2025-02 | Longgang bureau inspection reviews historical inspection records and identifies the CALID anomaly |
| 2025-02 onwards | Case filed; leads transferred to public security (criminal investigation accepted) |
| 2026 (batch 3) | Guangdong Department of Ecology and Environment publishes the case among third-party service institution typical cases |

## Role network

| Role | Actor | Type |
|---|---|---|
| Testing company (supply) | Motor vehicle testing company issuing inspection reports | vendor |
| Vehicle owners / repair intermediaries (demand) | Vehicles that would not pass the OBD check | unknown |
| Regulator | Shenzhen Ecology and Environment Bureau, Longgang Administration; Guangdong DEP | insider |

Edges: Vehicles needing OBD pass (demand) -> Testing company (supply); Testing company (supply) -> OBD/CALID anomaly; Regulator -> OBD/CALID anomaly; Regulator -> Testing company (supply)

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 340,000+ | total fees for nearly 2,000 inspection reports (derived ~170 RMB per report) |
| ~2,000 reports | Nov 2023-Nov 2024; same CALID across different vehicles |
| No fine amount stated in this case | case transferred to public security for criminal investigation |

## Evidence anchors (verbatim)

1. “2025年2月，深圳市生态环境局龙岗管理局执法人员前往某汽车检测有限公司进行执法检查，经现场调取该公司历史检验记录，发现该公司在2023年2月至2024年11月期间出具的机动车检验报告中，存在近两千份不同品牌、型号机动车OBD控制单元CALID代码相同；”  — `regulator__gd_2026_batch3`
2. “根据日报表、财务台账清单核算，近两千份检验（测）报告收费金额为34万余元。”  — `regulator__gd_2026_batch3`
3. “本案坚持“线上筛查+线下核验”，以CALID“网红码”、异车同码等异常数据比对锁定机构与车辆范围；”  — `regulator__gd_2026_batch3`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
