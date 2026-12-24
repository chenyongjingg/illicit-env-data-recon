# Pricing analysis — recorded price and value points in the illicit environmental compliance market

Source files: `data/records_final.jsonl` (40 coded records), `data/analysis/prices.csv` (28 curated amounts), `data/analysis/price_anchors_legal.json` (legal vendor price list, 迈普思科技, 2026-09-18), `manuscript_v2/tables/price_points_unit.csv` (derived per-unit values).

**Exchange rate.** USD conversions use 1 USD = 7.1429 CNY, the 2025 annual average reported in the National Bureau of Statistics 2025 Statistical Communiqué (`01_raw/news/ce_2025_stat_communique.html`).

## 1. Unit prices (derived from reported totals; arithmetic is ours, not the sources')

| Record | Case | Asset | Unit price (RMB) | Unit price (US$) | Quantity | Quantity unit | Total reported (RMB) | Basis |
|---|---|---|---|---|---|---|---|---|
| RED-REG-002 | Xiamen | environmental_monitoring | ¥2585.37 | $361.95 | 205 | false reports | ¥530000 | RMB 530,000 bank receipts / 205 false reports |
| RED-REG-004 | Shenzhen | environmental_monitoring | ¥170.0 | $23.8 | 2000 | inspection reports (nearly 2,000) | ¥340000 | RMB 340,000 fees / ~2,000 reports |
| RED-CRT-006 | Xi'an | environmental_monitoring | ¥3423.42 | $479.28 | 222 | false reports | ¥760000 | RMB 760,000+ illegal gains / 222 false reports |
| RED-CRT-007 | Nanjing | environmental_monitoring | ¥18576.51 | $2600.7 | 85 | false reports | ¥1579003 | RMB 1,579,003 fees / 85 reports |
| RED-REG-005 | Zhongshan | environmental_monitoring | ¥86000 | $12039.93 | 1 | EIA-acceptance package | ¥86000 | RMB 86,000 contract price per package |
| RED-CRT-011 | Peixian | location_trace | ¥1.94 | $0.27 | 70214 | vehicle track records | ¥136000 | RMB 136,000 illegal gains / 70,214 records |
| RED-CRT-012 | Minqing | location_trace | ¥9.22 | $1.29 | 320 | vehicle track records | ¥2950 | RMB 2,950 / 320+ records |
| RED-CRT-010 | Shanghai Pudong | location_trace | ¥1140.0 | $159.6 | 1000 | base-station location records | ¥1140000 | RMB 1.14 million gains / 1,000+ records |
| RED-SEC-001 | Classified maps (overseas buyer) | gis_layer | ¥5714.29 | $800.0 | 7 | classified terrain maps | ¥40000 | RMB 40,000 / 7 maps |
| RED-ECM-001 | Furniture test report (press) | other | ¥300 | $42.0 | 1 | report | ¥300 | asking price RMB 300 per 'direct-output' report |
| RED-ECM-001 | Furniture test report (press) | other | ¥1000 | $140.0 | 1 | report | ¥1000 | second broker quote RMB 1,000 |
| RED-ECM-001 | Furniture test report (press) | other | ¥1400 | $196.0 | 1 | report | ¥1400 | claimed agency quote RMB 1,400 |
| RED-ECM-002 | Formaldehyde qualification certificate | other | ¥600 | $84.0 | 1 | certificate set (3-year review) | ¥600 | RMB 600 per set incl. 3-year review |

Notes: Shenzhen quantity is reported as “近两千份” (nearly 2,000) and total as “34万余元”; we use 2,000 and 340,000 for the derived unit price and label it approximate. Minqing quantity is “320余条”; we use 320. Pudong quantity is “1000余条”; we use 1,000 as a lower-bound denominator, so ¥1,140/record is an upper-bound unit price. Peixian illegal gains cover 70,214 records for 214 vehicles and 272 installations.

## 2. Price by asset type (Table 1 of the manuscript)

| Asset type | Records | Direct | Multi-source | n unit price points | Median unit price (RMB) | Range (RMB) |
|---|---|---|---|---|---|---|
| environmental_monitoring | 21 | 21 | 4 | 4 | 3004.4 | 170.0-18576.5 |
| location_trace | 7 | 0 | 1 | 3 | 9.2 | 1.9-1140.0 |
| gis_layer | 8 | 7 | 0 | 1 | 5714.3 | 5714.3-5714.3 |
| remote_sensing | 1 | 1 | 0 | 0 | — | — |
| other | 3 | 0 | 0 | 4 | 800.0 | 300.0-1400.0 |

The Zhongshan EIA-acceptance package (¥86,000 per project, RED-REG-005) is a project fee, not a per-report price, and is excluded from the environmental_monitoring median.

## 3. Compliance-report prices versus legal satellite imagery

