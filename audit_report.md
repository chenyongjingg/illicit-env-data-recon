# Phase 1 审计报告 — manuscript_v2 对照 Nature Sustainability 投稿标准

日期：2026-12-24 · 审计对象：`manuscript_v2/manuscript_v2.md`（与 `manuscript_v2.docx` 同源）· 基线 commit `e5c00a8`（branch `ns-revision`）
审计者：环境社会科学 / 数据科学 / 期刊编辑联合工作组（自动化执行）

---

## 1. 对第 0 节 8 类已知问题的逐条核对

| # | 问题 | 核对结果（证据） | 严重度 | 结论 |
|---|---|---|---|---|
| 1 | 编码员全部为 LLM，信度门未过（3/10 字段 κ≥0.75；机制 κ 最低 0.15） | 已确认：`data/coding/reliability.json`（round 2：asset 0.92、env link 0.88、cross-val 0.81；role 0.52、tier 0.65、actor 0.65、structural 0.43、learning 0.44、demand 0.15、institutional 0.34）。稿件 Methods 虽披露，但 Results/Discussion 仍以机制分作为证据（“Learning appears as…/Demand appears as…”），未在正文逐条标注“exploratory”。 | 高 | 需改：正文机制段加“exploratory, LLM-coded”限定；新增人类双编码方案与脚本；机制结论不作为主证据。 |
| 2 | 概念验证实验在 Methods 无方法学描述 | 已确认：v2 Methods 只有 1 段（“directional contamination of 10% … 727 cells”），无模型、特征、污染机制、重复、CI、检验。 | 高 | 需改：以 EXP-1/2 真实结果替换并补全 Methods（数据、模型、污染规则、30 draws、95% CI、Wilcoxon）。 |
| 3 | 检索覆盖硬缺口 | 已确认：`logs/decisions_log.md` D3–D7；wenshu 0 篇、12309 未系统采集、电商不可读、Ahmia 仅公共索引、单日快照。稿件 Methods 披露了来源限制，但标题/摘要/Results 2.4 仍称 “systematic search/非观测”，与覆盖不匹配。 | 高 | 需改：Phase 2 做受限扩展检索；正文措辞降为 “in the channels accessible to our protocol”；PRISMA 式流程入 ED。 |
| 4 | 价格口径混合；元/报告 vs 元/km² 不可比 | 已确认：`analysis/pricing_analysis.md` 明列 28 个金额中 category 含 fee/gain/penalty/damage/equipment/benchmark；4 个合规单价分别为 fees（南京、深圳）、illegal gains（西安）、bank receipts（厦门）；摘要与 Results 1/Fig.1 以 “overlap the price of legal satellite imagery (¥500–2,500 per km²)” 作核心对照。 | 高 | 需改：价格分层；主分析仅交易口径（fees/receipts/contract price/sale price）；卫星比价降级为“单位不可比的数量级修辞参照”，不进入摘要与主结论；补敏感性分析。 |
| 5 | 可持续性主线弱；未观测到造假记录进入规划模型 | 已确认：v2 Results 2.2–2.3 主体为犯罪学案例；气候适应仅在 Discussion 投毒段出现；无福利/分配量化。 | 高 | 需改：以 EXP-2 补“方向性污染→预算/脆弱人口错配”的福利量化；Introduction/Discussion 以数据正义与适应分配文献为主线。 |
| 6 | 数据/代码 “available from the authors”；预注册无时间戳；缺 AI 声明与暗网伦理声明 | 已确认：v2 的 Data availability/Code availability 写 “available from the authors”；无独立 AI 声明段（仅 Methods 一句 “LLM coders”）；无 OSF/Zenodo 时间戳；伦理段仅 “public sources”。 | 高 | 需改：Phase 5 生成归档包 + 许可 + DOI 占位；AI 使用声明、伦理声明（被动检索、PII、IRB 豁免占位）、CRediT。 |
| 7 | 格式：摘要 179 词（NS ≤150）；主文 3,101 词（≤3,500 达标）；含 alternate titles；ED Table 1/2 未随稿；摘要排版 “US$24; US$ at ¥7.1429” | 已确认：`pipeline/manuscript_v2_build.py` 输出 179 词；标题页含 2 个 alternate titles；ED 表仅在 `manuscript_v2/extended_data/` 独立 md、未进 docx；摘要句式生硬。 | 中 | 需改：摘要 ≤150；删 alternate titles；ED 表并入投稿包并修正引用编号；重写汇率句。 |
| 8 | 单一法域；灰色文献占比高 | 已确认：60 条参考文献中 29 条为无 DOI/arXiv 的 URL 类（政府通报、法院/检察院网页、新闻、法律文本、市场报告）；正文无 EU/US 对照。 | 中 | 需改：补 EXP-5 国际对照（可核验来源）；补同行评审文献；正文明确单一法域与可迁移性边界。 |

