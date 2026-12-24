# ROUND3_SUMMARY — NC 投稿前第三轮（闭环 + 红队）

日期：2026-12-24。分支 `round3`（基线 tag `pre-round3` = `a7117e9`，NC 轮）。目标：把「市场证据 → 分配后果 → 检测挽回」做成闭环，扩展市场与阴性结果证据，并用三方红队审稿消除残余风险。

## 0. 一句话结论

- 市场证据：53 条编码记录（40 中国案例 + 2 媒体调查 + 11 其他；编码年份 2011–2026）；本轮新增 13 个案例（7 份官方文档 → 14 条扩展条目，含 1 条重复；引文 verbatim 校验 14/14）。单价分层：price ¥170–¥18,576/份，proceeds ¥30–¥6,430/份或辆。
- 分配后果：以 **EXP-21 五折 out-of-fold** 为主分析，10% 方向性污染移除 **55.5%** 脆弱单元（随机 12.4%；阈值 59.5%；差 43.1 pp，95% CI 29.6–56.2；9/9 配置为正）；in-sample 敏感性 47.6% vs 8.9%，人口加权预算位移 ¥1,575/万。
- 稳健性：剂量匹配对照（非脆弱 1.3%、随机符号 20.4% vs 方向性 47.6%；差 27.2 pp；9/9）、供应商簇状污染（51.8% vs 12.4%；¥1,834/万；9/9）、空间块 RF 52.4% vs 15.8%、去坐标 67.4% vs 19.2%、空间误差 47.1% vs 13.8%；方差分解 R²=0.82（污染率 46%、模型 14%、δ 13%、城市 10%、残差 18%；组内 draw 方差 3%）；随机效应合并 40.6 pp（95% CI 30.6–50.5；τ²=230；I²=99.9%；95% PI 3.7–77.4）。
- 检测与挽回：10% 覆盖率下残差评分审计检出 **32.9%**（随机 8.0%；PPV 99.8%；配对差 23.9 pp，95% CI 22.8–24.7；90/90 单元为正；BH q<0.001）；簇状污染下残差仍最优但降至 23.6%（随机 8.0%；AUC 0.71 vs 0.81）。假设成本 ¥200/条时残差审计回收 ¥508、净 +¥308/万，约 ¥25,400/万审计预算（随机 ¥132、净 −¥68）；成本为显式假设，非真实审计费数据。
- 阴性结果：第二次同日 Ahmia 快照 15/15 命中数完全一致、top-10 平均重叠 7.8/10；8 个新增中英拼音查询变体 0–100 条、top-10 无环境用途数据集条目；2 个 Telegram 频道活跃、2 个候选无消息。只写「两个快照」，不写趋势。
- 复现：`pipeline/reproduce_check.py` **135 PASS / 0 FAIL**；`run_all.py` 一键重建已纳入 Round-3 全部实验；摘要 144 词、正文 3,484 词（修正了此前把 `q < 0.05 ... >` 区间吞掉的词数统计 bug）。

## 1. 阶段与产物

| 阶段 | 内容 | 产物 |
|---|---|---|
| Phase 0 | 复现审计（基线 54/54 PASS 后才开始改动）；EXP-1 种子 crc32 确定性重跑 | `reproduce_report.md`（Round-2 版本），随后重写为 Round-3 135 项 |
| Phase 1 | 三个独立审稿语境 R1（环境 ML/空间统计）、R2（环境犯罪学/治理）、R3（统计/可复现） | `redteam/R1_ml_spatial.md`, `redteam/R2_criminology_governance.md`, `redteam/R3_statistics_reproducibility.md`, `redteam_review.md` |
| Phase 2 | EXP-14 簇状污染 + 簇状检测；EXP-15 成本–挽回；EXP-16 方差分解 + 随机效应；另加 EXP-22（剂量匹配）、EXP-23（口径对账 + 配对审计检验） | `experiments/EXP-14/`, `EXP-15/`, `EXP-16/`, `EXP-22/`, `EXP-23/`；`pipeline/stats_utils.py` |
| Phase 3 | EXP-17 第二次案例库扩充（MEE 批次 4/12/13/20、河北 2025、Fangchuang 报道）；EXP-18 第二快照 + 查询变体 + Telegram 检查 | `data/expansion_records.csv`（14 条）、`experiments/EXP-18/`、`pipeline/fig_prisma.py` |
| Phase 4 | 供应链共现网络图（仅用编码字段） | `pipeline/fig_supply_network.py` → `ED_Fig2_supply_network.pdf/.png` |
| Phase 5 | 正文/Methods/Limitations 同步、图 1–7、ED 表 1–20、复现脚本、投稿包、文档 | `manuscript_ns/*`, `submission_package_nc/*`, `ROUND3_SUMMARY.md` |

## 2. 每个实验的假设、设计与关键数字

