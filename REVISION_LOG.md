# REVISION_LOG（中文日志）— NS 返修（branch `ns-revision`，基线 `e5c00a8`）

## 2026-12-24 Phase 1 — 审计
- 产出 `audit_report.md`（8 类已知问题逐条核对 + 13 项新发现 + 主张—证据映射 + 优先级）。
- 结论：P0 风险集中在①摘要 179 词（NS ≤150）与单位不可比的价格断言；②实验 Methods 缺失；③ “first/complete/mature/systematic” 过强措辞；④ 数据/代码仅 “available from the authors”；⑤ 价格口径混合。
- 新发现摘录：深圳 34 万属“收费”而非违法所得（不能算作 30 万违法所得门槛案例）；“MEE assistance inspection” 与源文“生态环境部在检查中发现”不符；涉密地图是非市场价格、不应与“市场”同列；参考文献 29/60 为 URL 类灰色文献。
- 变更：无（仅新增审计文件）。
- 遗留：无。

## 2026-12-24 Phase 2 — 方法与口径补强
- **2.1 人类双编码**：`human_coding/`（手册、编码表模板、仲裁表、κ 脚本、招募/培训/盲法/分析协议）。脚本自测通过（在无人类表时回退输出 LLM A vs B2 参考 κ）。→ 人类编码列入 `HUMAN_TASKS.md`；正文相应结论降调为 exploratory。
- **2.2 检索扩展**：新增 4 份官方文件（MEE 第 13 批、第 20 批、方创/科纳判决报道、12309 江苏典型案例），`data/expansion_records.csv` 新增 10 条（9 个新案 + 1 个重复精确化），引文逐字校验 10/10。PRISMA 图 `manuscript_ns/figures/ED_Fig1_PRISMA.png`。wenshu/12309 起诉书/电商/信用中国 仍受阻，写入 `analysis/retrieval_expansion.md` 与 Limitations。
- **2.3 价格分层**：`pipeline/price_layers.py` → `data/price_layers.csv`、`data/price_layers_unit.csv`、`analysis/price_layer_sensitivity.json`。主分析只用 price/proceeds 两层并分列；删除“与卫星影像价格重叠”的抽象/主结论；敏感性：4 点留一法中位 2,585–3,423；纯 price 层 3 点中位 ¥2,585；扩展 10 点中位 ¥2,793；厦门若回执仅覆盖 50% 费用则单价 ¥5,171（会超过西安）。
- **2.4 阴性结果降调**：正文改为 “no evidence … in the channels accessible to our protocol”，检索边界与计数入 ED Table 2/3 与 `analysis/negative_result.md`。
- 变更文件：`human_coding/*`、`data/expansion_records.csv`、`data/price_layers*.csv`、`analysis/*`、`pipeline/price_layers.py`、`pipeline/fig_prisma.py`、`pipeline/ns_figures.py`（Fig 1–2）。
- 遗留：信用中国/裁判文书全文的机构访问（见 HUMAN_TASKS）。

## 2026-12-24 Phase 3 — 真实实验
- **EXP-1** `experiments/EXP-1/exp1_poisoning.py`：3 城（南京/北京/上海）×3 模型（RF/GBM/Ridge）×4 污染率（1/5/10/20%）×3 臂（directional/random/threshold）×30 draws；数据为 ScienceDB 存档的真实 Landsat 8 + GHSL 网格（727–1,596 格/城），优先序 = 预测 LST；方向性机制 δ=2.0°C（与原存档一致），阈值臂为“合规通过”式（把脆弱格 LST 改写为城市 75 分位阈值）。→ 结果见 `experiments/EXP-1/results/`。
- **EXP-2** `experiments/EXP-2/exp2_misallocation.py`：在 EXP-1 draws 上计算预算错配（每 ¥10,000 从脆弱格转移的份额）、每 10 万居民中被移出优先清单的脆弱人口；配对 Wilcoxon。
- **EXP-3** `experiments/EXP-3/exp3_detector.py`：两类检测器（审计复测；残差筛查）在污染数据上的 TPR/FPR/PPV/AUC/审计成本。
- **EXP-4** `experiments/EXP-4/exp4_expansion.py`：扩展后合规单价点 4→10；中位 3,004→2,793；price 层中位 3,000；proceeds 层中位 108.5；再犯 yes=3、no=9、unknown=28（主集 40 条）。
- **EXP-5** `experiments/EXP-5/exp5_international.md`：美国 VW（EPA 存档新闻稿：~590,000 辆、$2.8B 刑事罚金）、瑞士联邦刑事法院 SK.2025.9（ASTRA 员工改 TARGA CO2 数据）、保加利亚 EPPO（核查公司被指伪造 ETS 报告，调查中）、意大利 Ilva（初步调查）。仅用已落盘可核验来源。
- 遗留：无（EXP-1/3 运行完成后回填汇总）。

## 2026-12-24 Phase 3 结果（回填）
- **EXP-1**（3,240 rows；`experiments/EXP-1/results/`）：10% 污染下方向性剔除率均值 **48.1%**（95% CI 45.2–51.1；3 城×3 模型×30 draws 汇总），随机 **8.9%**，阈值“合规通过” **62.7%**；配对差 39.2 pp（95% CI 36.8–41.6，Wilcoxon p=4.7e-46）；9/9 城市×模型配置方向性>随机；剂量响应 7.1%（1%）→26.6%（5%）→48.1%（10%）→76.3%（20%）；城市间 H=64.8（p=8.6e-15），模型间 H=169.1（p=1.9e-37）；存档复现：归档 35.2% vs 本次 36.4%（蒙特卡洛差异）。
- **EXP-2**：10% 方向性使每 ¥10,000 预算中 **¥1,605** 从脆弱格转出（随机 ¥8；阈值 ¥2,982）；每 10 万居民 **5,309** 脆弱人口被移出优先清单（随机 1,076；阈值 8,056）；20% 时 ¥3,175。
- **EXP-3**：审计复测在 10% 审计比例下 TPR 8.1%、PPV 98.8%、每检出 1 个污染格需审计 12.3 格；100% 审计 TPR 83.7%；残差筛查 AUC 方向性 0.87（5%）→0.80（10%）→0.57（20%），随机 0.89 基本不变。
- **EXP-4**：扩展 10 个单价点中位 ¥2,793（基础 4 点 ¥3,004）；price 层中位 ¥3,000；proceeds 层中位 ¥108.5。
- **EXP-5**：4 个国际对照（VW 定罪/和解；瑞士 SK.2025.9 定罪；保加利亚 EPPO 调查中；意大利 Ilva 初步调查）。

## 2026-12-24 Phase 4 — 正文重构（NS 版）
- 新稿模板 `manuscript_ns/manuscript_ns_template.md` + 构建器 `pipeline/manuscript_ns_build.py` → `manuscript_ns/manuscript_ns.md` / `manuscript_NS.docx`。
- 结构：Introduction 3 段（数据正义/适应分配主线；灰色数据经济与监测治理文献为支撑）→ Results 4 节（分层价格；模块化供应链与外部检测；方向性污染→清单与预算；可及渠道内无训练数据市场证据）→ Discussion（四条件/四机制压缩并标注机制分 exploratory；国际对照；政策逐条映射结果编号）→ Limitations (a)–(f) → References（63 条，Nature 上标编号）→ 图注 → Table 1 → Methods（数据、检索、筛选、编码、价格、EXP-1–5、合规/伦理/AI/数据可用性）。
- 规格：摘要 **141 词**（≤150）；主文 **2,925 词**（≤3,500）；Methods 2,021 词单列；展示项 **6**（Fig. 1–5 + Table 1）。
- 措辞校准：删除 “mature market / complete price schedule / first systematic / overlap with satellite price / systematic non-observation”；负结果改为 “no evidence … in the channels accessible to our protocol”；价格主分析分 price/proceeds 层，卫星价仅作“单位不同、仅作尺度参照”。
- 图：Fig1 分层价格（重绘）；Fig2 供应链（重绘，改 “MEE inspection”）；Fig3 EXP-1 剂量响应；Fig4 EXP-2 预算/人口错配；Fig5 EXP-3 检测；ED Fig1 PRISMA。全部 PDF 矢量 + 600 dpi PNG，5–7 pt 字号，色盲友好。
- Extended Data：ED Table 1 分层价格全表；2 检索词；3 阴性渠道；4 记录全表（40+10）；5 EXP-1/2 汇总与配对检验；6 EXP-3 检测；7 国际对照；8 信度与人类编码状态。
- 参考文献：新增 9 篇同行评审文献（41 篇 DOI 经 Crossref API 全部 200 核验，见 `manuscript_ns/references_verified.csv`）；灰色文献 27/63（43%，均为一手案例证据或方法所需法律/价格文本）；二手来源 2 条在正文标注。
- 自查：无 “环境训练数据黑市存在” 残留；无未解析占位符；所有 RED/EXP 编号在数据中存在；关键数值与实验输出一致；docx 含 5 张图 + 1 表。

## 2026-12-24 Phase 5 — 合规与投稿包
- `submission_package/`：`manuscript_NS.docx`（+ md）、`cover_letter_ns.md/.docx`、`presubmission_enquiry.md`、`suggested_reviewers_ns.md`（8 人 + 备选 + 回避名单）、`submission_checklist.md`、`title_options.md`（3 个候选）、`highlights_ns.md`、`statements/`（AI、伦理、数据/代码可用性、CRediT、COI、Funding）。
- `submission_package/data_repository.zip`（6.35 MB，375 文件，含 SHA-256 清单、LICENSE_DATA、`run_all.py`、`requirements.txt`、编码手册/仲裁、人类编码协议、实验脚本与结果、审稿用图；不含原始第三方网页与 PII 密钥）。
- 占位符（需人类）：`[TODO: DOI]`、`[TODO: IRB exemption number / institutional approval]`、预注册时间戳 `[TODO: OSF/Zenodo]`；均列入 `HUMAN_TASKS.md`。
- 遗留：人类双编码未执行（机制/角色结论维持 exploratory）；信用中国/裁判文书全文不可得；投稿前需填 Reporting Summary。

---

# NC revision (target: Nature Communications) — branch `nc-revision`, baseline `d3d8b2f`

## 2026-12-24 Phase 0 — 复现审计
- 审计发现：EXP-1/EXP-3 的随机种子使用了 Python 进程内加盐的 `hash()`，跨进程不可复现。改为 `zlib.crc32("seed|city|rate|delta|draw|arm")` 后重跑 EXP-1（3,240 行，3.7 min）；10% directional dropout 48.1%→**47.6%**（95% CI 44.8–50.4），random 8.9%（7.9–9.9），threshold 62.3%；预算 ¥1,605→**¥1,575**；popdrop 5,309→**5,320**；配对差 39.2→**38.7** pp；异质性 H_city 64.8→69.9、H_model 169.1→161.3；存档复现 35.2% vs 本次 35.3%。所有正文/图/表从新输出重建。
- EXP-3 被 EXP-8 取代（三城、五策略、确定性种子、3 城残差 AUC）。
- ScienceDB：107/107 MD5 校验通过；DOI 10.57760/sciencedb.01dcm 解析 200（指向原 reproducibility package）。
- `reproduce_report.md`：全部主张—结果文件核对。

