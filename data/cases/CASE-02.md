# CASE-02 — Xi'an testing company 'guaranteed pass' false monitoring reports (2021-2024)

- Record: `RED-CRT-006` | asset: `environmental_monitoring` | corpus docs: court__shaanxi_railway_case, court__spc_2024_env_cases
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2021-03 | Start of falsification: false sampling, fabricated raw records, altered analyses |
| 2021-03 to case | 3,076 monitoring reports issued; 222 confirmed false, covering 44 clients in 5 cities |
| 2024-09-18 | Xi'an Railway Transport Court judgment (2024) 陕7102刑初18号; company fined RMB 200,000; six managers sentenced 9-14 months + occupational ban |
| 2025-02-20 | Entered the People's Court Case Database (2025-11-1-174-001) |
| 2025-03 | Case cited in the SPC work report |

## Role network

| Role | Actor | Type |
|---|---|---|
| Testing company (supply) | Xi'an testing & calibration company; '包合格' business model | vendor |
| Management | Actual controller Shi, plus sampling/technical/quality/lab heads (6 defendants) | insider |
| Clients (demand) | 44 commissioning units across energy, chemical, steel, auto repair, hospitals, restaurants | vendor |

Edges: Commissioning firms (44) -> Testing company; Testing company -> Controller; Controller -> Sampling lead; Controller -> Technical/quality leads

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 760,000+ illegal gains | from 222 false reports |
| RMB 200,000 fine | on the company; RMB 10,000-50,000 fines on six individuals |
| 222 of 3,076 reports false | reports issued since 2021-03 |

## Evidence anchors (verbatim)

1. “自2021年3月起至案发，西安某检测校准有限公司在开展环境监测业务过程中弄虚作假，共出具各类监测报告3076份。”  — `court__shaanxi_railway_case`
2. “经调查核实，其中222份监测报告在采样、实验分析等环节存在弄虚作假行为，属于虚假监测报告。”  — `court__shaanxi_railway_case`
3. “报告显示，某公司以“包合格”承揽环境监测业务，出具虚假报告222份，获利76万余元，陕西法院以提供虚假证明文件罪对该公司和责任人员定罪判刑，并发出司法建议促推治理。”  — `court__shaanxi_railway_case`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