| ID | 假设 | 设计（确定性种子） | 关键数字 | 判定 |
|---|---|---|---|---|
| EXP-14a | 污染在空间上成簇（同一供应商覆盖多单元）时，方向性–随机不对称仍成立 | 4 km 簇半径、随机供应商中心；3 城 × 3 模型 × δ=2 × 10%（及扫描）× 30 draws；150 树；12,960 行 | 簇状：方向 51.8% vs 随机 12.4%；独立（EXP-7 同设置）：49.8% vs 9.0%；9/9 配置两种模式下均为正；簇状预算位移 ¥1,834/万；平均簇大小 15.1 单元、8.7 簇/draw | 支持 |
| EXP-14b | 检测策略在簇状污染下的排序是否改变 | 5 种审计策略（random/residual/combined/local Moran/uncertainty），10% 覆盖率；三城 30 draws；残差 ROC AUC | 独立：残差 32.9%、随机 8.0%、AUC 0.81；簇状：残差 23.6%、随机 8.0%、combined 21.5%、local Moran 11.5%、AUC 0.71 | 残差仍最优；簇状下收益下降、local Moran 略升 |
| EXP-15 | 把检测产出换算成净挽回，需显式假设成本 | 成本 ∈ {¥50, 200, 500}/条；覆盖率 1–30%；独立/簇状；预算位移与污染率线性拟合 R²=0.997 | ¥200、10% 覆盖、独立：残差回收 ¥508、净 +¥308、¥25,400/万审计预算；随机 ¥132、净 −¥68；combined ¥312、净 +¥112；簇状残差 ¥424、净 +¥224；¥50 时 30% 覆盖最优（净 ¥830）；¥500 时接近 0（约 ¥8） | 支持（假设性） |
| EXP-16 | 结果由什么驱动？跨配置可合并为单一效应吗？ | 216 个配置均值（3 城 × 3 模型 × 6 δ × 4 率）的 Type-II 方差分解；DerSimonian–Laird 随机效应合并 9 个城–模型配对差；预测区间；并列配置单列 | dropout R²=0.822：率 46%、模型 14%、δ 13%、城市 10%、残差 18%；组内 draw 方差 3%；合并 40.6 pp（SE 5.1；95% CI 30.6–50.5；τ²=230；I²=99.9%；95% PI 3.7–77.4）；15 个并列全为 ridge（北京 13、南京 2） | 符号稳定、幅度依设置 |
| EXP-17 | 第二次案例扩充能否达到 ≥70 条以重估价格中位？ | MEE 全部可得批次 + 河北 2025 + 省级发布 + 法院案例库；不绕过访问墙 | 7 份文档 → 14 条扩展（13 新案 + 1 重复）；总数 53 < 70 ⇒ 只做描述性更新，不回归、不报趋势；烟台 2026 批次 3 PDF 损坏、微信镜像需验证码 ⇒ 排除并记录 | 未达重估阈值；描述性 |
| EXP-18 | 阴性结果是否只是单次快照的偶然？ | 同日第二次抓取 Ahmia 公网索引（同一 15 查询）；8 个新增英/中/拼音变体；2 个已知 + 2 个候选 Telegram 频道 | 15/15 命中数一致；top-10 平均重叠 7.8/10（7 个查询完全重叠）；新增查询 0–100 条、top-10 仅 1 条相关（"China satellite data" 的无来源广告）；Telegram 2 活跃 2 空 | 两次快照一致；仍只能写「在可达渠道未发现」 |
| EXP-21 | 主分析改为 out-of-fold 后，方向性–随机不对称是否保持？ | 与 EXP-1 完全相同的污染索引（同 det_seed）；5 折随机 CV；污染只进训练折标签；200 树；3 城 × 3 模型 × 4 率 × 3 臂 × 30 draws；3,240 行（16,200 次拟合；1,980 s） | 10%：方向 55.5%（95% CI 37.4–72.4，按城–模型配置 cluster bootstrap）、随机 12.4%、阈值 59.5%；差 43.1 pp（29.6–56.2）；9/9 配置为正；各城–模型均 > 0 | 支持；替代 in-sample 成为主分析 |
| EXP-22 | 方向性与随机的差异是否只是「剂量」差（方向性毒害 45–53% 脆弱单元 vs 随机约 10%）？ | in-sample（300 树）；两条对照臂：nonvuln（同数非脆弱单元下调）/ randsign（同数脆弱单元随机符号）；2,160 行 | 10%：方向 47.6%、randsign 20.4%、nonvuln 1.3%；方向−randsign 27.2 pp（9/9 正）；预算位移：方向 +¥1,575、randsign −¥314、nonvuln −¥336 | 方向与定位两者都起作用；剂量混淆被拆开 |
| EXP-23 | ¥1,575（EXP-1/2）与 ¥1,283（EXP-10「uniform」）为何冲突？审计策略差异是否稳健？ | 用 EXP-1 同污染 draws 在 EXP-10 的三种分配规则下重算；EXP-14 检测 draws 上做 90 个城–draw 单元的配对检验 + bootstrap CI + BH | 同 draws：人口加权 ¥1,575、均匀 ¥1,277、脆弱加权 ¥1,408；top-5/20% 均匀 ¥1,424/¥1,143；根因＝EXP-1 的 budget_shift 是人口加权份额而 EXP-10 的 uniform 是逐单元计数份额。独立：残差−随机 +23.9 pp（22.8–24.7；90/90；q<0.001）；combined +11.4；uncertainty +2.8；local Moran +1.9；簇状：残差 +15.0、combined +13.4 | 口径已对账；审计策略差异稳健 |