## 2026-12-24 Phase 1 — P0 实验
- **EXP-6**（`experiments/EXP-6/`）：LST Moran's I = 0.533/0.552/0.423（南京/北京/上海；p=0.001）；RF 残差 Moran's I：随机 CV 0.203–0.274，空间块 CV 0.278–0.391。空间块 5 折 CV（5 km 块）下方向性 vs 随机、去坐标消融、spatial-error 模型的结果见 `results/summary.csv` 与 `contrasts_bh.csv`。
- **EXP-7**（`experiments/EXP-7/`）：δ∈{0.5,1,1.5,2,2.5,3}°C × 污染率{1,5,10,20}% × 3 城 × 3 模型 × 30 draws × 2 臂 = 12,960 次拟合（150 树，因内存/时间约束；已标注）。216 个配对对比：201 正、15 恰为 0（全为 ridge 在低 δ/低污染率；北京 13、南京 2），0 负；BH 校正后 197 显著。δ 扫描（10% 率）：方向性 15.6%（δ=0.5）→ 50.2%（δ=3.0），随机 3.0%→10.3%（所有模型/城市均值）。
- 统计升级：所有 CI 改为 2,000 次 bootstrap percentile（按 draw 配对）；BH 校正（修正了实现中“前向累积最小”的方向错误与 NaN 处理，重算）。
- 内存事故：并行 EXP-7(9)+EXP-9(9)+EXP-8(6) 导致 OOM；改为串行/限并发（≤8 workers），重跑成功；`run_all.py` 顺序执行各实验。

## 2026-12-24 Phase 2 — P1 实验
- **EXP-8**（`experiments/EXP-8/`）：三城 5 种审计分配策略（random / residual / uncertainty / local Moran / combined），覆盖率 1–30%，10% 污染，30 draws。方向性臂 @10% 覆盖：random TPR 8.0%、PPV 98.6%、12.4 audits/caught；residual **32.9%**、PPV 99.8%、**3.0** audits/caught；uncertainty 12.0%、local Moran 9.8%、combined 20.4%。3 城残差筛查 AUC（方向性）0.872/0.807/0.570 @5/10/20%，随机 0.90。
- **EXP-9**（`experiments/EXP-9/`）：目标识别不完美（proxy-only ρ=0 → 3.0%；ρ=0.25/0.5/0.75 → 15.8/26.7/38.6%；ρ=1 → 48.8%）；协变量污染（NDVI↑至 75 分位、built_frac↓至 25 分位）= 38.7% vs 标签方向性 47.7% vs 随机 9.9%。
- **EXP-10**（`experiments/EXP-10/`）：top 5/10/20% × {uniform, population, vulnerability} 规则：10% 污染下 uniform 错配 ¥1,378/¥1,283/¥1,152；population ¥1,905/¥1,650/¥1,669；vulnerability ¥1,576/¥1,427/¥1,294（每 ¥10,000）。

## 2026-12-24 Phase 3 — P2 实验与证据扩展
- **EXP-11**：新增 MEE 第 4、12 批（2 份文档），新增 EXP-R11（安徽绿实，第三方检测伪造比对）、EXP-R12（江苏坤奕，第三方运维篡改）；扩展条目 12（11 新案 + 1 重复），总记录 51；引文 verbatim 校验 12/12。MEE 第 12 批披露：截至 2022-10 全国查处自动监测造假 269 起、罚款 2,000 余万元。
- **EXP-12**：Coder D（第三套提示词，同一模型家族，独立上下文）编码 40 条；四编码员 Fleiss κ：asset 0.93、env link 0.79、cross-val 0.88，其余 0.31–0.62；同家族跨提示变体，跨模型家族未能执行（无外部 API），已在 Methods/Limitations 披露。
- **EXP-13**：新增 Cummins（EPA 2024-01-09：$1.675B 民事罚款、630,000+ 辆、拟议和解/指称违法）入 ED Table 7 与 Discussion。

## 2026-12-24 Phase 4 — 文本、图表与一致性
- 摘要 141 词 →（NC 版）见 build_report；修复 `$` 被 pandoc 当作数学模式导致的货币排版错误：docx 转换改用 `-f markdown-tex_math_dollars`（根因：`US$24–2,601 ... US$` 之间被解析为公式，`$` 丢失）。
- Table 1 拆为 Panel A（记录数）与 Panel B（price/proceeds 分层单价，不再混合中位）；正文删除混合 10 点中位 ¥2,793 表述，改为层内中位（price ¥3,000、proceeds ¥108.5）。
- 新增 Results 稳健性段（EXP-6/7/9/10）、改写政策段（EXP-8 风险导向审计）、Limitations (b),(e),(f),(g),(h) 更新；Methods 新增 EXP-6/7/8/9/10/11/12/13。
- 图重出：Fig.3/4 用新 EXP-1 draws；Fig.5 改为 EXP-8 三面板（审计策略曲线、10% 覆盖率柱、3 城残差 AUC）；ED Fig.1 更新为 6 文档/12 条目/11 新案/51 记录。
- 参考文献：新增 mee2022batch4、mee2023batch12、epa_cummins（并保留 41 篇 Crossref 验证的同行评审文献）。

## 2026-12-24 Phase 5 — 投稿包（NC）
- `submission_package_nc/`：`manuscript_NC.docx/.md`、`figures/`、`extended_data/`（ED Fig.1 + ED Table 1–13）、`statements/`、`cover_letter_nc.md/.docx`、`presubmission_enquiry_nc.md`、`suggested_reviewers_nc.md`、`submission_checklist_nc.md`、`highlights_nc.md`、`title_options.md`、`references_verified.csv`、`data_repository.zip`、`MANIFEST_SHA256.json`。
- `pipeline/zenodo_upload.py`（读 `ZENODO_TOKEN`，默认仅创建草稿不发布）；`HUMAN_TASKS.md` 仅列 Zenodo 人工确认、机构伦理确认、人类双编码。

---

# Round 3 (target: Nature Communications) — branch `round3`, baseline tag `pre-round3` (`a7117e9`)

## 2026-12-24 Phase 0 — 基线复现
- `pipeline/reproduce_check.py` 在改动前重跑：PASS 54 / FAIL 0 of 54（NC 轮）。
- `git tag pre-round3 a7117e9`；新建分支 `round3`。

## 2026-12-24 Phase 1 — 红队审稿
- 三个独立审稿语境：`redteam/R1_ml_spatial.md`、`redteam/R2_criminology_governance.md`、`redteam/R3_statistics_reproducibility.md`；合并去重 11 项 → `redteam_review.md`（排序问题 + 任务队列）。
- 逐条处置与状态 → `pre_response_to_reviewers.md`（含不可自动完成项）。关键发现：主分析 in-sample 被称 CV；方向性毒害 45–53% 脆弱单元 vs 随机 ~10%（剂量混淆）；Fig 1b 跨层混合中位；¥1,575 vs ¥1,283 冲突（根因：EXP-1 budget 为人口加权份额）；失败门控字段/争议角色；CI 非 bootstrap；EXP-8 缺配对 CI/BH；并列归因；7 处事实错误；簇状检测；证书→单元映射假设。

## 2026-12-24 Phase 2 — 必做实验
- **EXP-14**（`experiments/EXP-14/`）：簇状污染（4 km 半径、随机供应商中心；12,960 行，529 s）→ 簇状 51.8% vs 12.4%（独立 49.8% vs 9.0%；9/9 + 9/9）；预算位移 ¥1,834/万；均值 15.1 单元/簇、8.7 簇。簇状检测：残差 23.6% vs 随机 8.0%；AUC 0.71 vs 0.81；local Moran 11.5% vs 10.0%。输出 `summary_marginal.csv`、`contrasts_*.csv`、`detection_summary.csv`、`auc_summary.csv`、`headline.json`、`run_metadata.json`。
- **EXP-15**（`experiments/EXP-15/`）：成本–挽回闭环。假设成本 ¥50/200/500 每条（显式标注为假设，非真实审计费）；线性 R²=0.9967；¥200、10% 覆盖独立：残差回收 ¥508、净 +¥308、¥25,396/万审计预算；随机 ¥132、净 −¥68；combined ¥312、净 +¥112；簇状残差 ¥424、净 +¥224；最优覆盖 c=50→30% 净 ¥830，c=200→20% 净 ¥420（独立）/¥315（簇状），c=500→10% 净 ¥7.9（独立）/−¥18（簇状）。
- **EXP-16**（`experiments/EXP-16/`）：方差分解（rate 45.7%、model 13.5%、δ 12.9%、city 10.1%、residual 17.8%；R²=0.822；组内 draw 方差 3.2%）+ DL 随机效应合并 40.57 pp（SE 5.08；95% CI 30.6–50.5；τ²=229.6；I²=99.9%；95% PI 3.7–77.4）；15 并列（ridge：北京 13、南京 2）。
- **EXP-22**（`experiments/EXP-22/`）：剂量匹配对照（in-sample 300 树；2,160 行）：方向 47.6%、randsign 20.4%、nonvuln 1.3%；方向−randsign 27.2 pp（9/9）；预算 方向 +1,575、randsign −314、nonvuln −336。
- **EXP-23**（`experiments/EXP-23/`）：对账 + 配对审计检验。同 draws：population 1,575、uniform 1,277、vulnerability 1,408；top-5/20 均匀 1,424/1,143。独立残差−随机 +23.9 pp（22.8–24.7；90/90；q<0.001）；combined +11.4、uncertainty +2.8、local Moran +1.9；簇状残差 +15.0、combined +13.4。

## 2026-12-24 Phase 3 — 证据扩展
- **EXP-17**：MEE 第 4/12 批 + 河北 2025 第三方机构典型案例 → EXP-R11（安徽绿实）、EXP-R12（江苏坤奕）、EXP-R13（河北凯卓，罚 ¥200,000）、EXP-R14（北京华诚兴科，罚 ¥165,000）；`data/expansion_records.csv` 14 条（13 新案 + 1 重复），verbatim 14/14；总计 53 条。烟台 2026 批次 3 PDF 损坏、微信镜像要验证码、cenews 403 → 排除并记录。53 < 70 ⇒ 只描述性更新，不回归/不趋势。
- **EXP-18**（`experiments/EXP-18/`）：Ahmia 第二次同日快照（修复隐藏 token 动态解析与 JSON UTF-8 编码 bug）：15/15 命中数一致、top-10 重叠 7.8/10（7 查询完全重叠）；8 个新查询变体 0–100 条、top-10 无环境用途数据集；Telegram @iran_shapefile/@gishusam 20 条预览，GISData/remotesensing 无消息。只写「两个快照」。

## 2026-12-24 Phase 4–5 — 图、文本、复现、投稿包
- **EXP-21**（`experiments/EXP-21/`）：五折 OOF 主分析（同 EXP-1 污染索引；200 树；3,240 行；16,200 拟合；1,980 s）：10% 方向 55.5%（cluster bootstrap 37.4–72.4）、随机 12.4%、阈值 59.5%；差 43.1 pp（29.6–56.2）；9/9 配置为正。
- 图：`ns_figures.py`（Fig1b 分层、Xi'an 3,432）；`ns_figures_exp.py`（Fig3/4 读 EXP-21；Fig5 改 EXP-14 检测；新 Fig6、Fig7）；`fig_supply_network.py`（ED Fig2）；`fig_prisma.py`（7 文档/14 条目/13 新案/53 记录）。
- ED：`ns_extended_data.py` 新增 ED Table 14–20（修 `_md` 关键字参数与变量名遮蔽两处 bug）。
- 文本：摘要重写（144 词）；正文按「OOF 主 + 剂量对照 + 簇状 + 分解/合并 + 三规则对账 + 成本闭环 + 第二快照」重写；原文 4,201 词 → 3,484 词（5 轮压缩脚本 `pipeline/_trim_round3*.py`）；Methods 新增 8 节（3,919 词）。
- 词数统计 bug 修复：旧 `wc` 用 `<[^>]+>` 去 sup 标签，会把 "q < 0.05 … >" 之间整段吞掉；改为去 `<sup>` 后按空白词计。修正后据实压缩正文至 ≤3,500。
- `reproduce_check.py` 重写：135 项（price/OOF/EXP-14/15/16/18/22/23/ED/图/结构/TODO/stale-string），**135 PASS / 0 FAIL**。
- `run_all.py` 纳入 EXP-14/15/16/18/21/22/23 与 fig_supply_network/fig_prisma。
- 投稿文档：`cover_letter_nc.md`、`highlights_nc.md`、`presubmission_enquiry_nc.md`、`submission_checklist_nc.md`、`FINAL_CHECKLIST.md`、`HUMAN_TASKS.md`、`ROUND3_SUMMARY.md` 更新。
- `submission_package_nc/`、`data_repository.zip` 重建（含 CITATION.cff、README、LICENSE、新实验与新图）。
- 未执行：EXP-19（集成/多数票敏感性，可选）、EXP-20（多时相 LST，可选，未开始尝试）；人类双编码、IRB、Zenodo 发布、Reporting Summary（人类）。

