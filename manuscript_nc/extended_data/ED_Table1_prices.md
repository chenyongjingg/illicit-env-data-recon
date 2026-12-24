# Extended Data Table 1 | Layered prices: unit prices, amounts and layers

## A. Unit-price points (base 4 + expansion 6), with layer

| label | layer | unit_price_rmb | quantity | source |
|---|---|---|---|---|
| Shenzhen (RED-REG-004) | price | 170 | 2000 | main |
| Xiamen (RED-REG-002) | price | 2.59e+03 | 205 | main |
| Xi'an (RED-CRT-006) | proceeds | 3.43e+03 | 222 | main |
| Nanjing (RED-CRT-007) | price | 1.86e+04 | 85 | main |
| Guangdong Guohuan (EXP-R01) | price | 8.31e+03 | 80 | expansion |
| Bengbu Zeyu (EXP-R05) | proceeds | 108 | 71 | expansion |
| Kaifeng Guangyu (EXP-R06) | proceeds | 30 | 7382 | expansion |
| Deyang Hengda (EXP-R07) | proceeds | 45.6 | 43 | expansion |
| Shanxi Fangchuang (EXP-R08) | proceeds | 6.43e+03 | 172 | expansion |
| Zhangzhou Mingjin (EXP-R04) | price | 3e+03 | 8 | expansion |

## B. Base unit points by layer (recomputed with denominators)

| record_id | asset_type | layer | unit_price_base | unit_price_low | unit_price_high | denominator | denominator_note |
|---|---|---|---|---|---|---|---|
| RED-REG-004 | environmental_monitoring | price | 170 | 162 | 179 | ~2,000 reports | source: 近两千份; range for 1,900-2,100 |
| RED-REG-002 | environmental_monitoring | price | 2.59e+03 | 2.59e+03 | 3.23e+03 | 205 false reports | 530,000 is bank receipts (a lower bound on fees); if receipts cover 80% of fees, total fees = 530,000/0.8 and unit price = (530,000/0.8)/205 |
| RED-CRT-006 | environmental_monitoring | proceeds | 3.43e+03 | 3.43e+03 | 3.43e+03 | 222 false reports | illegal gains 76.2万元 (refined from 76万余元 by the MEE article, EXP-R09) |
| RED-CRT-007 | environmental_monitoring | price | 1.86e+04 | 1.86e+04 | 1.86e+04 | 85 false reports | fees; court treated full fee as illegal gains |
| RED-REG-005 | environmental_monitoring | price | 8.6e+04 | 8.6e+04 | 8.6e+04 | 1 EIA-acceptance package | project fee, not per report |
| RED-CRT-011 | location_trace | proceeds | 1.94 | 1.94 | 1.94 | 70,214 track records | illegal gains |
| RED-CRT-012 | location_trace | proceeds | 9.22 | 9.22 | 7.97 | 320+ track records | illegal gains |
| RED-CRT-010 | location_trace | proceeds | 1.14e+03 | 570 | 1.14e+03 | 1,000+ location records | 1,000 is a lower bound denominator -> 1,140 is an upper bound |
| RED-SEC-001 | gis_layer | proceeds | 5.71e+03 | 5.71e+03 | 5.71e+03 | 7 classified maps | proceeds; single sale, not a market price |
| RED-ECM-001 | other | price | 300 | 300 | 300 | 1 report | asking price, press investigation |
| RED-ECM-001 | other | price | 1e+03 | 1e+03 | 1e+03 | 1 report | second broker quote |
| RED-ECM-001 | other | price | 1.4e+03 | 1.4e+03 | 1.4e+03 | 1 report | claimed agency quote |
| RED-ECM-002 | other | price | 600 | 600 | 600 | 1 certificate set | asking price |

## C. All curated amounts with layer assignment

