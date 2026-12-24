# ROUND4_SUMMARY — NC 投稿前收尾轮：叙事减负、文献整合、可核验性、投稿终检

日期：2026-12-24。分支 `round3`（Round-3 末提交 `2a701df`）。本轮不新增大规模实验；四个阶段各一个提交。开场复现检查 135/135 PASS（Round-3 末状态），收尾 **reproduce_check 146/146 PASS**、**traceability 59/59 PASS（100%）**。

## 1. 改动清单（按 Phase）

### Phase 1 — 字段分层与"主张—原文"可追溯
- `data/field_tiers.md`：Source-verbatim 层（主分析唯一依赖：记录 ID、来源类型、URL、金额、数量、时间、罪名/处罚/刑期、再犯、执法触发、产品类别等）vs Interpretive 层（transaction role、chain tier、actor type、四个机制评分；仅探索性）。
- `pipeline/traceability.py` → `validation/claim_traceability.csv` + `validation/traceability_report.md`：摘要+正文每个案例数字一行，挂 record ID、doc ID、**原文引文 span（起止字符，空白归一化文本）**、snapshot SHA-256（运行时对照 `.meta.json` 重算）、URL，并与数据文件比对。**59 行：51 行 verbatim 锚定、4 行 derived（算术）、4 行 count（记录计数）；59/59 PASS（100%）**。实验数字另由 `reproduce_check.py` 对账（146 项）。
- 主文 Results 的供应链统计（28 supply / 5 demand / 3 brokerage+1 disputed / 3 full chain；22 monetisation / 11 processing / 7 acquisition；14 vendor / 4 insider）移入 **ED Table 21（exploratory）**；正文改为深圳/南京/临汾/上海/西安等案例的定性叙述。删去正文 "14 of 18 … insider" 句。
- 事实更正（由 traceability 抓到）：南京费用 USD 换算按锚定汇率 7.1429 应为 **US$221,059**（原 221,061 有误；1,579,003/7.1429 = 221,059.1）；上海 "convicted" 改为 "received criminal penalties"（原文：被刑事处罚）。
- Methods 新增 "Traceability of reported numbers" 段（2–3 句 + 覆盖率）。

### Phase 2 — 编码叙事减负
- Methods 编码小节压缩为一段：双 LLM 编码 + 盲仲裁仅用于 interpretive 层；主分析不依赖；κ 全表只在 ED Tables 13/21。EXP-12 小节压为两句（指向 ED Table 13）。
- Discussion：删除 κ 自辩，保留一句 "Interpretive fields … are exploratory and are not used as evidence in the main results"；删 "structural counts are exploratory because role and chain tier failed the reliability gate"。
- Limitations (b) 压为 3 句（无人类编码；主结果字段为 source-verbatim 且逐条挂原文；interpretive 层仅探索性；跨模型家族不可行）；人类编码协议只在 Data Availability 一句带过（"included there for future validation"）。
- 检查：摘要、标题、图注、cover letter 无 κ、无机制评分、无"未做人工编码"表述（Limitations 的 "without human coders" 按要求保留）。