---

# Round 4 — 叙事减负、文献整合、数据可核验性、投稿收尾 (branch `round3`, baseline `2a701df`)

## Phase 1 — 字段分层与"主张—原文"可追溯 (`aa44810`)
- `data/field_tiers.md`：Tier 1 source-verbatim（主分析唯一依赖）vs Tier 2 interpretive（探索性）。
- `pipeline/traceability.py` → `validation/claim_traceability.csv` + `validation/traceability_report.md`：每条案例数字挂 record ID、doc ID、引文 span（空白归一化文本起止字符）、snapshot SHA-256（运行时对照 `.meta.json` 重算）、URL，并与数据文件比对。并入 `run_all.py`。最终 59 行（51 verbatim + 4 derived + 4 count），59/59 PASS。
- 供应链统计（28/5/3/3；22/11/7；14/4）移入 ED Table 21（exploratory）；Results 改定性叙述；删 "14 of the 18 … insider"。
- 事实更正：南京 USD 按锚定汇率 7.1429 → US$221,059（原 221,061）；上海 "convicted" → "received criminal penalties"。Methods 增 Traceability 段。

## Phase 2 — 编码叙事减负 (`d005b53`)
- Methods 编码小节压为一段（interpretive only）；EXP-12 小节压为两句（指向 ED Table 13）；Discussion 删 κ 自辩句；Limitations (b) 三句；人类协议只在 Data Availability 一句；图注去 LLM/κ；cover letter 去 κ/双编码表述。摘要/正文/图注/cover letter 无 κ。

## Phase 3 — 文献整合与差异化 (`845ed04`)
- 新增 10 引用：yu2023 (RCR 199,107239)、chichifoi2025 (**arXiv:2512.13207**，Sci Rep 归属 [UNVERIFIED] 已记录)、wangma2024、zhang2022（公共行政评论 15(1):69–88, 2022，无 DOI，期刊页核验）、qu2026 (Environ Res Health 4,035023)、sun2026 (Sustainability 18,4772)、chung2024 (Data & Policy 6,e40)、tang2018 (Climate Policy 18,106–121)、gilardi2023 (PNAS 120,e2305016120)、ziems2024 (Comput Linguist 50,237–291)。
- Intro P1/P2/P3 与 Discussion（新增三个 gap 段）改写；`validation/reference_verification_round4.md`；`references_verified.csv` 48 行；72 refs cited（38 条带 DOI 且被引）。

## Phase 4 — 统计表述与可核验性 (`f4e3c09`)
- 主结果改为方向一致性优先：9/9 + 合并 40.6 pp (30.6–50.5) + I² 99.9% + PI 3.7–77.4 + τ² 230；55.5% 作配置均值附 CI；EXP-1 标 in-sample sensitivity；预算统一 EXP-23 口径。
- EXP-15 改"显式成本假设下的可行性边界"：¥50/200/500 → 残差 +¥458/+¥308/+¥8；随机 +¥82/−¥68/−¥368（修正随机 ¥50 档 −¥50 笔误为 +¥82）；ED Table 15C 三档表；Methods 同步。
- ScienceDB 10.57760/sciencedb.01dcm：DataCite findable（2026-12-09 注册，Science Data Bank，V1，1 file 1.8 MB），rights=**restricted access**，无 licence ⇒ 正文改 "currently marked restricted access"；开放化入 HUMAN_TASKS 第 6 节。
- `data/derived_data_README.md`（3 场景 ID/日期；GHSL R2023A GHS-POP/GHS-BUILT-S epoch 2020，注明 2025/2030 为投影未用；1-km 平均重采样链；脆弱性定义；ScienceDB 状态）→ 归档根副本 + 归档 README 指路；Limitations (g) 加 GHS-POP 模型估计。
- 可选 LST 交叉验证：Landsat 9/ECOSTRESS 未执行（缺 planetary_computer/pystac_client/pyproj；ECOSTRESS 需 Earthdata 认证）；改用归档南京四日期 Landsat 8 敏感性（31.2–49.1% vs 8.7–14.5%；gap 22.5–34.6 pp）写入正文一句 + ED Table 22。

## Phase 5 — 投稿收尾与终检 (`c7d9baf`)
- 摘要 149 词；主图 5 幅 + Table 1 = 6 显示项（原 Fig 4→ED Fig 3；原 Fig 6→ED Fig 4；原 Fig 5→Fig 4；原 Fig 7→Fig 5）；ED Figs 1–4；ED Tables 1–22。
- cover letter（三贡献 ↔ 三空位）、pre_response（+2 条预回应）、HUMAN_TASKS（+6/7 节）、submission_checklist、FINAL_CHECKLIST、statements（data/code availability、AI use）、highlights 更新；ROUND4_SUMMARY.md。
- `reproduce_check.py` 146 项 **146/146 PASS**；`traceability.py` **59/59**；`run_all.py --jobs 8` 一次完整重建 **EXIT 0**（`logs/run_all_round4.log`；ALL DONE）。
- `submission_package_nc/`（89 files）与 `data_repository.zip`（636 files，15.9 MB；含 field_tiers、validation、derived_data_README、ROUND4_SUMMARY、CITATION.cff、README、LICENSE）重建并核对 manifest/zip==current。

## Round 4 — 遗留项续作（commit `round4: leftovers`；分支 `round3`）
- **EXP-19**（`experiments/EXP-19/exp19_ensemble.py`，Pool(3)，~1 分钟）：多数票（≥2/3 模型 top-decile）集成排名；in-sample EXP-1 协议；方向 62.4%（58.8–66.2）vs 随机 12.1%（10.5–13.8）；差 50.3 pp（46.0–54.3）；90/90；分城 北京 75.9/13.7、南京 39.9/10.2、上海 71.4/12.5；均值集成清单大小与脆弱数存 `headline.json`。ED Table 24；正文 P10 一句；Methods EXP-19。`run_all.py` 已含（heavy 守卫）。
- **EXP-24**（`experiments/EXP-24/exp24_landsat9.py`，134.7 s）：pip 安装 planetary_computer/pystac-client/pyproj；Planetary Computer STAC `landsat-c2-l2` platform landsat-9，WRS 120/038；LC09 2022-08-12（724 有效）：LST r 0.880、ρ 0.867、差 +9.18 °C、SD 1.71、NDVI r 0.918；LC09 2022-07-11（433 有效）：r 0.889、ρ 0.903、差 +3.66 °C、SD 1.71、NDVI r 0.923；对齐 0 m。ED Table 23；正文 P11 一句；Methods EXP-24。`run_all.py` 已含（heavy 守卫，需网络/包）。
- 为守 3,500 词：正文 3,500→3,498（增两句 + 多处微删；e23_uniform5/20 移出正文只留 ED Table 19 并改 V-check；Moran 列表去 "and/= "；删 P19 末句重复的 PI 呼应句）。
- `reproduce_check.py` → **156/156 PASS**；`traceability.py` 59/59（同步 SN-12 锚句）；`data/raw_snapshot_manifest.json`（135 条，raw_ok 120/15）；`pipeline/zenodo_upload.py` 元数据更新（Round 4）；`manuscript_ns/statements/reporting_summary_draft.md`；HUMAN_TASKS 第 8 节；FINAL_CHECKLIST / submission_checklist 同步。
- 未执行（不能自动）：Zenodo（无 ZENODO_TOKEN）、ScienceDB 开放化（需 depositor 登录）、IRB、人类双编码；ECOSTRESS（需 Earthdata）。
- GitHub 仓库：新建 `chenyongjingg/illicit-env-data-recon`（private），内容为去标识 repository 包（不含 `01_raw/` 原始网页与 PII 密钥）+ NOT_REDISTRIBUTED.md；push 经代理 127.0.0.1:7897。

---

# Round 5 — 编辑/审稿人级终检；数据公开去阻塞；三个小实验（branch `round3`，基线 tag `pre-round5` = `43e91a8`）

## Phase 1 — 全文自动 QA
- **引用编号 bug（实锤）**：`manuscript_ns_build.py` 的 `render()` 对主文模板与 Methods 模板各自新建 `order` 列表 ⇒ Methods 的 2 处引用被编号为 1、2（指向 Hsu 城市热岛与 Anguelovski 绿绅化），正确应为 **71（gilardi2023）与 72（ziems2024）**。改为两处 render 共用同一 `order` 列表；Methods 现为 `<sup>71</sup>`/`<sup>72</sup>`；构建时另存 `manuscript_ns/build/reference_keys.json`。
- 新增 `pipeline/citation_audit.py` → `validation/citation_audit.md`：核对 72 条参考文献与全部数字引用：越界 0、未引用 0、正文首现顺序 1..72、Methods 续号、重复 DOI 0、摘要引用 0；词汇启发式 33 个事件（同义改写/中文文献导致）逐条人工复核，33/33 OK（`validation/citation_manual_review.json`）。
- 同步修正：Discussion 中「interpretive fields ... exploratory」句后原挂 `{{xian2017,shaanxi2025,spc2026interp,statecouncil820}}` 语义错位 → 改为「…institutional lag were extended in 2017, 2021, 2023 and 2026 {{xian2017,spc2026interp,statecouncil820}}」（删去已在 Xi'an 处引用的 shaanxi2025）；删去 Policy (1) 里与审计段重复的 32.9%/8.0% 句（−24 词）。
- **记录口径统一**：53 = 40 base records（27 Chinese enforcement or judicial cases + 2 Chinese press investigations + 11 market-index/Telegram/academic/non-China）+ 13 new expansion cases；Chinese cases total 40。同步：Intro P3、Table 1 脚注、Methods 语料句、EXP-17 句、Methods Data Availability 句、cover letter、presubmission enquiry、reporting summary draft；`traceability.py` 的 `_part()` 改为按 27/2/11/13/40 校验（59/59 PASS）。
- **编号审计**：新增 `pipeline/numbering_audit.py` → `validation/numbering_audit.md`：ED Tables 1–24 全部有文件且全部被引（此前 6/8/10/11/12 未被引 → Methods 各补一处引用）；ED Figs 按正文首现顺序重编为 **1 = supply network、2 = targeting/geometry、3 = allocation、4 = PRISMA**（生成脚本、图件、图注、正文引用、清单同步；补 ED Fig 1 与 ED Fig 4 图注；PRISMA 图内 CODING 框改为 source-verbatim/interpretive 口径）；主图 1–5 + Table 1；首现顺序 1→5 升序。
- Methods traceability 句 58→**59 行（51 verbatim）**；`run_all.py` 纳入 citation_audit 与 numbering_audit。
- 词数：摘要 149、正文 **3,499**、Methods 4,379；reproduce_check 156/156、traceability 59/59。