## 2. 新增发现（第 0 节未列）

| # | 问题 | 位置/证据 | 严重度 | 处理 |
|---|---|---|---|---|
| A1 | “mature market”“complete price schedule”“first systematic empirical quantification” 过强 | 摘要/Introduction/Cover letter（检索：`mature market` 1、`complete price` 1、`first systematic` 1） | 高 | 校准为 “documented, priced market in the cases we retrieved”；删 “complete”；“to our knowledge the first” 改为 “we are not aware of a prior systematic tabulation”。 |
| A2 | 单位价外推的取整与分母不确定未在正文标注 | 深圳用 2,000（源文“近两千份”）、厦门用 205 份（银行回执非全部收费）、浦东用 1,000（“1000余条”）→ 单价为上限/近似 | 中 | 正文与表注：深圳 ~；厦门 “bank receipts at least”；浦东 “upper bound”。 |
| A3 | “Four records report amounts above ¥300,000 in fees or illegal gains—the threshold…” 把 fees 与 illegal gains 混入同一法律门槛 | 深圳 34 万为“收费金额”，并非认定的违法所得；2023 解释门槛针对“违法所得 30 万元以上” | 中 | 改写为仅指出西安、南京、厦门三案的违法所得/回执超 30 万；深圳不列入门槛讨论。 |
| A4 | “MEE assistance inspection (Jul 2023)” 与来源不符 | 源文（`court__xdkb_nanjing_case`）为“2023年7月，生态环境部在检查中发现”，非“帮扶”；图 2 同错 | 中 | 改为 “Ministry of Ecology and Environment inspection (July 2023)”。 |
| A5 | “qualification revoked in August 2024” 来自 “去年8月” 的相对日期推断 | 源文发表于 2025-03-23 | 低 | 改为 “revoked in 2024”。 |
| A6 | 摘要/Results 以 “overlap” 表达元/报告与元/km² 同量级，读者会误读为同单位可比 | 摘要、Results 2.1、Fig. 1 标题与图注 | 高 | 删除“overlap”；Fig. 1 双轴仅作“价格尺度并列”展示，图注加 “units differ; not a like-for-like comparison”。 |
| A7 | 负结果小节标题 “Systematic non-observation” 与检索覆盖不匹配 | Results 2.4 | 中 | 改为 “No evidence of an environmental training-data market in the channels accessible to our protocol”。 |
| A8 | 三处“市场”表述把无交易证据的国家安全案件纳入市场计数 | Results 2.3 把涉密地形图 7 幅 4 万元、非法测绘、气象站与“转售市场”并列；后两者无价格、无交易 | 中 | 明确区分“有价格的交易案例”与“无交易证据的获取/外流案例”，后者不计入价格分布。 |
| A9 | Discussion 机制段仍以 LLM 机制分为断言依据 | 段落 “The four proposed mechanisms likewise find specific expression” | 中 | 加 “exploratory” 限定并挂接具体记录；不进入摘要。 |
| A10 | 参考文献 60 条中 29 条 URL 类；其中有 2 条二手来源（Proskauer 对 FTC 和解令的解读、数世咨询/0.zone 月报） | References 列表 | 中 | 二手来源标注 “secondary”；补一手可核验来源（FTC 新闻稿仍 404，保留二手并标注）；增加同行评审文献 8–10 条。 |
| A11 | Data availability 未说明原始快照（103 份）含第三方版权页面不能重分发 | v2 Data availability | 低 | 改为：分发编码记录、编码手册、派生表、脚本；原始快照仅本地留存（含 SHA-256）。 |
| A12 | 摘要 “¥170 (US$24; US$ at ¥7.1429, 2025 annual average)” 排版错误 | Abstract | 低 | 重写为 “(US$24 at ¥7.1429/US$, 2025 average)”。 |
| A13 | 正文称 “15 queries … 100-match cap” 但未说明 Ahmia 检索的日期与筛选；未给 PRISMA 式计数 | Methods/Results 2.4 | 低 | 补流程图（ED Fig. 1）与 ED Table。 |

## 3. 主张—证据映射（摘要与正文的关键主张）