### Phase 3 — 文献整合与差异化（逐条核验）
新增 10 篇引用（9 篇 Crossref DOI 核验；1 篇 CNKI/期刊页核验；1 条归属更正）：
- `yu2023`（RCR 199, 107239；全国碳市场电力数据 ML 核验）→ Intro P3 + Discussion gap 2：他们做报告值一致性核验，我们估计方向性污染的分配后果与审计对策。
- `chichifoi2025`（**arXiv:2512.13207**，非 Scientific Reports —— 提示词归属 `[UNVERIFIED]`，已按 arXiv API 核验的预印本引用：单客户端全局偏差最高 −1.7 K、patch 攻击 >+3.5 K、空间相关放大、trimmed mean 对 patch 失效）→ δ = 2 °C 与簇状设计的文献锚点；区别是攻击对象与结局（温度预报误差 vs 适应资金分配）。
- `wangma2024`（Elgar 章节）与 `zhang2022`（张伊静、刘鹏 2022《公共行政评论》15(1):69–88，无 DOI，期刊页/CNKI 核验）→ Intro P2 + Discussion gap 1；把 "without asking what a falsified record costs" 改为 "What this literature does not provide is systematic unit-price evidence for falsified records, or an account of who sells them."
- `qu2026`（Environ. Res. Health 4, 035023；Chicago 77 社区、随机森林变量选择 HVI、不同方法优先图不同）与 `sun2026`（Sustainability 18, 4772；Houston 可解释 ML 热治理）→ Intro P1：priority list / 脆弱性定义有文献基础。
- `tang2018`（Climate Policy 18, 106–121；中国碳市场 MRV 挑战）与 `chung2024`（Data & Policy 6, e40；MRV 职业化）→ Intro P2 制度背景 + Discussion gap 1。
- `gilardi2023`（PNAS 120, e2305016120）与 `ziems2024`（Comput. Linguist. 50, 237–291）→ Methods 一句定位 LLM 文本编码方法。
- 核验记录：`validation/reference_verification_round4.md`；`references_verified.csv` 41→48 行。正文引用 72 条（其中 38 条带 DOI 且经 Crossref 核验）。
- Discussion 开头新增一段（三个 gap：单位价格证据 / 分配后果 / 可计算审计对策），三贡献与空位一一对应；cover letter 同步改写。
- 为守住 3,500 词上限，同步压缩多处冗余（净 0 左右）。

### Phase 4 — 统计表述与数据可核验性
- 主结论改为方向一致性优先：**9/9 配置为正 + 合并效应 40.6 pp（95% CI 30.6–50.5）+ I² = 99.9% + 95% PI 3.7–77.4 + τ² = 230**；55.5% 降为 "Across the nine configurations … (95% CI 37.4–72.4)" 配置均值（对照 12.4% / 59.5%）；EXP-1 统一为 "in-sample design (EXP-1)"；预算口径统一为 EXP-23 对账后（population 加权主；uniform ¥1,277 / vulnerability ¥1,408 为敏感性）。
- EXP-15 改写为"显式成本假设下的可行性边界"：Results 与 Discussion (2) 给出 ¥50/200/500 三档（残差审计净 +¥458 / +¥308 / +¥8；随机 +¥82 / −¥68 / −¥368），不再出现 "net benefit" 普适化表述；ED Table 15C 新增三档敏感性表；Methods EXP-15 改为 "feasibility boundary … not an estimate of operating net benefit"。
  - 由 reproduce_check 抓到的笔误：随机审计在 ¥50 档为 **+¥82**（不是 −¥50），已更正。
- ScienceDB `10.57760/sciencedb.01dcm` 核查（DataCite API + 落地页）：state=findable，2026-12-09 注册，publisher=Science Data Bank，creators=Chen/Xue/Zhu，V1，1 file 1.8 MB；**rights = restricted access**，payload 无 licence ⇒ 正文改写为 "registered … currently marked restricted access"，不再写 "released"；开放化步骤入 `HUMAN_TASKS.md` 第 6 节。
- 派生数据文档：`data/derived_data_README.md`（三城 Landsat 8 场景 ID/获取日期：南京 LC08_L2SP_120038_20210801_02_T1；北京 LC08_L2SP_123032_20210502_02_T1；上海 LC08_L2SP_118038_20210429_02_T1；GHSL R2023A GHS-POP/GHS-BUILT-S **epoch 2020 (E2020)**，并注明 2025/2030 epoch 为投影值、未使用；1 km 平均重采样链；保留规则；脆弱性定义；ScienceDB 访问状态），并复制到归档根 `experiments/_archive_sciencedb/DERIVED_DATA_README.md`、归档 README 追加指路。Limitations (g) 加入 "GHS-POP disaggregates census counts … model-based estimates"。
- 可选 LST 交叉验证：Landsat 9 / ECOSTRESS 未执行（环境缺 `planetary_computer`/`pystac_client`/`pyproj`；ECOSTRESS 需 Earthdata 认证；限时即弃）；改用归档中已有的**南京四日期 Landsat 8 敏感性**（`date_summary.csv`：方向 31.2–49.1% vs 随机 8.7–14.5%，gap 22.5–34.6 pp）写入正文一句 + **ED Table 22**，并在报告中明确它来自归档（非本轮重跑）。