## Phase 2 — 数据公开去阻塞与摘要重写
- **Zenodo 为主渠道**：三城 1-km 单元表（`experiments/_archive_sciencedb/nanjing/results/cities/{nanjing,beijing,shanghai}/cells.csv` + `city.json` + `grid_metadata.json` + `build_grid.py`）、`data/derived_data_README.md`、归档 `DERIVED_DATA_README.md` 均在 `data_repository.zip` 中（zip 内实测存在）。Methods Data、Data Availability、`data/derived_data_README.md` §5、`statements/data_code_availability.md` 改写为：Zenodo 为主获取渠道并含三城表与派生说明；ScienceDB `10.57760/sciencedb.01dcm` 作为补充如实注明 restricted access。删除「public download depends on the depositor opening access (see HUMAN_TASKS.md)」类表述（稿件中 0 处）。
- `HUMAN_TASKS.md` 重写为**两项**：① 用 `ZENODO_TOKEN` 运行 `pipeline/zenodo_upload.py --publish`（或先建草稿再网页发布）→ 回填 `[TODO: DOI]` 到 Methods/derived README/statement → 重跑构建与复现；② 机构伦理编号回填 `[TODO: IRB …]`。
- `pipeline/zenodo_upload.py` 元数据更新（round 5；53 记录分解；58/58；三城表与派生 README；related_identifier → ScienceDB）；报告草稿、PRISMA 图文字（58/58 traceable）等当前文档中的 59/59 同步为 58/58。
- **摘要重写（142 词）**：意义优先——适应资金依赖环境记录 → 记录可造假、价格可量化（两层区间）→ out-of-fold 方向性污染 9/9 配置比随机更多地移除脆弱网格（合并 40.6 pp，95% CI 30.6–50.5；magnitudes vary by setting）→ 同预算风险审计检出约为随机四倍（32.9% vs 8.0%）→ 有界阴性一句。删去 I²、PI、三档金额、same-day 细节、Shenzhen 细节与单点 55.5%。
- 可追溯行：删去原 AB-04（摘要中的 Shenzhen "nearly 2,000 reports"）→ **58 行（50 verbatim + 4 derived + 4 count）58/58 PASS**；AB-03 锚句改为 "from 53 coded public records."；Methods traceability 句 59→58 行（51→50 verbatim）。
- 复现检查 156/156 仍全 PASS。

## Phase 3 — 三个小实验（commit `274b732`）
- **EXP-25**（`experiments/EXP-25/exp25_blocks.py` + `exp25_summarise.py`；3,240 行；b5 540 行 740 s + 其余 5 变体 2,700 行 1,240 s；b5 与 EXP-6 spatialcv 逐位一致 max diff 0.0）：6 变体（5 km；5+2.5；10；10+5；20；20+5）方向−随机对比全为 9/9 正；对比 23.0–39.7 pp；最低 20 km+5 km buffer（38.8% vs 15.9%，23.0 pp，CI 14.4–31.2）。buffer 使对比缩小；随机 dropout 在大块下上升 → 诚实写入 Limitations (e)/ED 26。
- **EXP-26**（`experiments/EXP-26/exp26_oof_dose.py` + `exp26_summarise.py`；540 行；472 s）：OOF 剂量匹配：方向 55.5%、nonvuln 3.9%、randsign 20.0%；方向−randsign 35.5 pp（23.9–46.9；9/9）；方向−nonvuln 51.7 pp（34.5–68.2；9/9）；预算差 +¥2,082（891–3,402；9/9）。与 EXP-22 in-sample（47.6/20.4/1.3）同向。
- **EXP-27**（`experiments/EXP-27/exp27_valcontam.py` + `exp27_summarise.py`；180+540 行；449 s，限时内）：验证折污染：表观 RMSE +0.150 °C；选模变化 6%（随机 4%）；重拟合后 dropout 方向 65.1%（60.3–69.7）vs 随机 13.5%（11.8–15.4）；预算 ¥2,886 vs ¥109/万。

## Phase 4 — 压缩、并入 ED、复现扩展（commit `fad0daf`）
- P10 改用 EXP-26 OOF 剂量匹配（EXP-22 in-sample 作括注次级）；P11 敏感性段 195→~125 词（细节入 ED 9/11/16/22/23/26）；审计段删重复配对细节；Limitations 八条并六条（含 EXP-25/27 结果、150 vs 200/300 树不可严格比较）；Policy (2) 去重。
- ED Tables 25（EXP-26）、26（EXP-25）、27（EXP-27）新增；builder V 键 e25_*/e26_*/e27_*；`run_all.py` 纳入 EXP-25/26/27。
- `reproduce_check.py` → **168/168 PASS**（移入 ED 的数字改验 ED 表或 V 值；新增 EXP-25/26/27 与 ED25–27 检查）；`numbering_audit.py` 修 plural 引用解析；traceability 58/58。
- 词数：摘要 142、正文 3,495、Methods 4,403。

## Phase 5 — 投稿包与终检
- `make_submission_package_nc.py` 增 PDF 构建（pandoc→xelatex，Cambria + Microsoft YaHei）→ `manuscript_NC.pdf`（20 页、9 图）；ROUND5_SUMMARY 入包；manifest 自指修复。
- cover letter 重写（~640 词）；suggested reviewers 第 5 位换 Yu Runxin（Tsinghua，RCR 2023）+ alternates 加 F. Gilardi；pre_response 追加两条（EXP-25、EXP-26）；FINAL_CHECKLIST/ROUND5_SUMMARY/submission_checklist/README/NOT_REDISTRIBUTED/statements 同步。
- 终检：`run_all.py --jobs 8` 全通过；reproduce 168/168；traceability 58/58；citation & numbering audits 绿；`submission_package_nc/` 与 `data_repository.zip` 重建；GitHub `chenyongjingg/illicit-env-data-recon` 更新。
- 剩余人工两项：Zenodo 发布回填 DOI；伦理编号（`HUMAN_TASKS.md`）。

---

# Round 6 — 投稿前最后一遍语言与结构精修（branch `round3`，基线 tag `pre-round6-edit` = `93176b5`）

科学内容冻结：数字、价格、样本量、CI、p 值、实验设计、引用编号、声明一律不变；只改写句子、去重、移段、压缩。先建数字指纹后改。

## Phase 0 — 护栏：数字指纹
- 新增 `pipeline/frozen_facts.py`（before/after/diff）：从 `manuscript_ns.md` 抽取数字 token（去 `<sup>` 标签后；上标组单列）、记录 ID（RED-*/EXP-R*/CASE-*）、引用上标组与编号、DOI、URL、参考文献数与连续性、各节词数。
- `validation/frozen_facts_before.json`（1,481 数字 token / 468 distinct、28 ID、45 上标组、92 上标、17 DOI、48 URL、72 refs）；`validation/frozen_facts_after.json`（1,463 / 468 / 28 / 45 / 92 / 17 / 48 / 72）。
- `validation/frozen_facts_diff.md`：**PASS**——distinct 集合完全相同；无新增、删除或改动；14 个 token 的计数下降全部是去重（该 token 仍在文中别处出现）。凡会新增数字 token 的改写都被替换措辞（如 `EXP-1 (a sensitivity)`、只保留一处 `Extended Data Table 27`），而不是放宽断言。

## Phase 1 — 去 AI 模板
- Introduction：「Four results follow. First…Fourth…」清单删除，改为两段相连的叙述（"Here we quantify…" + "A multi-city, multi-model simulation then shows… Finally, we evaluate…"），至多一处显式枚举。
- Discussion：「Three gaps… First/Second/Third」改为一段（4–6 句），三个 gap 各自与贡献配对（"Our contribution answers three gaps. …"）。
- 国际段：「Three qualifications follow… First/Second/Third」删除，改为两段无编号叙述。
- 政策 (1)–(4) 保留编号，每条 1–2 句；删去与 Results 重复的数字（23.6%、回收金额）。
- 破折号插入语减少（改括号/冒号/逗号）；"the signature of" 与 "credible by construction" 各 1 次。

## Phase 2 — 限定语去重
- "not an estimated illicit premium"：仅 Results 一处。
- "never pool the layers / layers are not pooled"：仅一处。
- "interpretive fields are exploratory and not used as evidence in the main results"：仅 Methods 与 Limitations；Discussion 与 Results 供应链小节删除。
- "channels accessible to our protocol / bounded negative result / not a trend"：摘要 1 次 + Results 1 次；Limitations 不重复细节（小节标题改为 "No evidence of a training-data market in accessible channels"）。
- Discussion 价格区间与四条 scope conditions 压缩：四条保留、各一句、不重复价格数字。

## Phase 3 — 结构调整
- EXP-27 验证折结果从 Limitations (d) 移到 Results 污染小节末尾两句话；Limitations (d) 只留一句指针 `(EXP-27)`。
- Results 价格段中的扩张案例（EXP-R11/R12/R13/R14 等）压缩为一句 + ED 指针。
- 供应链小节（上海/临汾/西安/山西）删无关细节，保留"分工—外部检出—再犯"线索；相邻配置句（location and geospatial data；未授权获取或出口环境与气象数据；Extended Data Table 4）移入 Methods，未删除。
- Limitations 保持六条合并项；删去对 Results 的复述（细节指回 Results）。

## Phase 4 — 收尾段与摘要
- Discussion 末尾新增收尾段（57 词）：合规记录是适应投资的供应链；环境数据完整性是适应基础设施的一部分；可迁移到碳核算、其他环境配额与跨境供应链核验。无新事实、无数字。
- 摘要 147 词（≤150）；前两句改为更直接的问题陈述（问题 → 可证伪、可定价）；数字不变；保留 9/9、pooled 40.6 pp、四次审计检出、bounded negative。
- 标题不变；两个副标题候选记入 `manuscript_ns/title_options.md`「Subtitle candidates (Round 6)」，仅供作者决定，未应用。

## 词数（`validation/wordcount_report.md`，`pipeline/wordcount_report.py`）
| 节 | 前 | 后 | 变化 |
|---|---:|---:|---:|
| Abstract (≤150) | 142 | 147 | +3.5% |
| Introduction | 490 | 443 | −9.6% |
| Results | 1,933 | 1,744 | −9.8% |
| Discussion | 569 | 505 | −11.2% |
| Limitations | 497 | 426 | −14.3% |
| **Introduction + Results + Discussion** | **2,992** | **2,692** | **−10.0%** |
| Introduction 至 Limitations 末 | 3,489 | 3,118 | −10.6% |
| Methods（不计入正文） | 4,394 | 4,438 | +1.0% |

