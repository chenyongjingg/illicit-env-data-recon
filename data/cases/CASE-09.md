# CASE-09 — Pei County: vehicle-track black market chain (crawler + GPS 'stickers', 2025-2026)

- Record: `RED-CRT-011` | asset: `location_trace` | corpus docs: court__jsjc_cheliang_202610
- Retrieval date of sources: 2026-12-24

## Timeline

| Date | Event |
|---|---|
| 2025-05 | A tow-truck driver in Pingliang reports a suspicious order; police trace a chain: overseas tasking, crawler scraping of parking-platform data, GPS 'stickers', and resale of vehicle tracks |
| 2025-05-13 | Zou arrested while recruiting 'stickers' in Gansu/Ningxia |
| 2026-10-12 | Jiangsu Procuratorate Network reports the case: 272 vehicles fitted with GPS, 214 vehicles with 70,214 track records, illegal gains RMB 136,000 |

## Role network

| Role | Actor | Type |
|---|---|---|
| Overseas principals (demand) | Clients posting vehicle-location tasks via overseas chat software under the guise of debt recovery | unknown |
| Technical staff | Wan — writes crawler scripts and buys proxy IPs to scrape parking-platform systems | broker |
| Agents | Chen, Wang, Zou — take orders, dispatch GPS installation, resell track data | broker |
| 'Stickers' (installers) | Couriers and delivery riders paid RMB 300 per installation | broker |

Edges: Overseas principals (demand) -> Agents Chen/Wang/Zou; Crawler engineer Wan -> Parking platforms; Crawler engineer Wan -> Agents Chen/Wang/Zou; Agents Chen/Wang/Zou -> Stickers (couriers); Stickers (couriers) -> Vehicles

## Price points

| Amount / quantity | What it is |
|---|---|
| RMB 800-900 per order | GPS installation task |
| RMB 300 per order | paid to 'stickers' for installing a tracker |
| RMB 136,000 | Zou's illegal gains from 70,214 records (derived ~1.9 RMB per record) |
| 5,000,000+ raw records | before de-duplication; 70,214 valid records for 214 vehicles |

## Evidence anchors (verbatim)

1. “此后，他通过境外聊天软件从陈某、王某等人处接受GPS定位器安装任务、商议交易价格、回传现场资料、结算收益，每单收取800元至900元不等。”  — `court__jsjc_cheliang_202610`
2. “为了提高效率，邹某采购了大量GPS定位器，以每单300元的价格，在全国范围招募外卖员、快递员充当线下“贴手”，通过当面交付或邮寄的方式将定位器交给“贴手”，并指使其在目标车辆上秘密安装。”  — `court__jsjc_cheliang_202610`
3. “经查，邹某承接王某、陈某等人的业务，指使“贴手”安装GPS定位器272辆车，获取214辆车辆行车轨迹70214条，违法所得13.6万元；”  — `court__jsjc_cheliang_202610`

## Verification

- Every quote above was matched verbatim against the stored snapshot text by `pipeline/case_builder.py` (assertion passed).
