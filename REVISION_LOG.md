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