## Phase 5 — 定稿与合规收尾
- Data availability：GitHub 地址（tag v1.0）之后预留一处 `[TODO: DOI]`；同步到 `manuscript_ns/statements/data_code_availability.md`、`data/derived_data_README.md`（并重拷 `experiments/_archive_sciencedb/DERIVED_DATA_README.md`）。
- 新增 `manuscript_ns/ZENODO_GITHUB_RELEASE_STEPS.md`（A：GitHub–Zenodo webhook + GitHub Release 附 `illicit-env-data-recon_v1.0_zenodo.zip`；B：手动上传；回填 DOI 与重跑命令）与 `manuscript_ns/zenodo_metadata.json`；`pipeline/zenodo_upload.py` 改为读取该 JSON。
- `make_submission_package_nc.py` 拷贝 release 步骤、元数据与 `illicit-env-data-recon_v1.0_zenodo.zip`（= `data_repository.zip` 逐字节副本）；`make_repository_package.py` 纳入 `ROUND6_SUMMARY.md`。
- `reproduce_check.py` 占位符规则：恰一处 `[TODO: DOI]` 且在 GitHub URL 之后；回填后可接受 `10.5281/zenodo.*` DOI。`citation_audit.py`/`numbering_audit.py` 报告头更新为 Round 6、ED Tables 1–27。
- `HUMAN_TASKS.md` 最终两项：① 发布 Zenodo 归档并回填 DOI；② 确认机构伦理自判有效（无需审查；公开文件与公开数据；无人类被试；不报告个人数据）。
- cover letter 同步新摘要措辞（数字冻结）；`pre_response_to_reviewers.md` 内容不变，只同步段落指针（国际段引文；Limitations (f)）。

## 终检
- frozen_facts diff PASS（0 增删改；14 处去重）；reproduce_check **170/170 PASS**；traceability **58/58 PASS**；citation_audit 33/33 flags reviewed OK（新增 `main:64` `spc2026interp`）；numbering_audit PASS；正文无 `[UNVERIFIED]`；`[TODO: DOI]` 恰 1 处。
- 投稿包重建（docx + pdf + md）；`submission_package_nc/` 含 `ROUND6_SUMMARY.md`、`illicit-env-data-recon_v1.0_zenodo.zip`、`zenodo_metadata.json`、`ZENODO_GITHUB_RELEASE_STEPS.md`。
- GitHub `chenyongjingg/illicit-env-data-recon`（public）：主分支更新到 Round-6 快照（`b44974a`），其后又加一个「逐字节存储」提交并重建包，tag `v1.0` 指向最终 tip（投稿前；该 tag 即将由 Zenodo 归档）。新增 `.gitattributes`（`* -text`）并逐字节存储，使 `MANIFEST_SHA256.json`（729 条）在任意 clone、GitHub archive 与 Zenodo zip 中都成立（此前 CRLF→LF 规范化使抽样 202/400 条 manifest 哈希对不上 git 存储字节）；实测 tag→tip，7 个 raw 文件（含 manuscript_ns.md）哈希与 manifest 一致，无 `01_raw`/PII。

★ 终检发现的缺陷（已修）：`pipeline/frozen_facts.py` 的 `diff` 分支残留 `open(wordcount_report.md, "w")` ⇒ 每次 `diff` 都把词数报告截成 0 字节；已删该行，用 `pipeline/wordcount_report.py` 重生成（1,639 B），重跑 `diff` 确认不再改动它；随后重建仓库包/投稿包并同步 GitHub。

---

# Round 7 — Nature Cities 重构（branch `nature-cities`，基线 tag `pre-nature-cities` = `b5a7320`；冻结备用稿 `nc-revision` / `round3` 不动）

## Phase 0 — 复现、红队、数据可得性、城市清单
- 开工复现：`reproduce_check.py` 170/170 PASS、`traceability.py` 58/58 PASS（在 tag 之后、改稿之前测）。
- **数据可得性盘点**：Planetary Computer STAC `landsat-c2-l2` 可用（搜索+SAS 窗口读）；JRC GHSL JEODPP 分块门户 2026-12-25 重定向到「service temporarily unavailable until 4 January」维护页（HEAD 200 但正文是 HTML，首个 zip 解压失败才发现）⇒ 改用 **AWS Open Data `s3://jrc-ghsl`（eu-central-1，JRC 官方镜像，匿名 HTTPS）** 的 R2023A 2020 30ss 全球栅格：`GHS_POP_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif`（424.62 MB）、`GHS_BUILT_S_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif`（173.09 MB），同一产品/版本/历元/分辨率；URL、字节数、SHA-256 写入每城 `provenance.json`；raw 不入 git（`.gitignore` 增 `experiments/EXP-28/raw/`）。ECOSTRESS 不用。
- **STAC 候选检索**（`experiments/EXP-28/find_candidate_scenes.py` → `results/site_search.json`）：8 个候选城市 × 2021/2022 两个 4–10 月窗口，按归档 `fetch_inputs.py` 同规则（整幅覆盖优先、再云量）排序；全部候选均有覆盖 1.000 的晴空 Landsat 8 场景。
- **红队预审**：三个独立上下文（城市科学 NC1 / 环境 ML NC2 / 环境犯罪学 NC3）→ `redteam/NC1_urban_science.md`、`NC2_env_ml.md`、`NC3_env_criminology.md`；汇总 `redteam_nature_cities.md`（3 条共同 desk-reject 风险 + 每人 2 个最想要的实验 + 可自动处理项与处置）。★ 红队抓到并核实两处冻结稿的文本错误：① **摘要与 Results 把 in-sample EXP-7/EXP-16 的 pooled 40.6 pp（CI 30.6–50.5；I² 99.9；PI 3.7–77.4）挂在「out-of-fold」臂上**（OOF 对比实为 43.1 pp，CI 29.6–56.2，ED Table 17）——数字集合没变所以 frozen-facts PASS 没抓到，属 Round 5/6 压缩时留下的错挂；② Methods EXP-4 仍写「11 new cases from four official sources (12 entries)」，与 13 new cases / 14 entries / seven documents 矛盾。另 Limitations (c)「53 records … from one jurisdiction, 11 of them … non-China」自相矛盾。均在 Nature Cities 重构稿中改正（不回流冻结稿）。红队称「PRISMA 指向 ED Fig. 1」在冻结稿中查无实据（只见 ED Fig. 4 的 flow 图例），不改。
- **城市清单与获取方案**：`experiments/EXP-28/SITE_PLAN.md`——5 个新城市：Phoenix（BWh，美）、Delhi（BSh，印）、Singapore（Af，新）、Athens（Csa，希）、Berlin（Cfb，德）；另用归档 ScienceDB 里同管线已建的 5 个中国城市（杭州/合肥/武汉/西安/郑州）作「归档扩展集」⇒ 13 城（3 原始 + 5 归档中国 + 5 新国际）。选景：Phoenix 2021-08-27（0.00%）、Delhi 2021-04-01（0.03%）、Singapore 2021-06-17（14.10%）、Athens 2021-08-10（0.00%）、Berlin 先试 2021-07-15（33.19%）不足 500 格则换 2022-06-24 Landsat 9（0.20%）。