## 3. 红队审稿（Phase 1）与处置

- 三方独立语境共提出 20+ 条，合并去重为 11 个问题并排序（`redteam_review.md`）；逐条处置见 `pre_response_to_reviewers.md`。
- 严重项（已修）：M1 in-sample 被写成随机 CV → EXP-21 主分析 + 改写；M2 剂量混淆 → EXP-22；Fig 1b 跨层混合中位 → 分层重画；「market/trade」过度表述 → 口径改写为 recorded fees / recorded market；¥1,575 vs ¥1,283 → EXP-23 对账；失败门控字段与争议角色 → 计数更正、exploratory 标注；CI 非 bootstrap、KW/Wilcoxon 伪重复、EXP-8 缺配对 CI/BH、并列 → cluster bootstrap + 配对检验 + BH + 并列解释；事实性错误 7 处 → 逐条更正并有 stale-string 回归检查；簇状检测与证书→单元映射 → EXP-14b + 假设披露；国际比较措辞 → 软化。
- 无法自动化（列入 `HUMAN_TASKS.md`）：人类双编码、伦理批号、Zenodo 人工发布、Reporting Summary；跨模型家族复现（无外部 API，仅披露）。

## 4. 稿件改动（相对 `pre-round3`）

- 标题不变；摘要重写（53 条记录、OOF 主结果 55.5% vs 12.4%、簇状稳健性、检测 32.9% vs 8.0%、阴性结果限定「channels accessible to our protocol」），144 词。
- 正文（3,484 词）新增/改写：主结果段（OOF 主 + EXP-22 剂量对照）、稳健性段（EXP-14 簇状、EXP-16 分解与合并、EXP-6/7/9）、分配段（EXP-23 三规则并列）、审计段（EXP-15 成本–挽回闭环 + 图 7）、阴性段（第二快照 + 8 变体）、讨论（记录市场口径、模拟链接、国际比较、政策四条）、Limitations (a)–(h)。
- Methods 新增 EXP-14、15、16、17、18、21、22、23 及扩展检索段；EXP-1 标为 in-sample；EXP-12 报 Fleiss κ；数据可用性 53 条。
- 图：Fig 1b 分层；Fig 3/4 改读 EXP-21；Fig 5 改为 EXP-14 独立 vs 簇状检测；新增 Fig 6（targeting/geometry）与 Fig 7（cost–recovery）；Fig 2 不变。主显示项 7 图 + Table 1 = 8；ED Fig 1（PRISMA 更新）与 ED Fig 2（供应链共现网络）；ED Tables 1–20。
- Table 1 与 ED Table 1/4/7 同步更新（13 新案、西安 3,432、Hebei 新条目、Cummins）。

## 5. 未完成事项与原因

| 事项 | 状态 | 原因 |
|---|---|---|
| EXP-19 集成/多数票 clean ranking 敏感性 | **未执行** | 计划为可选（Phase 4）；本轮时间用于必做项（EXP-14/15/16/17/18/21/22/23）、主文本压缩（4,201→3,484 词）、复现与投稿包；LEAVE-AS-IS（已在 Limitation 说明排名是模型优先级规则） |
| EXP-20 多时相 LST | **未执行** | 可选项，要求公开数据可直接下载且限时 30 分钟；本轮未开始下载尝试，因此如实记为「未执行」，不写成「数据不可得」 |
| 第二次案例扩充达到 ≥70 条 | 未达 | 可得官方文档只新增 13 案（53 条）；按协议只做描述性，不回归、不趋势 |
| 人类双编码 / 伦理批号 / Zenodo 发布 / Reporting Summary | 待人类 | 自动化不可及，已列入 `HUMAN_TASKS.md` |
| 跨模型家族 LLM 编码复现 | 未执行 | 无外部 API；已在 Limitations 披露 |
| 文化/语言：烟台 2026 批次 3 PDF 损坏、微信镜像验证码、cenews 403 | 排除 | 按「不绕过访问墙」规则记录并排除 |

## 6. 复现与验证入口

- `python pipeline/reproduce_check.py` → `PASS 135 FAIL 0 of 135`；`reproduce_report.md`。
- `python run_all.py --jobs 8`（重用已有重实验输出；`--force-heavy` 全量重跑）。
- `experiments/EXP-*/results/run_metadata.json`（EXP-21 含 `trees=200, folds=5, elapsed_s=1979.9`）。
- `submission_package_nc/` 与 `submission_package/data_repository.zip`（含 README、LICENSE、CITATION.cff、MANIFEST_SHA256.json）。