### Phase 5 — 投稿收尾与终检
- 摘要定稿 **149 词**（价格分层 → 供应链案例 → OOF 方向一致性 9/9 + 合并 40.6 pp + I²/PI → 审计成本边界 → 两快照有界阴性）；无 κ、无单点夸大。
- **主图 5 幅 + Table 1 = 6 个主显示项**：Fig 1 价格分层、Fig 2 供应链示意、Fig 3 EXP-21 主结果、Fig 4 检测（独立 vs 簇状，原 Fig 5）、Fig 5 审计成本边界（原 Fig 7）；原 Fig 4（分配后果）→ **ED Fig 3**，原 Fig 6（靶向/几何）→ **ED Fig 4**。全部 PDF 矢量 + 600 dpi PNG。正文/图注/脚本/复现检查同步重编号。
- cover letter 重写（三贡献 ↔ 三个文献空位；新数字；five main figures / four Extended Data figures）；`pre_response_to_reviewers.md` 追加两条预回应（"为何无人类编码仍可核验" 与 "异质性 I²=99.9%"）；`HUMAN_TASKS.md` 增第 6、7 节；`submission_checklist_nc.md`、`FINAL_CHECKLIST.md` 更新。
- `reproduce_check.py` 扩至 **146 项**（新增 ED21/ED22/ED15C/derived README/traceability 100%/无 [UNVERIFIED]/主文无 κ/主文无 Fig.6–7 残留/图件 5+4 等），**146/146 PASS**；`run_all.py` 已含 `traceability.py`。
- `submission_package_nc/`、`submission_package/data_repository.zip`（含 `data/field_tiers.md`、`validation/`、`data/derived_data_README.md`、CITATION.cff、README、LICENSE、新图与 ED）重建；`ROUND4_SUMMARY.md`（本文件）。

## 2. 覆盖率与关键数字

| 指标 | 值 |
|---|---|
| 主文+摘要案例数字行 | 59 |
| verbatim 锚定（值=数据文件、引文逐字、快照哈希匹配、语句在稿中） | 51 / 51 |
| derived（由锚定值算术得出，注明输入行） | 4 |
| count（数据文件聚合计数） | 4 |
| 总通过 | **59 / 59（100%）** |
| 实验数字对账 | **146 / 146 PASS** |
| 摘要 / 正文 / Methods 词数 | 149 / 3,500 / 3,991 |
| 主显示项 / ED 图 / ED 表 | 6（5 图 + Table 1）/ 4 / 22 |
| 引用 / Crossref 核验（被引） | 72 / 38 |

## 3. 遗留问题

| 事项 | 状态 | 说明 |
|---|---|---|
| `[TODO: DOI]`（Zenodo） | 人类 | `pipeline/zenodo_upload.py` 建草稿，人工 Publish 后回填 |
| `[TODO: IRB …]` | 人类 | 机构伦理确认 |
| ScienceDB 记录开放化 | 人类 | 现为 restricted access；需 depositor 改为公开并选许可（建议 CC BY 4.0），随后改正文一句 |
| Reporting Summary | 人类 | 投稿系统在线表单 |
| 人类双编码 | 可选 | 仅针对 interpretive 层；不再阻塞主结果 |
| 跨模型家族 LLM 复现 | 未执行 | 无外部 API，已在 Limitations 披露 |
| Landsat 9 / ECOSTRESS LST 交叉验证 | 未执行 | 缺依赖包/Earthdata 认证；已用归档四日期敏感性（ED Table 22）替代 |
| 15 个 Ahmia 基线快照原始字节 | 已丢失（EXP-18 第二次抓取覆写同名文件） | 基线计数已存于 `experiments/EXP-18/results/` 并经 reproduce_check；已在 `validation/traceability_report.md` 与 `FINAL_CHECKLIST.md` 如实记录；不涉及任何案例数字行 |
| Chichifoi et al. 归属 | `[UNVERIFIED]` 已记录 | 提示词写 Scientific Reports 2025；核验后为 arXiv:2512.13207 预印本，按预印本引用；见 `validation/reference_verification_round4.md` |
| EXP-19 集成排名 / EXP-20 多时相等原可选项 | 未执行 | 与 Round 3 一致；ED Table 22 部分覆盖多日期问题 |