| 主张（摘要/正文） | 证据（记录/实验/文献） | 是否充分 | 处理 |
|---|---|---|---|
| 40 条公开记录（2011–2026） | `records_final.jsonl`（40 条；年份字段 2004–2026；其中沙某某案行为年 2004、披露 2025） | 部分：年份范围写作 “2011–2026” 但含 1 条 2004 年行为 | 改为 “2004–2026 (disclosure dates 2017–2026)” |
| ¥170/份 深圳 | RED-REG-004；34 万/近 2,000 份（衍生） | 中：分母“近两千” | 标 ~，标注衍生 |
| ¥18,576/份 南京 | RED-CRT-007；1,579,003/85 | 强（判决/媒体两源） | 保留，标 derived |
| ¥3,423 西安 | RED-CRT-006；76 万/222 | 强（案例库+最高法） | 保留，标 derived；口径=违法所得 |
| ¥2,585 厦门 | RED-REG-002；53 万/205（银行回执） | 中：回执下限 | 标 “at least / bank receipts” |
| “价格与卫星影像同量级（overlap）” | 迈普思 2026 价目表 | 弱：单位不可比 | 降级为数量级参照，不进摘要 |
| 模块化供应链 | RED-CRT-007、RED-REG-005、RED-CRT-002、RED-CRT-001 | 强（多源） | 保留，加“基于记录中描述的 4 案” |
| 屡罚屡犯/学习 | RED-CRT-007（2021/2022 两次处罚）、RED-REG-003 | 中 | 保留描述性，机制标签加 exploratory |
| 位置数据 ¥1.9–¥1,140/条 | RED-CRT-011/010/012 | 中（单源） | 保留，明确 indirect、非环境交易 |
| 5,714 元/幅 涉密地图 | RED-SEC-001 | 单源 | 移出“市场”价格分布，单列为“非市场交易” |
| 2026 司法解释/2025 条例 | spc2026interp / statecouncil820 | 强（一手） | 保留 |
| 未发现训练数据市场 | Ahmia/Telegram/电商记录 + `negative_result.md` | 覆盖有限 | 降调；补 PRISMA 与检索边界 |
| 10% 方向性污染 → 35.2% vs 9.0% | 原 ScienceDB 实验（Nanjing RF, 30 draws） | 强但方法未述 | 用 EXP-1（3 城×3 模型×4 梯度×30 draws）替换并补 Methods |
| “米/报告与米/km² 重叠”进入摘要 | 同上 | 不可比 | 删除 |
| “first systematic empirical quantification” | 无系统检索证明 | 不可证 | 改为 “we are not aware of a prior…” |

## 4. 修改优先级（按 desk-rejection 风险）

1. **P0（desk reject 直接风险）**：摘要 ≤150 词并删除单位不可比的价格断言；“first/complete/mature/systematic” 措辞校准；“available from the authors” 改为仓储+DOI 占位；补 AI/伦理/预注册声明；ED 表齐备；主文 ≤3,500。
2. **P0（方法可信性）**：EXP-1/EXP-2 真实运行并写入 Methods（模型、数据、污染机制、域外校准、30 seeds、95% CI、Wilcoxon）；价格分层与敏感性；负结果降调。
3. **P1（可持续性主线）**：EXP-2 预算/脆弱人口错配进入 Results；Introduction 以数据正义/适应分配为主线；Discussion 机制段压缩并标注 exploratory。
4. **P1（稳健性）**：EXP-3 检测器评估；EXP-4 检索扩展与再犯描述；EXP-5 国际对照。
5. **P2（格式与包）**：图重绘（矢量、字号、色盲、单位不可比标注）；参考文献补同行评审；Cover letter / presubmission / reviewers / checklist；Zenodo 归档包。

## 5. 阶段计划（Phase 2–5）

- Phase 2：人类双编码方案（`human_coding/`）、检索扩展（12309/信用中国/MEE 全批次/省级公示；受限期如实记录）、价格分层数据集（`data/price_layers.csv`）、负结果措辞。
- Phase 3：EXP-1（运行中）、EXP-2（在 EXP-1 输出上计算）、EXP-3（检测器）、EXP-4（若扩展成功）、EXP-5（国际对照，核验来源）。
- Phase 4：正文重构（≤3,500 词；摘要 ≤150）、图重绘、参考文献核验、Methods 补全。
- Phase 5：归档包、声明文件、投稿信、审稿人名单、检查清单、`HUMAN_TASKS.md`。