| record_id | asset_type | category_original | layer | amount_low | amount_high | unit | raw_text | note |
|---|---|---|---|---|---|---|---|---|
| RED-CRT-001 | environmental_monitoring | illicit_payment | proceeds | 1e+03 | 2e+03 | per person (hush money) | 好处费1000元、2000元 | two third-party O&M staff |
| RED-CRT-001 | environmental_monitoring | illicit_payment | proceeds | 3e+03 | 3e+03 | per person per month | 每人每月3000元 | 11 recruited field operators |
| RED-CRT-001 | environmental_monitoring | illicit_payment | proceeds | 1.6e+04 | 1.6e+04 | lump sum | 16000元指使屏蔽监控 | video blocking attempt (failed) |
| RED-CRT-006 | environmental_monitoring | illegal_gains | proceeds | 7.6e+05 | 7.6e+05 | total | 获利76万余元 | 222 false reports; derived ~3,423 RMB/report |
| RED-CRT-007 | environmental_monitoring | testing_fees | price | 1.58e+06 | 1.58e+06 | total | 检测总费用合计1579003元 | 85 false reports; derived ~18,576 RMB/report |
| RED-CRT-010 | location_trace | illegal_gains | proceeds | 1.14e+06 | 1.14e+06 | total (3 persons) | 共同获利114万余元 | 1000+ location records |
| RED-CRT-010 | location_trace | illegal_gains | proceeds | 3e+04 | 3e+04 | total (relay) | 杨某获利3万余元 | relay |
| RED-CRT-011 | location_trace | service_fee | price | 800 | 900 | per order | 每单收取800元至900元不等 | GPS installation order |
| RED-CRT-011 | location_trace | service_fee | price | 300 | 300 | per order (sticker) | 每单300元的价格 | recruiting 'sticker' personnel |
| RED-CRT-011 | location_trace | illegal_gains | proceeds | 1.36e+05 | 1.36e+05 | total | 违法所得13.6万元 | 70,214 vehicle track records |
| RED-CRT-012 | location_trace | sale_price | price | 450 | 500 | per package | 以450元、500元的价格，打包售卖 | two WeChat buyers |
| RED-CRT-012 | location_trace | illegal_gains | proceeds | 2.95e+03 | 2.95e+03 | total | 非法获利人民币2950元 | 320+ records |
| RED-REG-002 | environmental_monitoring | billing_amount | price | 5.3e+05 | 5.3e+05 | total (bank receipts) | 银行回执金额53万余元 | 205 false reports; derived ~2,585 RMB/report |
| RED-REG-004 | environmental_monitoring | testing_fees | price | 3.4e+05 | 3.4e+05 | total | 近两千份检验（测）报告收费金额为34万余元 | motor vehicle emission tests |
| RED-REG-005 | environmental_monitoring | service_fee | price | 8.6e+04 | 8.6e+04 | per project | 以人民币86000元的价格委托中介 | EIA acceptance falsification package |
| RED-SEC-001 | gis_layer | sale_price | price | 4e+04 | 4e+04 | total (7 maps) | 获利4万元 | 7 classified terrain maps; derived ~5,714 RMB/map |
| RED-SEC-004 | environmental_monitoring | equipment_price | equipment | 300 | 900 | device | 售价仅几百元的家用气象站 | equipment, not data |
| RED-ECM-001 | other | sale_price | price | 300 | 300 | per report | “直出”报告300元一份 | fake furniture test report |
| RED-ECM-001 | other | sale_price | price | 1e+03 | 1e+03 | per report | 1000元一份 | second broker quote |
| RED-ECM-001 | other | sale_price | price | 1.4e+03 | 1.4e+03 | per report | “必维”直出报告1400元一份 | claimed agency quote |
| RED-ECM-001 | other | benchmark_price | benchmark | 5e+03 | 5e+03 | per report | 真实气候箱法送样实测约5000元 | legitimate test benchmark |
| RED-ECM-002 | other | sale_price | price | 600 | 600 | per set (3-yr review) | 一套费用600元，包含三年年审 | qualification certificate |
| RED-CRT-004 | environmental_monitoring | damage | damage | 2.92e+06 | 2.92e+06 | total | 大气环境损害价值为291.87186万元 | damage valuation, not price |
| RED-CRT-005 | environmental_monitoring | damage | damage | 6.37e+04 | 6.37e+04 | total | 生态环境损害赔偿人民币63664.92元 | damage |
| RED-CRT-008 | environmental_monitoring | damage | damage | 1.6e+05 | 1.6e+05 | total | 生态环境损害赔偿金16万余元 | damage |
| RED-CRT-006 | environmental_monitoring | penalty | penalty | 2e+05 | 2e+05 | company fine | 罚金人民币二十万元 | penalty |
| RED-CRT-007 | environmental_monitoring | penalty | penalty | 1e+06 | 1e+06 | company fine | 罚金100万元 | penalty |
| RED-REG-006 | environmental_monitoring | penalty | penalty | 1.46e+05 | 1.46e+05 | personal fine | 罚款壹拾肆万陆千元整 | penalty on manager: RMB 146,000 (14.6万元) |
