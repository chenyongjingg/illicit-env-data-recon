# CASE-06 — Shanghai Jiading: outsourced O&M firms falsify data to conceal discharge (2024-2026)

- Record: `RED-CRT-002` | asset: `environmental_monitoring` | corpus docs: court__spp_jiading_202610, court__jcrb_meiyan_202610
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2024 | Two third-party firms falsify monitoring data, using night-time sampling suspension, to help a key polluting firm discharge ammonia-nitrogen wastewater into the Yangtze |
| post-2024 | Two field O&M staff convicted of environmental pollution crime; firm and two third-party firms each fined >RMB 300,000 |
| 2026-10 | SPP and Procuratorate Daily report the case; Jiading Procuratorate issues social governance procuratorial recommendation |
| 2026-10 | Survey of 700+ administrative penalty documents: of >100 environmental technical service firms in the district, >1/4 had been penalised for data falsification |

## Role network

| Role | Actor | Type |
|---|---|---|
| Polluting firm (demand) | Municipal key regulated enterprise outsourcing wastewater treatment and online monitoring O&M separately | vendor |
| Third-party firms (supply) | Two environmental technical service firms — falsified data, night-time sampling suspension | vendor |
| Field O&M staff | Two staff convicted of environmental pollution crime | insider |

Edges: Polluting firm (demand) -> Third-party wastewater firm; Polluting firm (demand) -> Third-party monitoring O&M firm; Third-party monitoring O&M firm -> Field O&M staff; Regulator/Procuratorate -> Third-party monitoring O&M firm

## Price points

| Amount / quantity | What it is |
|---|---|
| > RMB 300,000 each | administrative fines on the polluting firm and the two third-party firms (not a transaction price) |
| >1/4 of >100 firms | had prior administrative penalties for data falsification |

## Evidence anchors (verbatim)

1. “2024年，这两家生态环境技术服务机构伪造监测数据，通过夜间停采等方式帮助该企业偷排，导致大量氨氮超标废水直排长江流域。”  — `court__spp_jiading_202610`
2. “两名第三方机构现场运维人员因犯污染环境罪被刑事处罚；”  — `court__spp_jiading_202610`
3. “辖区从事生态环境技术服务的机构逾百家，其中曾因数据造假等违法行为被给予行政处罚的占比超四分之一”  — `court__spp_jiading_202610`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