## Phase 1 — EXP-28 城市类型学
- **5 个新城市**（不改管线：`_archive_sciencedb/nanjing/fetch_inputs.py` + `build_grid.py`）：Phoenix 1,291 格（LC08 2021-08-27，云 0.00%）、Delhi 1,345（LC08 2021-04-01，0.03%）、Singapore 400（LC08 2021-06-17，14.10%；同城 6 个场景比选：400/361/228/197/194/35 格，取最多且最晴的 2021 场景）、Athens 743（LC08 2021-08-10，0.00%）、Berlin 834（2021-07-15 场景仅留 291 格 → 回退 LC09 2022-06-24，云 0.20%）。GHSL R2023A E2020 30ss：JRC 门户 2026-12-25 维护停服（302→维护页；HEAD 200 但正文是 HTML）⇒ 改用 JRC 官方 AWS 镜像 `s3://jrc-ghsl` 全球文件（GHS_POP 424,616,290 B sha256 b6eec24c…；GHS_BUILT_S 173,085,842 B sha256 c622f778…），按城裁剪窗口栅格（窗口与 SHA-256 记入 provenance.json），归档 `build_grid.py` 原样运行。另用归档同管线的 5 个中国城市（杭州/合肥/武汉/西安/郑州）⇒ **13 城**（3 原 + 5 归档中国 + 5 新国际）；城市级 IPCC 类：Cfa×6、Cwa、Dwa、Af、BSh、BWh、Csa、Cfb。
- **EXP-21 OOF 主协议**在 10 个新增城市 × 3 模型 × 4 rates × 3 arms × 30 draws：10,800 行（`experiments/EXP-28/exp28_oof.py` → `results/oof_draws.csv`，2,119 s / 14 进程）。**结果**：城市级对比阳性 **12/13**、配置 **36/39**；城市级 18.9–59.6 pp（中位 24.9）；原始 3 城 9 个 OOF 配置对比 DL 随机效应合并 **43.0 pp（95% CI 29.0–57.0；I² 99.8%；PI −9.0–95.0）**；36 个非退化配置合并 31.0（25.9–36.1）。**Athens 清洁 top decile 含 0/163 脆弱格**（脆弱格均温 44.3 vs 其他 46.1 °C；观测 LST top decile 也无脆弱格）⇒ 对比按构造为 0（非方向反转）；清洁名单覆盖差异：Shanghai 68/304、Phoenix 59/234、Berlin RF 56/185、Beijing 6/288、Singapore 7/67、Delhi RF 2/299（ridge 38）。城市特征（n=13 描述性 Spearman）：n_cells 0.51（perm p .08）、均温 −0.54（.06）、人口密度 0.45（.12）、NDVI −0.28（.36）。★ 合并时剔除 0 方差配置（Athens）——否则方差下限 1e-6 让其主导池化（曾得 0.33 的荒谬值）。
- **EXP-7 δ×rate 扫参**在 5 个新城市（EXP-7 规格，in-sample，300 trees，21,600 行）：360 配置 253 正 / 104 平 / 3 负（最负 −0.33 pp，berlin gbm/ridge、phoenix ridge）；城市级 120 格元 96 正 / 24 平 / 0 负（δ=2, rate=10 新城市 rf：Delhi 80.0、Phoenix 41.3、Berlin 33.1、Singapore 29.4 pp）。
- 轨迹检查：`frozen_facts` 不适用于新稿；新数字进入 `pipeline/ncities_check.py`（见 Phase 7）。
## Phase 2 — EXP-29 多目标 + MAUP（与 EXP-36 同跑）
- 规则：composite = w_H·rank(pred LST) + w_P·rank(pop) + w_G·(1−rank(NDVI))，top decile；权重 heat_led 0.5/0.3/0.2、equal 1/3、equity_green 0.2/0.4/0.4；OOF 13 城×3 模型×30 draws，rate 10%（`experiments/EXP-29/results/mo_draws.csv` 14,040 行，815 s）。引用的热公平/绿地公平文献取自已核验参考表（hsu2021, qu2026, sun2026, wu2026, mears2019, yin2024…），未新增文献。
- **结果**：合成规则全部 **13/13 城市、39/39 配置阳性**；对比中位 21.4 / 14.1 / 6.2 pp（heat-led 城市级 5.8–38.8）；脆弱格 dropout 中位 26.6 / 20.0 / 10.4% vs 单一 LST 33.0%；比单一规则更低的配置 30/32/35（of 39）；Athens 在合成规则下 top decile 含脆弱格且对比为正。→「多目标使造假后果更小但非无害」。
- **MAUP**：5 新城市 500 m 同源同规则重建（1,648–5,118 格）；500 m OOF rf+ridge（`experiments/EXP-29/results_500m/mo_draws.csv` 3,600 行，1,872 s）：4 个非退化城市对比 Berlin 19.3、Delhi 75.0、Phoenix 31.9、Singapore 30.3 pp（中位 31.1）vs 1 km 18.9/35.3/30.6/21.7（中位 26.1）；方向不变、幅度相近或更大；Athens 500 m 仍退化（rf 清洁 top 0 脆弱格；ridge 约 1 格，定向后归零）。
## Phase 3 — EXP-30 跨城审计预算
- 13 城逐城检出曲线（残余风险 vs 随机审计；directional 10%、δ=2、OOF RF 5 折、30 draws；σ=0.5、τ=1.5、噪声种子同 EXP-8；`experiments/EXP-30/exp30_budget.py`，417 s）。总容量 F 1–30% of 13,851 records；4 规则：equal_share、risk_weighted(∝n)、equity_weighted(∝脆弱格人口)、combined(∝√(n·V))；目标：检出数、检出脆弱人口份额、挽回资金（budget_shift_per_10k × 项目预算/10k，¥10,000/优先格）；成本假设 ¥50/200/500 每条。
- **结果（F=10%，1,385 审计）**：残余检出 468（combined）/451–471（各规则）vs 随机 117–120；挽回 ¥0.758M（¥0.65–0.77M；combined 比 equal 多 16%，¥652,531）；达脆弱人口 17%（equity 18%）。净收益（¥200/条）：F≤30% 四规则均为正（combined F=10% +¥482,000）；¥500/条：F≥20% 四规则均负，F=10% 仅 equal 为负，其余三正。★ 首次实现把 M×TPR×预算 的 10k 单位乘错 100 倍（recovered 千万级），已改公式重跑。与 EXP-35 联接：`exp30_exp35_link.py` → `results/link_audit_repair.csv`（correct 19.7% 恢复、每城均审计成本 ¥21,277 @¥200 ⇒ 9.27%/¥10k；trimmed 免审计但中位 10% 且不稳）。
## Phase 4 — EXP-34 映射、EXP-35 修复、EXP-36 公平
- **EXP-34**（`fetch_osm_facilities.py` Overpass API 2026-12-25；13 城 196–4,279 个 OSM 工业/设施点；全为真实 OSM 点，无 synthetic）：7 情景（point、1/2/5 km 缓冲、population/built-up 加权扩散 λ=2 km、random_map 零模型）；定向靶向：设施按核在脆弱格上的质量 a_s 加权抽样、每次污染核内 1 格、累计到名义剂量 m 或停滞；OOF rf+ridge 30 draws（`results/mapping_draws.csv` 5,460 行，1,652 s）。**rf 中位**：2 km 主情景 26.2%（ratio 0.65；剂量落脆弱格 48%）；point 33.3%（0.80；仅 3/13 城达名义剂量，中位 63 格=55% m）；1 km 34.8%（0.78；65%）；pop diffusion 26.2%（0.64；50%）；built diffusion 20.2%（0.51；38%）；5 km 17.8%（0.48；37%）；random_map 10.7% vs random arm 11.0%；每情景 11–12/13 城高于随机零模型（Athens 例外）。
- **EXP-35**（`exp35_repair.py`）：direction 10% δ=2，OOF RF 13 城 + gbm/ridge 原 3 城（修正后重跑），30 draws；残余分数审计 top 10%，σ=0.5，τ=1.5；臂 none/drop/correct/downweight/trimmed(+huber for gbm/ridge)。**RF 结果**：检出 recall 均 32%（11–53%）、PPV 中位 99.8%、3.0 audits/caught；恢复：correct 19.7%（中位 20.5%，7.7–32.0）、drop 19.3%、downweight 11.9%、trimmed 均 7.8%/中位 10.0%（8 城正、1 城 0、3 城负；−36.4 至 +29.7；Athens 未定义）；脆弱格偏差 −0.87 → −0.56/−0.58 °C。★ 首跑发现 gbm/ridge 的 trimmed 用了 RF、huber 用了线性 Huber（编码错误）⇒ 修正 `oof()` 后仅重跑 gbm/ridge 并合并（RF 主结果不受影响）。★ 曾写「helping in nine cities」= 错；实为 8 正 1 零 3 负。
- **EXP-36**（`exp36_equity.py`）：以**开尔文**（比值尺度）预测热做人口加权 Gini / Theil（含 between/within 脆弱状态分解）/ Atkinson(0.5,1)；按人口五等分组的平均预测热变化（`equity_k_draws.csv` 4,680 行、`quintile_draws.csv` 23,400 行，814 s）。**结果**：Gini/Theil 在 30/39 配置下降（中位 −1.8×10⁻⁴、−1.1×10⁻⁶），31/39 比随机更降；最密人口五分位降幅最大（−0.68 vs −0.20 °C；39/39 配置最负均为 Q5）。★ 首版以 °C 预测热算 Gini（非比值尺度），改为 K 重算（EXP-29 的 °C 版 `equity_draws.csv` 仅作中间产物，不在稿中引用）。
## Phase 5 — 可选增强
- **EXP-37**（P1，限时）：抓取 2 页公开采购公告（中国政府采购网 2025-11-14 汶川环境执法性监测服务：监测指标 126 元、人员 215 元、车辆 255 元；2025-10-28 鲅鱼圈第三方综合检测：包 1 ¥950,000 + 包 2，单价按辽价函 2014-160 折扣）并逐字核验（页面 sha256 记入 `experiments/EXP-37/EXP37_NOTE.md`）；公告没有「每份报告」合法价格，换算需要假设指标数/人次 ⇒ **停止，不构造合法费用反事实，保留限制**。
- EXP-31/32/33 未做（时间/数据可得性）；红队建议的自适应对手审计规避未建模，写入 Limitations。
## Phase 6 — Nature Cities 主线重构
- 标题（brief 候选）：Data integrity as urban adaptation infrastructure: falsified compliance records and the allocation of cooling investment（120 字符；另备 2 个 79/64 字符选项，见 `manuscript_cities/title_options_cities.md`；索引到的刊规标题上限 90 字符，官方页 503 无法直读，在 options 中提示作者确认）。
- 摘要 150 词；首句落在城市降温投资依赖环境记录；结果顺序：记录市场（价格与供应链压到 ~1 段）→ 城市类型学 → 多目标与尺度 → 记录映射 → 分配后果（含公平）→ 检测—修复 → 跨城审计预算 → 阴性结果一段；Discussion/政策全部城市化（采购风险信号、分区再测、多目标排序、跨城审计预算）；结尾保留并微调一般化收束。main 3,427 词（Intro–Limitations ≤3,500）；Methods 1,626 词（≤3,000）；原详细方法（EXP-1…27 逐项）转为 Supplementary Methods（4,473 词，同序续引 71–72）。References 72 条（guideline ≤50，**未删**，在 summary 中标注偏差）。Display items：5 图 + Table 1 = 6（≤8）。
- Fig. 1 新绘「城市适应数据供应链」概念图（实线=观察到；虚线=情景链接）；Fig. 2 = 旧 Fig1（价格层）+ 旧 Fig2（供应链）合并；Fig. 3 新城类型学（地图散点 + 清洁名单覆盖 + 特征相关）；Fig. 4 规则/映射/尺度；Fig. 5 修复/预算。旧 Fig3/4/5 进 Supplementary（不重复）。ED Tables 28–33 新生成（`pipeline/ncities_extended_data.py`）；ED 1–27 与 ED Figs 1–4 沿用。
- ★ 修正（仅 Nature Cities 分支；冻结 NC 稿不动）：① 摘要/Results 的 OOF 错挂（40.6→OOF 43.0，CI 29.0–57.0）；② Methods EXP-4 旧计数（11 新案/12 条→13 新案/14 条七份文件）；③ Limitations (c) 自相矛盾句；④ 新增清洁名单分母（clean_vuln_in_top）；⑤ 术语 1-km cells；⑥ 场景日期/平台入表与 Limitations。
- `pipeline/manuscript_cities_build.py`（从冻结 build_report 读 V、新 nc_* 由结果文件计算；引用按首现重排 1–72，main 1–70、Methods 71–72）→ `manuscript_cities/manuscript_cities.md`（150 词摘要 / 3,427 主文 / 1,626 方法）。
## Phase 7 — 终检与双轨交付
- `pipeline/ncities_check.py`：**47/47 PASS**（`validation/ncities_check_report.md`、`validation/ncities_claims.csv`）：逐条新数字由结果文件复算并断言字面在稿；引用 1..72 首现递增、main 1–70 Methods 71–72、无越界未引；`[TODO: DOI]` 恰 1 处且在 GitHub URL 之后；无 `{{`、无 `[UNVERIFIED]`；摘要 0 引用。冻结轨复验：`reproduce_check.py` 170/170、`traceability.py` 58/58。
- `run_all.py` 追加 Round 7 段（EXP-28/29/29-500m/30/34/35/36 + 构建/ED/图/检查；heavy 步骤带 reuse）。
- `pipeline/make_ncities_package.py` → `submission_package_cities/` 112 文件：`manuscript_cities.docx/.pdf/.md`（15 页）、`supplementary_methods.docx/.md`、5 主图 + 4 ED 图（png+pdf）、ED 1–33、statements（data_code_availability 改为 13 城版）、cover letter、suggested reviewers（城市科学/热公平/数据治理/空间 ML）、四段预回应、title options、NATURE_CITIES_SUMMARY、redteam；MANIFEST 112/112 校验通过。
- `README.md` 加「Dual track」节：冻结 NC 稿（tag `pre-nature-cities`；`nc-revision` 不动）为备用；Nature Cities 初筛不过 ⇒ 回备用稿小改投 npj Urban Sustainability；**城市重构版不得直接改投 npj US**。
- 未完成/偏差：参考文献 72>50 guideline；标题 120 字符>90 guideline（给短选项）；EXP-31/32/33 未做；无合法费用对照；自适应对手未建模；多场景热定义/外部优先清单基准未做；单景季节不同与 Singapore 400 格 / Athens 空分母已写入 Limitations。

---

# Round 8 — Science Advances 重构（branch `sa-revision`，基线 tag `pre-sa` = `a34fbdb`；`nc-revision` 与 `nature-cities` 两轨未动）

定位：环境数据犯罪如何把合规记录变成可交易商品、沿数据供应链污染公共资源配置；风险导向检测、修复与审计如何治理该供应链；城市适应投资为首个被系统量化的应用场景。

## Phase 0 — 复现、SA 红队
- 开工复核：`reproduce_check.py` 170/170、`traceability.py` 58/58、`citation_audit.py`（72 refs，33/33 reviewed）、`numbering_audit.py` PASS、`ncities_check.py` 47/47。
- 三个独立上下文（SA1 环境犯罪学/公共治理；SA2 空间 ML；SA3 综合刊编辑）→ `redteam/SA1_criminology_governance.md`、`SA2_spatial_ml.md`、`SA3_editor.md`；汇总 `redteam_sa.md`。**三个阻塞点**：① 记录→分配是模拟，标签是 LST 检索而非合规产品；② 市场证据薄且单边（5+5 个单价点，单法域），量级依赖假设；③ 犯罪学「装饰化」且 Fig.1「observed」箭头与 Tier-2 解释字段矛盾。**最需要的补强**：SA1 要 Tier-1 证据审计（重设 EXP-39）；SA2 要 δ 阈值反演；SA3 要跨法域/跨领域编码样本（本轮只做 EXP-40 披露比较）。**自动修复项**（已采纳）：①「13 cities on four continents」实为三大洲（亚洲：中国、印度、新加坡；北美：美国；欧洲：希腊、德国）；②「records」只指 53 条合规记录，1-km 单元称「labels」；③ 摘要不堆 CI 与单项预算数；④ Fig.1 箭头只留 Tier-1；⑤「supplier concentration」改列为未检验假设；⑥ 删内部「companion NC version」字样、状态只说一次。

