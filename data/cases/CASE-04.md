# CASE-04 — Shanghai Pudong: telecom insider selling base-station location traces (2024-2025)

- Record: `RED-CRT-010` | asset: `location_trace` | corpus docs: court__gmw_pudong_114, court__shfzb_pudong_114
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2024-10 | Zhang and Huang take orders via overseas messaging software; instruct telecom O&M engineer Li to query base-station positioning |
| 2025-05 | Suspects arrested |
| 2025-09-24 / 26 | Prosecution for infringing citizens' personal information; attached civil public-interest suit |
| 2025-12-22 / 23 | Civil mediation; criminal judgment: 3y6m to 1y imprisonment, fines RMB 40,000-500,000 |
| validation | 81 phone numbers checked; 51 within 1 km of actual location; >1,000 location records queried |

## Role network

| Role | Actor | Type |
|---|---|---|
| Order brokers | Zhang, Huang — take orders via overseas software, crypto settlement | broker |
| Insider | Li — O&M engineer at a telecom company, queries base-station location by job access | insider |
| Relay | Yang — passes results, earns RMB 30,000+ | broker |
| Upstream buyers | Unnamed upstream illicit actors | unknown |

Edges: Upstream buyers -> Zhang/Huang (brokers); Zhang/Huang (brokers) -> Telecom O&M engineer Li (insider); Telecom O&M engineer Li (insider) -> Yang (relay); Yang (relay) -> Upstream buyers

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 1,140,000+ | joint illegal gains of Li, Huang, Zhang |
| RMB 30,000+ | Yang's gains |
| 1,000+ location records | queried; 51/81 tested within 1 km accuracy |

## Evidence anchors (verbatim)

1. “2024年10月起，张某与黄某通过境外软件承接“订单”，指使在某通信公司担任运维工程师的李某利用职务之便违规查询指定手机号码的基站定位信息。”  — `court__shfzb_pudong_114`
2. “李某反馈包含经纬度、地图点位、具体时间的查询结果，由杨某在其中传递信息，最终出售给上游不法分子。”  — `court__shfzb_pudong_114`
3. “对此，办理此案的检察官引导公安机关对涉及上海的81个涉案手机号码进行位置信息核查，其中51个手机号码的位置查询结果与实际位置误差不超过1公里。”  — `court__shfzb_pudong_114`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