---

## 4. 遗留项续作（2026-12-24 第二轮收尾，提交 `round4: leftovers`）

| 遗留项 | 结果 | 位置 |
|---|---|---|
| EXP-19 多数票集成干净排名敏感性 | 已执行：三分模型（rf/gbm/ridge）每折 top-decile 至少 2/3 投票的集成清单；in-sample EXP-1 协议（10%、δ=2、30 draws、同 det_seed）；方向 dropout **62.4%**（95% CI 58.8–66.2）vs 随机 **12.1%**（10.5–13.8）；差 **50.3 pp**（46.0–54.3）；**90/90** city–draw 单元为正；分城：北京 75.9/13.7、南京 39.9/10.2、上海 71.4/12.5 | `experiments/EXP-19/`；ED Table 24；正文 P10 一句；Methods EXP-19 |
| EXP-24 Landsat 9 同路径同时相 LST 交叉验证（南京） | 已执行（`pip install planetary_computer pystac-client pyproj` 后走 Planetary Computer STAC，签名 URL 读窗口）：LC09_L2SP_120038_**20220812**_02_T1（云 10.3%）：724/727 有效；LST r=**0.880**、Spearman 0.867、平均差 **+9.18 °C**、SD 1.71、MAE 9.18；NDVI r=0.918。LC09_L2SP_120038_**20220711**_02_T1（云 4.2%）：433/727 有效；r=**0.889**、ρ=0.903、差 **+3.66 °C**、SD 1.71；NDVI r=0.923；网格对齐误差 0 m。结论：跨传感器跨年空间格局一致，绝对水平为日期特异 | `experiments/EXP-24/`；ED Table 23；正文 P11 一句；Methods EXP-24 |
| ECOSTRESS | 未做（需 Earthdata 认证）；已在 FINAL_CHECKLIST 说明 | — |
| Zenodo DOI | **仍待人类**：本环境无 `ZENODO_TOKEN`（环境变量 + 凭据管理器均查无）⇒ 不能建 deposition；`pipeline/zenodo_upload.py` 元数据已更新至 Round 4（53 records、EXP-1–24、156/156、59/59）；`HUMAN_TASKS` 第 4/8 节写明一行命令 | `pipeline/zenodo_upload.py` |
| ScienceDB 开放化 / IRB / Reporting Summary | 前两项仍待人类；Reporting Summary 草稿已写好（按 NC 在线表单字段映射） | `manuscript_ns/statements/reporting_summary_draft.md` |
| 原始快照清单 | 新增 `data/raw_snapshot_manifest.json`（135 条：URL、检索时 SHA-256、当前文件 SHA-256、raw_ok；15 条 ahmia 标 false 并注明覆写） | `data/raw_snapshot_manifest.json` |
| 复现 | `reproduce_check.py` **156/156 PASS**；`traceability.py` **59/59**；正文 3,498 词、摘要 149 词、Methods 4,289 词；ED Tables 1–24 | `reproduce_report.md`, `validation/traceability_report.md` |
| 仓库 | GitHub `chenyongjingg/illicit-env-data-recon`（private，新建）：由去标识的 repository 包构建（无 01_raw 原始网页、无 PII 密钥），含 README/LICENSE/NOT_REDISTRIBUTED/MANIFEST/CITATION | `D:\\repos\\illicit-env-data-recon` |