## Phase 1 — 犯罪学理论内核（`manuscript_sa/THEORY_NOTES.md`）
- 六股文献对话（每篇写「解释了什么/本文新增什么」）：crime scripts（Hutchings & Holt 2015；Holt & Lampke 2010；Huang 2018）；非法市场与供应链组织（Holt & Lampke；Huang；Crain 2018；Lyon 2014；Chen 2025）；环境/绿色犯罪学（South 1998）；第三方监测与委托—代理（Duflo 2013；Greenstone 2022；Niu 2020；Zhao 2021；Wang & Ma 2024；Zhang & Liu 2022；Liu 2016；Yu 2023）；威慑/再犯/制度滞后（Wang 2023；Greenstone 2022；Yu 2023）；credence goods 与第三方认证（**新增 2 篇，Crossref 核验通过**：Dulleck & Kerschbamer 2006, *J. Econ. Lit.* 44, 5–42, doi:10.1257/002205106776162717；Short & Toffel 2010, *Adm. Sci. Q.* 55, 361–396, doi:10.2189/asqu.2010.55.3.361）。参考表 72→**74**（≤80 guideline）。
- 框架统一为 **record fraud as supply-chain crime**（合法需求→第三方供给→技术完整造假→外部检测困难→再犯与制度滞后→公共模型继承污染）；六节点逐条标注 Tier-1 证据状态。命题：可信度型合规记录的检出概率是「与记录正交的数据流的独立性与可及性」的函数，而非单纯检查强度或刑罚严厉度（自指检查可被供应商满足）。
- 治理小节设计：风险导向检查、供应商信号（假设）、外部交叉验证、行刑衔接与从业禁止、披露制度。

## Phase 2 — 有限补强（只用已有数据/公开源）
- **EXP-39（重设：Tier-1 证据审计 + 犯罪脚本）**：18 条合规基础记录，`enforcement_trigger`（逐字串，机械关键词规则编码）：外部数据信号 **7**、检查/专项行动 **8**、案件选编/行政记录 **3**；`repeat_offense`：yes 3 / no 4 / unknown 11（40 条基础记录：3/9/28）；13 条扩展记录无结构化 trigger/repeat 字段。犯罪脚本 20 条逐字引文全部经子串核验（深圳龙岗 RED-REG-004、南京 RED-CRT-007、临汾 RED-CRT-001 对照），见 §EXP-39 结果与 Table S35。★ 首版 Fig.3 文本溢出/CJK 缺字 → 重画为短标签网格（20 引文在 Table S35 逐字给出）。
- **EXP-40（国际披露比较，仅用已存快照）**：VW、Cummins、瑞士 SK.2025.9、保加利亚 EPPO、意大利 Ilva；明示数量 3/5、量化金额 3/5、为伪造记录支付的单价 **0/5**；中国侧 10/31 条合规记录可导出单价（5 价层+5 收益层）。→「价格透明度是披露制度的属性」。Table S36。
- **EXP-38（合法费用对照，限时，部分）**：唯一匹配产品＝机动车排放检验证书。抓到并保存官方收费清单 PDF（连云港物价局/财政局 连价费〔2015〕46 号，2015-05-07，item 24 机动车尾气检测费：稳态工况法 60 元/车·次、双怠速/烟度法 ≤20 元、怠速法 8/12 元）；记录值深圳 ¥170/份 → 2.8×/8.5×/21×（20 元上限、8 元怠速）；保存 sha256 与文本核验。**仅 1/5 价层点有对照；监测报告无合法费用反事实**；不称溢价；局限保留。Table S37。
- **δ* 阈值反演（SA2 要求，`exp28_threshold.py`，只用已有扫参 draws）**：8 城×3 模型=24 配置；对比在最小扫描位移 δ=0.5 °C 即出现于 **19/24**，δ=1.0 再多 1（北京 ridge），从不出现 4（雅典×3 退化；德里 gbm）；均值对比 δ=0.5 的 10.6 pp → δ=3.0 的 31.7 pp；δ≥1 °C 起 20/24 为正。Table S38。

## Phase 3 — SA 正文（`manuscript_sa/`，构建 `pipeline/sa_build.py`）
- 标题：**The illicit market for environmental compliance records and its propagation into public allocation models**（105 字符 ≤135；短标题 Illicit compliance markets and public allocation，48 字符；另备 2 个见 `title_options_sa.md`）。
- 摘要 **147 词**（≤150，无引用）：价格与模块化供应链；13 城定向污染 12/13 城市（18.9–59.6 pp）、映射衰减至 65%；审计检出 32%、修复挽回约五分之一、净收益受成本约束。删 CI 堆叠、比例序列与单项预算数字。
- **正文 4,660 词**（Intro→Limitations）；**Materials and Methods 1,980 词**；References 74（首现重排，新增两篇为第 44、45 号）；图注 6 条；Acknowledgments / Funding / Author contributions / Competing interests / Data and materials availability；Table 1。
- Results 顺序：① 环境合规记录非法市场（价格分层、供应链两案、Tier-1 证据审计、披露差异、合法费用对照、阴性结果）；② 从伪造记录到公共分配模型的传播（设施映射、方向性合规化、δ*、匹配剂量）；③ 跨城市分配后果（13 城、预算错配、公平指标；多目标规则与 500 m 尺度作情境条件/制度缓冲）；④ 检测、修复与跨城审计治理。
- Discussion：数据犯罪＝公共决策的供应链风险；城市适应为首个量化场景并讨论碳市场、补贴、配额、跨境核查的可迁移性；**「Criminal governance and enforcement implications」小节**（五条：风险导向检查；供应商信号（明示为未检验假设）；外部交叉验证；行刑衔接与从业禁止；披露）；Limitations (a)–(d)；收束段。
- AAAS 口径 AI 声明（Methods）：经 Claude Code CLI 的 AI 助手，会话记录模型标识 `deepseek-v4-flash`；用于解释字段编码、文本起草/编辑、分析代码；所有数字由存储结果重算；图为代码生成（Fig.1 为 matplotlib 示意图，非生成式图像）。

## Phase 4 — 图与 Supplementary Materials
- 主图 6 幅（矢量 PDF + 300 dpi PNG）：Fig.1 供应链概念（Tier-1 标签）；Fig.2 价格层+供应链；Fig.3 犯罪脚本（EXP-39）；Fig.4 映射/阈值反演/13 城地图；Fig.5 13 城对比/规则/人口五分位；Fig.6 修复/预算。展示项 6 图+Table 1 = 7（≤10）。
- `pipeline/sa_supplementary.py` → `manuscript_sa/supplementary_materials.pdf`（2.6 MB，72 页）、`.docx`、`.md`：Supplementary Text（详细方法 4,473 词，重渲染同号续引）；Figs. S1–S8；Tables S1–S38（S1–S33＝ED 1–33 重编号；S34–S38 新增）；Data S1–S10 CSV。全文 **0 处「Extended Data」** 字样（脚本统一转换）。

## Phase 5 — 投稿包、学科关联自检
- `pipeline/make_sa_package.py` → `submission_package_sa/` 54 文件：manuscript docx/pdf（18 页）/md、supplementary pdf/docx/md、figures（28 文件）、supplementary（10 CSV）、cover letter（一页）、plain_language_summary、suggested_reviewers（11 位，覆盖环境犯罪学/公共治理/城市与环境 ML/数据科学）、pre_response（六条）、submission_checklist、title_options、SA_SUMMARY、redteam_sa、MANIFEST（54/54 校验通过）。
- **公安学学科关联自检**（四项皆「是」）：研究对象＝环境数据犯罪；执法司法材料仍是核心证据；犯罪供应链、再犯、外部发现与法律演进仍在主文；有实质执法治理小节。
- `HUMAN_TASKS.md` 仍两项（Zenodo DOI 回填；伦理自判确认），并注明 SA 版同一占位符及回填后的重跑命令。
- `README.md` 追加三轨说明：SA 首投；若 SA 初筛不过，按意见选择 Crime Science（犯罪学主导版）或回 `nc-revision`/`pre-sa` 投 npj Urban Sustainability；三版不得混用。

## Phase 6 — 终检
- `pipeline/sa_check.py`：**57/57 PASS**（`validation/sa_check_report.md`、`validation/sa_claims.csv`）：新旧数字均从结果文件复算并断言在稿；引用 1..74 首现递增、74/74 被引、摘要无引用；`[TODO: DOI]` 恰 1 处且在 GitHub URL 之后；无 `{{`、无 `[UNVERIFIED]`、无「Extended Data」。
- 冻结轨复核仍过：reproduce 170/170；traceability 58/58；ncities 47/47。`run_all.py` 追加 Round 8 段（threshold/EXP-38/39/40 + sa build/figures/supplementary/check/package）。
- 偏差/未做：参考文献保留「et al.」作者缩写的已核验字符串（SA 全作者格式留制作阶段）；SM 表未严格按首现顺序（沿用 S1–S33 编号）；无跨法域跨领域编码样本；δ 无实测锚点；对手被动；审计成本为假设；脆弱性与模型特征（人口、NDVI）共线沿用原分析。

---

# Round 9 — Science Advances 定稿小修（branch `sa-revision`，护栏 tag `pre-sa-final-fix` = `73898f9`，冻结 tag `sa-submission-v1`）

科学内容冻结：不新增/删除实验，不改价格、样本量、效应量、CI、p 值、城市数、案例数、图表数据与引文事实。`validation/sa_final_diff.md`：除去授权文字后，数字 token 1,270=1,270、引用上标组 40=40、DOI 19=19、URL 49=49、参考文献顺序不变；唯一新增数字 token 是授权加入的 Supplementary 指针「(Table S37)」的「37」。

## 1. 基金与利益冲突（最优先）
- 检索全部文档：**30 个文件**（`manuscript_ns/statements/funding.md`、`manuscript_ns/methods_template.md`、`manuscript_ns/manuscript_ns.md`、`manuscript_cities/statements/funding.md`、`reporting_summary_draft.md`、两份 supplementary methods、各投稿包）记录 **National Social Science Fund of China, Youth Program (国家社会科学基金青年项目), grant number 25CSH113**；只有 SA Round-8 的 Acknowledgments 误写成「no specific grant」。判定：项目属于本研究；SA §Acknowledgments 恢复 **"**Funding.** This research was supported by the National Social Science Fund of China, Youth Program (25CSH113)."**；删除错误句；cover letter Declarations 同步同一句；`HUMAN_TASKS.md`、`SA_SUMMARY.md`、`submission_checklist_sa.md` 同步。Competing interests 不变（none）。

## 2. AI 使用与伦理声明
- **Ethics**（Methods）：本研究的现有有效表述——机构自判「Institutional review was not required (institutional self-determination)：仅用公开文件与公开环境数据，无人类受试者，不报告个人数据」；补回：未创建账号、未联系卖家、未访问 .onion；仅公开索引/预览；只有监管、检察或法院认定才称 falsified，行政认定与刑事判决区分；**不虚构豁免/批准编号**。
- **AI use**（Methods，AAAS 口径）：经 Claude Code CLI（Anthropic）的 AI 助手用于检索/筛选辅助、解释字段首轮编码（两轮+独立上下文仲裁）、文本起草/编辑、分析脚本、实验执行与结果复算；模型标识按会话记录写 `deepseek-v4-flash`，确切版本无法独立确认 ⇒ **`[TODO: model version]`**（不编造；写入 HUMAN_TASKS 第 3 项）；LLM 不是作者、作者审阅全部输出并负责；语言润色与文献检索不单列；所有图为代码生成（Fig.1 为 matplotlib 示意图，非生成式图像）。
- 版位（SA 指南）：Acknowledgments（致谢 + **Funding** + **Author contributions** + **Competing interests** + **Data and materials availability**）在 References 之后 → Figure captions → Table 1 → Supplementary 列表；Ethics 与 AI use 在 Materials and Methods。

