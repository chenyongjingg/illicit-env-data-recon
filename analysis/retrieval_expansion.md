# Retrieval expansion and PRISMA-style flow (Phase 2.2)

Date: 2026-12-24. Scope: targeted expansion of the compliance-record corpus after the v2 audit, within public and passive access.

## 1. What was attempted

| Channel | Attempt | Outcome | Stored |
|---|---|---|---|
| MEE typical-case batches (生态环境部执法典型案例) | Located and fetched batch 13 (third-party institutions, 2023-02-28) and batch 20 (motor-vehicle inspection, 2024-10-30), plus the 2024-10-13 MEE article on the Fangchuang/Kena judgments | **Success** — 3 + 5 + 2 institution cases, with amounts and quantities | `01_raw/regulator/mee_2023_batch13.html`, `mee_2024_batch20.html`, `mee_2024_fangchuang_kona.html`; corpus docs `regulator__mee_2023_batch13`, `regulator__mee_2024_batch20`, `regulator__mee_2024_fangchuang_kona` |
| 12309 China Procuratorate Network | Site-restricted web search for “提供虚假证明文件罪 + 环境监测 起诉书” and direct fetch of a Jiangsu typical-case page | **Partial** — no individual indictment text; one typical-case page reports a testing company prosecuted for providing false certification documents (Dec 2024) | `01_raw/procuratorate/js_12309_eco_cases.html`; `procuratorate__js_12309_eco_cases` |
| 中国裁判文书网 (wenshu.court.gov.cn) | Previously probed (D3): HTTP 200 but JS/login-gated | **Blocked** — 0 judgment texts | — |
| 信用中国 (creditchina.gov.cn) | Administrative-credit search requires interactive query; not machine-harvestable within this pass | **Not collected** | — |
| Provincial ecology-department penalty disclosures | Already used in the base corpus (Pingdingshan, Lüliang, Hubei, Guangdong); systematic provincial crawl not performed | **Partial** | `01_raw/regulator/*` |
| E-commerce public pages (Taobao/Xianyu) | Previously probed (D5): login shell / unreachable | **Blocked** | — |
| Darknet index (Ahmia) | 15 queries (base corpus) | **Partial** — public index only, 100-match cap | `04_analysis/ahmia_results.json` |
| Telegram public previews | 2 channels (`t.me/s/*`) | **Partial** | `01_raw/intl/telegram_*` |

## 2. Expansion records added

`data/expansion_records.csv` — 10 new entries (9 new cases + 1 duplicate used only to refine the Xi'an amount):
- EXP-R01 广东国环检测 (MEE batch 13): 80 false reports, 45 firms, ¥664,900 involved; court fine ¥200,000; 5 managers sentenced 1y9m–1y2m. Derived ¥8,311/report.
- EXP-R02 格林斯凯（上海）: 5 CEMS comparison reports with swapped samples; fine ¥180,000 + ¥13,000 principal.
- EXP-R03 南京联顺机动车检测: OBD CALID mismatch; no amount.
- EXP-R04 漳州铭进机动车检测 (batch 20): substitute testing at ¥3,000+/vehicle, 8 vehicles; fine ¥108,000.
- EXP-R05 蚌埠泽宇机动车检测: 71 false reports; fine ¥275,000; confiscated ¥7,700 → ¥108.5/report proceeds.
- EXP-R06 开封广驭机动车检测: 7,382 vehicles' OBD codes replaced; fine ¥356,000; confiscated ¥221,460 → ¥30.0/vehicle proceeds.
- EXP-R07 德阳恒达安通机动车检测: 43 reports edited from fail to pass; fine ¥300,000; confiscated ¥1,960 → ¥45.6/report proceeds.
- EXP-R08 山西方创环境检测: 172 false reports; proceeds ¥1,106,000 → ¥6,430/report; fine ¥200,000; 3 managers 1.5y–1y.
- EXP-R09 西安科纳 (duplicate of RED-CRT-006): 222 false reports; proceeds ¥762,000 (refines “76万余元”).
- EXP-R10 江苏 C 检测科技 (12309 typical case): false reports for a polluting firm; prosecuted Dec 2024; no amount.

All quotes were verified verbatim against the stored corpus (`quote_verified = True` for 10/10 in `data/expansion_records.csv`).

## 3. PRISMA-style flow (text form)

- Records identified through database/search channels (base corpus, 2026-12-24): 103 snapshots → 72 usable documents → 40 coded records.
- Records identified through expansion (this pass): 4 new documents → 10 candidate entries → 9 new cases + 1 duplicate refinement → 9 new records added to the expansion set (total 49 records: 40 base + 9 new).
- Excluded at screening: 28 base documents (not cases: price lists, search pages, policy texts, duplicates) + 0 expansion documents (all 4 were case-bearing).
- Access-blocked items (not screened, listed in Limitations): wenshu judgment texts; 12309 indictment texts; Taobao/Xianyu listings; creditchina systematic search.

## 4. What this does and does not change

- It **does** widen the compliance price series from 4 to 10 unit-price points and adds 9 direct cases from three official sources not in the base corpus.
- It **does not** make the search systematic in the PRISMA sense: court judgments remain unavailable, the expansion was targeted rather than exhaustive, and the single-day snapshot limitation remains.

The manuscript reports both the base set (n=40) and the expanded compliance set (n=10 unit-price points) and labels the coverage accordingly.