| Resolution / product | Archive (RMB/km²) | Tasking (RMB/km²) | Archive (US$/km²) | Tasking (US$/km²) |
|---|---|---|---|---|
| 0.3 m | 1,200–2,500 | 2,800–5,000 | $168–350 | $392–$700 |
| 0.4 m | 800–1,800 | 2,000–3,500 | $112–252 | $280–$490 |
| 0.5 m | 500–1,200 | 2,000–3,500 | $70–168 | $280–$490 |

Source: `ecommerce__mapsinfo_price_2026` (北京迈普思科技, “2026年卫星影像价格参考表”, 2026-09-18), `data/analysis/price_anchors_legal.json`. The compliant monitoring reports in our records (¥170–¥18,576) overlap the per-km² price band of 0.3–0.5 m satellite imagery (¥500–¥2,500).

## 4. Other recorded amounts (not unit prices)

| Record | Category | Amount (RMB) | Raw text | Note |
|---|---|---|---|---|
| RED-CRT-001 | illicit_payment | ¥1,000–2,000 | 好处费1000元、2000元 | two third-party O&M staff |
| RED-CRT-001 | illicit_payment | ¥3,000 | 每人每月3000元 | 11 recruited field operators |
| RED-CRT-001 | illicit_payment | ¥16,000 | 16000元指使屏蔽监控 | video blocking attempt (failed) |
| RED-CRT-006 | illegal_gains | ¥760,000 | 获利76万余元 | 222 false reports; derived ~3,423 RMB/report |
| RED-CRT-007 | testing_fees | ¥1,579,003 | 检测总费用合计1579003元 | 85 false reports; derived ~18,576 RMB/report |
| RED-CRT-010 | illegal_gains | ¥1,140,000 | 共同获利114万余元 | 1000+ location records |
| RED-CRT-010 | illegal_gains | ¥30,000 | 杨某获利3万余元 | relay |
| RED-CRT-011 | service_fee | ¥800–900 | 每单收取800元至900元不等 | GPS installation order |
| RED-CRT-011 | service_fee | ¥300 | 每单300元的价格 | recruiting 'sticker' personnel |
| RED-CRT-011 | illegal_gains | ¥136,000 | 违法所得13.6万元 | 70,214 vehicle track records |
| RED-CRT-012 | sale_price | ¥450–500 | 以450元、500元的价格，打包售卖 | two WeChat buyers |
| RED-CRT-012 | illegal_gains | ¥2,950 | 非法获利人民币2950元 | 320+ records |
| RED-REG-002 | billing_amount | ¥530,000 | 银行回执金额53万余元 | 205 false reports; derived ~2,585 RMB/report |
| RED-REG-004 | testing_fees | ¥340,000 | 近两千份检验（测）报告收费金额为34万余元 | motor vehicle emission tests |
| RED-REG-005 | service_fee | ¥86,000 | 以人民币86000元的价格委托中介 | EIA acceptance falsification package |
| RED-SEC-001 | sale_price | ¥40,000 | 获利4万元 | 7 classified terrain maps; derived ~5,714 RMB/map |
| RED-SEC-004 | equipment_price | ¥300–900 | 售价仅几百元的家用气象站 | equipment, not data |
| RED-ECM-001 | sale_price | ¥300 | “直出”报告300元一份 | fake furniture test report |
| RED-ECM-001 | sale_price | ¥1,000 | 1000元一份 | second broker quote |
| RED-ECM-001 | sale_price | ¥1,400 | “必维”直出报告1400元一份 | claimed agency quote |
| RED-ECM-001 | benchmark_price | ¥5,000 | 真实气候箱法送样实测约5000元 | legitimate test benchmark |
| RED-ECM-002 | sale_price | ¥600 | 一套费用600元，包含三年年审 | qualification certificate |
| RED-CRT-004 | damage | ¥2,918,719 | 大气环境损害价值为291.87186万元 | damage valuation, not price |
| RED-CRT-005 | damage | ¥63,665 | 生态环境损害赔偿人民币63664.92元 | damage |
| RED-CRT-008 | damage | ¥160,000 | 生态环境损害赔偿金16万余元 | damage |
| RED-CRT-006 | penalty | ¥200,000 | 罚金人民币二十万元 | penalty |
| RED-CRT-007 | penalty | ¥1,000,000 | 罚金100万元 | penalty |
| RED-REG-006 | penalty | ¥146,000 | 罚款壹拾肆万陆千元整 | penalty on manager: RMB 146,000 (14.6万元) |

## 5. Caveats

- Derived per-unit values are arithmetic on reported totals; totals may include legitimate work (the Nanjing court treated the entire fee of a false report as illegal gain; the Xi'an figure is illegal gains).
- Reported figures mix fee totals, illegal gains, penalties and damage valuations; penalties and damage valuations are labelled and not treated as prices.
- Only four compliance per-report prices exist; the median (¥3,004) is descriptive, not an estimate of a population mean.