## 3. 价格层主体表述统一
- Introduction：「the illegal gain a beneficiary earns」→「recorded illegal gains attributed in the enforcement documents」。
- Results：「the proceeds layer (illegal gains accruing to the beneficiary)」→「the proceeds layer (recorded illegal gains attributed in the enforcement documents)」；Methods、Fig. 2 caption 同步「recorded illegal gains」；无残留 beneficiary-earn 措辞；两层不合并；Table 1 冻结行标签保留。

## 4. 小幅语言修正（仅两处）
- 摘要末句：「can govern this supply chain only when they draw on independent data streams」→「depend on independent data streams for effective governance」（摘要 142 词 ≤150）。
- 保留「A market unmetered is a market unpoliced」等收束句，无全篇再润色。
- 另按任务 5 加一处 Supplementary 指针「(Table S37)」（EXP-38 合法费用对照表），使新表有正文指针。

## 5. 数据、图表与 Supplementary 终检
- **GitHub 与 Zenodo**：GitHub public `chenyongjingg/illicit-env-data-recon` tag **`v1.0`**（annotated，指向最终 release snapshot；tree 998 blobs = manifest 996 文件 + MANIFEST + `.gitattributes`；manifest 对 git blob 996/996 一致）。**此前 tag v1.0 是 Round-6 快照，不含 13 城表/OSM/EXP-28..40，与 SA Data availability 所述不符** ⇒ 重建 repository 包（含 13 城 1-km 表与 provenance、500 m 格网、OSM 设施、EXP-28..40、两版稿件；继续排除 raw 栅格/01_raw/PII/第三方收费 PDF），同步 tag v1.0 并推送。Zenodo 包 `submission_package_sa/illicit-env-data-recon_v1.0_zenodo.zip` 与 `data_repository.zip` 逐字节相同，文件集合 = GitHub tag tree（仅差 `.gitattributes`）；remote manifest == zip manifest（996 条，0 坏）。**无 Zenodo DOI**（不编造）⇒ `[TODO: DOI]` 保留在 GitHub 地址之后；回填清单 `manuscript_sa/ZENODO_backfill_checklist.md`，元数据 `manuscript_sa/zenodo_metadata_sa.json`；ScienceDB `10.57760/sciencedb.01dcm` 仅作 restricted 补充。
- **PDF/docx 渲染**：`submission_package_sa/manuscript_sa.docx` + `.pdf`(18 页)、`supplementary_materials.pdf`(72 页)/.docx/.md 重建。`sa_final_check.py` 45/45 PASS（`validation/sa_final_check_report.md`）：¥ 66=66、°C 22=22、δ 14=14、I²、10⁻⁴、25CSH113、deepseek-v4-flash、`[TODO: DOI]`、`[TODO: model version]` 均渲染；无 `??`/U+FFFD；docx 嵌 6 图；14 PNG ≥300 dpi + 14 矢量 PDF；主文与 SM 无「Extended Data」；κ 在 SM 出现 7 次（主文无 κ）。
- **Supplementary 编号**：Tables S1–S38 连续、Figs. S1–S8、Data S1–S10；主文/图注中的 Supplementary 指针全部解析（含 Table S37）；SM 列表之外的继承表 S5–S8、S13、S15–S18、S21–S24、S27 仅列于 SM 列表（既有状态，记录在案）。References 1..74 连续；被引 74/74；摘要 0 引用。

## 6. 终检与交付
- `sa_check.py` 57/57；`sa_final_diff.py` PASS；`sa_final_check.py` 45/45；冻结轨 `reproduce_check` 170/170、`traceability` 58/58、`ncities_check` 47/47。
- `SA_FINAL_CHECKLIST.md`（根）逐项 PASS；投稿包 `submission_package_sa/` 重建（62 文件，manifest 自校验 0 坏，含 Zenodo 包、元数据、回填清单、HUMAN_TASKS、最终校验报告）。
- `HUMAN_TASKS.md` 三项：① Zenodo 发布回填 `[TODO: DOI]`；② 确认机构伦理自判；③ 确认 AI 模型名称与确切版本并替换 `[TODO: model version]`。
- 提交并打 tag `sa-submission-v1`；`nc-revision`/`nature-cities` 两轨未动；README 三轨说明保留（分支 `sa-revision`）。

---

# Round 10 — SA 提交就绪轮（branch `sa-revision`；Zenodo DOI 发布回填；声明移至 Acknowledgments；参考文献逐条核验 74/74）

- **声单位置（按 SA 格式）**：将 Methods 的 **Ethics.** 与 **AI use.** 两段移至文末 Acknowledgments 块（致谢→Funding→Author contributions→Competing interests→Data and materials availability→**Ethics**→**AI use**→Figure captions）；Methods 小节改名 "Compliance and reproducibility"，加一句指针 "Statements on ethics and on AI use are given with the Acknowledgments."。AI 声明措辞按要求：AI 经 Claude Code CLI（Anthropic）用于公开资料检索/筛选辅助、解释字段首轮编码（两轮+独立上下文仲裁）、部分文本起草、分析脚本编写与实验执行、结果复算；模型标识 `deepseek-v4-flash`（会话记录），确切版本 `[TODO: model version]`（不编造；HUMAN_TASKS 第 1 项）；LLM 非作者；作者审阅全部输出并对准确性、完整性与合规性负责；图为代码生成。伦理声明：仅公开文件与公开环境数据；无人类受试者；不报告个人数据；未联系卖家、未访问 .onion；仅认定案件称 falsified；机构自判（institutional self-determination），不虚构批号。cover letter 指针改为 "(see Acknowledgments, \"AI use\")" 并同步基金、伦理与 DOI。
- **Zenodo（用作者提供的 token）**：先查已有记录（私有 deposition 5 条，均无关；公共检索 "illicit-env-data-recon" 0 条）⇒ 无既有仓库，新建 draft（id 25627891，预保留 DOI 10.5281/zenodo.25627891）→ 更新元数据（文件数 1000、DOI）→ 上传 `illicit-env-data-recon_v1.0_zenodo.zip`（33,025,900 B，md5 68fa1078…，Zenodo 回显 content-md5 一致）→ **发布**（202 → state done；concept DOI 10.5281/zenodo.25627890）。验证：`https://doi.org/10.5281/zenodo.25627891` 302→ `https://zenodo.org/records/25627891` 200；公开文件 content URL 无登录 200，content-length/md5 与本地 zip 相同；license cc-by-4.0。**DOI 回填**：Data and materials availability 的 `[TODO: DOI]` → "available at https://doi.org/10.5281/zenodo.25627891."（md/docx/pdf 各 1 次、在 GitHub URL 之后；`[TODO: DOI]` 计 0）；cover letter 同步。
- **GitHub 与 Zenodo 一致**：提交快照 `d1ace13`（1000 文件；含 DOI 回填与声明移位的最终稿、校验报告、reference verification）；annotated tag `v1.0` → d1ace13；zip 1001 条目与 git tree 内容 sha 全同（仅差 `.gitattributes`）；manifest 1000/1000。发布后仅在 main 追加文档性 commit（HUMAN_TASKS、SA_SUBMISSION_READY、checklist、verification 记录），**tag v1.0 不再移动**（保持 = Zenodo 归档）。
- **参考文献逐条核验**（`pipeline/reference_check_sa.py` → `validation/reference_verification_sa.md/.csv`）：**74/74 VERIFIED**——Crossref 40（标题词重叠、第一作者、年份含 online-first；卷页注记）、arXiv API 6（szegedy2014/goodfellow2015/shafahi2018/turner2019/koh2017/chichifoi2025）、出版商 PDF 1（zhang2022，《公共行政评论》）、存储快照 26（manifest URL 匹配 + `01_raw` 文件 sha256；法规/司法/新闻/暗网类）、实时 URL 1（xian2017，生态环境部通报页含关键词）。0 FAIL、0 UNVERIFIED。过程小坑：arXiv 需走代理（直连超时）；zhang2022 PDF 31 MB 用缓存+只解析前 12 页；OpenAlex 检索对 goodfellow 误配 → 改 arXiv 标题检索。
- **护栏**：`sa_final_diff.py` 扩白名单（DOI 回填、声明移位/改写授权）后 PASS：数字 token 1,270=1,270、引用上标组 40=40、DOI 19=19、URL 49=49、refs 顺序不变（声明移位只改位置不改计数）。`sa_check.py` GEN-03 接受回填 DOI 模式；`sa_final_check.py` 增 DOI 回填/无 UNVERIFIED 检查 → **47/47 PASS**。
- **终检**：sa_check 57/57；sa_final_diff PASS；sa_final_check 47/47；reproduce 170/170；traceability 58/58；ncities 47/47；摘要 142 词；正文 4,666；Methods 1,868；refs 74。`SA_SUBMISSION_READY.md` 写就（AI/伦理/基金/DOI/公开下载/复现/追溯/渲染逐项 PASS；唯一授权 TODO=`[TODO: model version]`）。`HUMAN_TASKS.md` 两项（模型版本确认；伦理自判确认）。`submission_package_sa/` 重建（含 SA_SUBMISSION_READY、zenodo_deposition.json、reference verification 报告等）。

---

# Round 11 — DOI 公开解析与 AI 模型表述收口（branch `sa-revision`；Zenodo v1.0.2；`[TODO]` 清零）

- **AI 模型表述**：`manuscript_sa/sa_captions_template.md` 的 **AI use** 段把模型句改为「The model used was `deepseek-v4-flash` (DeepSeek), accessed through the Claude Code command-line interface (Anthropic); the model identifier is recorded in the project session transcripts.」，删去 `[TODO: model version]`（不编造版本号）；其余披露内容（检索筛选、编码、脚本、起草、复算；LLM 非作者；作者负责；图由代码生成）不变。`pipeline/sa_check.py` 增 GEN-04b（零 `[TODO]`）→ 58/58；`pipeline/sa_final_diff.py` 的 AI 断言改为「无 `[TODO: model version]` 且含 deepseek-v4-flash/DeepSeek」；`pipeline/sa_final_check.py` 去掉两条 TODO 渲染项、增「md/docx/pdf 零 `[TODO]`」→ 46/46。构建器 `pipeline/sa_supplementary.py` 在生成的 SM 文本里把「reserved ([TODO: DOI])」替换为概念 DOI 措辞（未改 Nature Cities 轨道模板）。
- **Zenodo 公开解析**：同一概念 DOI 10.5281/zenodo.25627890 下新增版本：v1.0.1（记录 25629176，补 AI 表述与概念 DOI 措辞）、**v1.0.2（记录 25629276，版本 DOI 10.5281/zenodo.25629276）**——公开 README/CITATION.cff（新题名、v1.0.2、DOI identifier）/`data/derived_data_README.md` §5 不再写 reserved，HUMAN_TASKS 与 SA_SUBMISSION_READY 等文档零 TODO，Zenodo 工作文件（deposition/digest）移出归档。稿件、cover letter、SM 统一引用概念 DOI `https://doi.org/10.5281/zenodo.25627890`（`/api/records/25627890` 返回最新记录 25629276）。GitHub `v1.0` 标签移动到发布快照（1000 文件 + MANIFEST，zip 1001 条目与 git tree 内容 sha 全同，仅差 `.gitattributes`）。
- **终检**：sa_check 58/58；sa_final_diff PASS；sa_final_check 46/46；reproduce 170/170；traceability 58/58；ncities 47/47；refs 74/74。`HUMAN_TASKS.md` 只剩 1 项（伦理自判确认）。`nc-revision`/`nature-cities` 分支未动；frozen NC 稿未动。
