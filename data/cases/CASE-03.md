# CASE-03 — Nanjing environmental testing company: 85 false reports across 55 clients (2023)

- Record: `RED-CRT-007` | asset: `environmental_monitoring` | corpus docs: court__jschina_nanjing_case, court__xdkb_nanjing_case
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2021-11 / 2022-09 | Company twice administratively punished for false certification documents |
| 2023-01 to 2023-07 | 85 false reports issued to 55 clients (45 of them key regulated units); total testing fees RMB 1,579,003 |
| 2023-07 | MEE inspection finds leads; case transferred to police; qualification certificate revoked 2024-08 |
| 2024 (end) | Xuanwu District Court first instance: company fined RMB 1,000,000; three managers sentenced 2y3m to 1y6m |
| 2025-03-13 | Nanjing Intermediate Court (environmental resources tribunal) rejects appeal, judgment effective |

## Role network

| Role | Actor | Type |
|---|---|---|
| Testing company (supply) | Environmental technology group; multi-department falsification ('空抽' sampling, back-calculated data) | vendor |
| Managers | Cao (controller), Qian (business head), Zheng — sentenced to prison | insider |
| Samplers | Staff instructed to fabricate; not criminally prosecuted | insider |
| Clients (demand) | 55 commissioning firms, 45 key regulated units | vendor |

Edges: Commissioning firms (55) -> Testing company; Testing company -> Controller Cao; Controller Cao -> Business head Qian; Business head Qian -> Sampling/analysis staff

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 1,579,003 | total testing fees of the 85 false reports, treated in full as illegal gains |
| RMB 1,000,000 fine | on company; RMB 120,000-300,000 fines on three managers |
| 85 reports / 55 firms | Jan-Jul 2023 |

## Evidence anchors (verbatim)

1. “经查实，2023年1月至7月，白某环境科技公司向55家委托企业出具的85份检验检测报告均存在弄虚作假问题，其中45家企业还是本地环境监管重点单位。”  — `court__jschina_nanjing_case`
2. “甚至公然在办公室里“空抽”采样，给企业出具“合格”的监测数据。”  — `court__xdkb_nanjing_case`
3. “经查实，该环境科技公司2023年1月至7月期间，向委托企业出具的几十份检测报告均存在弄虚作假的问题，检测总费用合计1579003元。”  — `court__xdkb_nanjing_case`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
