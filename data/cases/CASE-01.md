# CASE-01 — Linfen air-quality monitoring falsification (Shanxi, 2017-2018)

- Record: `RED-CRT-001` | asset: `environmental_monitoring` | corpus docs: court__mee_linfen_2018_tongbao, court__people_linfen_2018, court__xinhua_linfen_2018
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2017-03 | Linfen EPB director instructs office and hired staff to interfere with 6 national air-monitoring stations |
| 2017-04 to 2018-03 | Stations interfered >100 times; data seriously distorted 53 times |
| 2018-03-28 | National monitoring centre flags anomalies; MEE inspection finds sampling systems tampered; case transferred to police |
| 2018-05-30 | Yuci District Court (Jinzhong) convicts 16 people of destroying computer information systems |
| 2018-08 | MEE and Shanxi government publicly summon Linfen mayor; 先河 contract for 25 stations in Shanxi terminated, deposit forfeited |

## Role network

| Role | Actor | Type |
|---|---|---|
| Official (demand/initiator) | Linfen EPB director Zhang Wenqing | insider |
| Organiser | Office head Zhang Ye; hired station worker Zhang Yongpeng | insider |
| Field operators | 11 recruited staff, paid RMB 3,000/person/month, coordinated via WeChat group | insider |
| Third-party O&M | Hebei Xianhe (先河) O&M staff Cui Yongyong, Zhang An — received 1,000 / 2,000 RMB hush money | vendor |

Edges: EPB director -> Office head; EPB director -> Hired station worker; Hired station worker -> 11 field operators; Hired station worker -> 3rd-party O&M staff; 3rd-party O&M staff -> Hired station worker

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 1,000 / 2,000 | hush money to two third-party O&M staff |
| RMB 3,000 per person per month | payment to recruited field operators |
| RMB 16,000 | payment to remotely block surveillance video (failed) |

## Evidence anchors (verbatim)

1. “2017年4月至2018年3月，临汾市6个国控站点共受到干扰上百次，监测数据严重失真53次。”  — `court__mee_linfen_2018_tongbao`
2. “先河公司驻临汾运维人员崔勇勇、张安分别收取好处费1000、2000元,为张永鹏等人作案通风报信，提供便利。”  — `court__mee_linfen_2018_tongbao`
3. “张永鹏以每人每月3000元拉拢李皇涛、景国柱、陆钟山、许冬等11人参与，传授作案手段、提供作案工具，并建立名为“兄弟”的微信群统一指挥。”  — `court__mee_linfen_2018_tongbao`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
