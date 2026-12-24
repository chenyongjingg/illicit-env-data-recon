# ROUND5_SUMMARY — 编辑/审稿人级终检；数据公开去阻塞；EXP-25/26/27

日期：2026-12-24。分支 `round3`，基线 tag `pre-round5` = `43e91a8`。开工复现检查 156/156、可追溯 59/59 全 PASS 后修改。收尾：**reproduce_check 170/170 PASS**、**traceability 58/58（100%）**、citation audit 绿、numbering audit 绿、`run_all.py` 可一键重建。

## 1. 修复清单（Phase 1–2）

| 项 | 内容 |
|---|---|
| **引用编号 bug（实锤）** | `manuscript_ns_build.py::render()` 对主文模板与 Methods 模板各自新建 `order` → Methods 两处引用被编号为 1、2（实指 Hsu 2021 与 Anguelovski 2019），应为 **71**（Gilardi et al. 2023）与 **72**（Ziems et al. 2024）。改为共用同一 `order` 列表；导出 `manuscript_ns/build/reference_keys.json`；`validation/citation_audit.md` 复核 72 条：越界 0、未引用 0、正文首现 1..72、Methods 续号 71–72、重复 DOI 0、摘要引用 0；词汇启发式 33 个事件逐条人工复核 33/33 OK。 |
| 引用语义修正 | Discussion 中 "interpretive fields … exploratory" 句后原挂 `{{xian2017,shaanxi2025,spc2026interp,statecouncil820}}` → 改为 "…institutional lag were extended in 2017, 2021, 2023 and 2026 {{xian2017,spc2026interp,statecouncil820}}"。 |
| **记录口径统一** | 53 = 40 base records（27 Chinese enforcement or judicial cases + 2 Chinese press investigations + 11 market-index/Telegram/academic/non-China）+ 13 new expansion cases（14 de-duplicated entries 含 1 duplicate refinement）；Chinese cases total 40。同步摘要、Intro P3、Table 1 脚注、Methods 语料句/EXP-17 句/Data availability、cover letter、presubmission、reporting summary draft；`traceability.py` 改按 27+2+11+13=53、Chinese 40 校验。 |
| 编号连续性 | ED Tables 1–27 全部有文件且全部被引（补 ED 6/8/10/11/12 的 Methods 引用）；ED Figs 按正文首现重编为 **1 network / 2 targeting / 3 allocation / 4 PRISMA**（生成脚本、图件、图注、清单同步；补 ED Fig 1、4 图注；PRISMA 图内 CODING 框改口径）；主图 1–5 + Table 1；`validation/numbering_audit.md` PASS。 |
| 摘要重写（142 词） | 意义优先：适应资金依赖环境记录 → 记录可造假、两层价格区间可量化（53 records）→ out-of-fold 方向性污染 9/9 配置比随机更多地移除脆弱网格（合并 40.6 pp，95% CI 30.6–50.5；magnitudes vary by setting）→ 同预算风险审计约为随机四倍（32.9% vs 8.0%）→ 有界阴性一句。删 I²、PI、三档金额、same-day 细节、Shenzhen 细节、单点 55.5%。 |
| **数据公开去阻塞** | Zenodo 为主渠道：`data_repository.zip` 已含三城 1-km 表（`experiments/_archive_sciencedb/nanjing/results/cities/{nanjing,beijing,shanghai}/cells.csv` + `city.json` + `grid_metadata.json` + `build_grid.py`）、`data/derived_data_README.md`、归档 `DERIVED_DATA_README.md`；Methods Data / Data Availability / derived README §5 / `statements/data_code_availability.md` 改写；ScienceDB `10.57760/sciencedb.01dcm` 作为补充如实注明 restricted，删除 "public download depends on the depositor opening access" 类表述；`pipeline/zenodo_upload.py` 元数据更新（round 5）；`HUMAN_TASKS.md` 只剩两项（Zenodo 发布回填 DOI；伦理编号）。 |

## 2. 三个小实验（Phase 3）

| 实验 | 设计 | 关键结果 |
|---|---|---|
| **EXP-25** 大空间块 + buffer（必做） | 6 变体：5 km；5 km+2.5 km buffer；10 km；10 km+5 km；20 km；20 km+5 km；3 城 × 3 模型 × 30 draws，10%、δ=2 °C、300 树、同 EXP-6 协议与种子；buffer = 测试折任一点 buffer 距离内的训练格排除 | 3,240 行（b5 540 + part2 2,700，用时 740 s + 1,240 s）。**b5 与 EXP-6 spatialcv 逐位一致（540 行最大绝对差 0.0）**。方向−随机对比在**每个变体均为 9/9 配置为正**；对比 **23.0–39.7 pp**；最低为 20 km+5 km buffer（方向 38.8% vs 随机 15.9%，差 23.0 pp，95% CI 14.4–31.2）vs 5 km 无 buffer（45.4% vs 11.3%，34.1 pp）；加 buffer 后对比缩小（10 km: 31.8→25.8 pp；20 km: 39.7→23.0 pp）、随机 dropout 在大块下升高。符号稳健、幅度随外推设置衰减 → Limitations (e)、ED Table 26 |
| **EXP-26** out-of-fold 剂量匹配对照（必做） | EXP-22 两对照臂在 EXP-21 协议下（5 折随机 CV、KFold shuffle random_state=draw、200 树、仅训练折污染、同折同种子，污染索引与 EXP-22 相同） | 540 行（472 s）。OOF：方向 **55.5%**、nonvuln **3.9%**、randsign **20.0%**（随机 12.4%）；方向−randsign **35.5 pp**（95% CI 23.9–46.9；9/9）；方向−nonvuln 51.7 pp（34.5–68.2；9/9）；预算差 方向−randsign +¥2,082/万（891–3,402；9/9）。主文 P10 与 Discussion P2 改用 OOF 值，in-sample EXP-22（47.6/20.4/1.3；27.2 pp）在同一句括注为次级 → ED Table 25 / ED Table 18 |
| **EXP-27** 验证折污染（可选，限时 45 分钟，实际 449 s） | 5 折 OOF；污染作用在**验证折**标签而非训练折（direction：m 个脆弱单元 −δ；random：m 个随机单元 −δ）；看表观 RMSE、模型选择（rf/gbm/ridge）与优先清单（把被污染标签用于最终拟合） | 180 selection 行 / 540 RMSE 行。方向臂：表观验证 RMSE 升 **+0.150 °C**（各模型均值，最小 +0.12）；验证集 RMSE 选中的模型变化率 **6%**（随机 4%），regret≈0.000；若用被污染标签重拟合：方向 **65.1%**（CI 60.3–69.7）vs 随机 **13.5%**（11.8–15.4）脆弱单元被挤出 top decile；预算位移 ¥2,886 vs ¥109/万 → Limitations (d)、ED Table 27 |

## 3. 主文压缩与 Limitations（Phase 4）

- 敏感性长段 195 → ~125 词（EXP-6/7/16/22/23/24 的细节数字移 ED 9/11/16/22/23/26，各留一句结论 + 指针）；审计段删去重复的配对检验细节（90/90、q<0.001 留 ED Table 19），保留 32.9% vs 8.0%、簇状 23.6%（AUC 0.71 vs 0.81）与成本边界；Policy (2) 去掉重复的三档金额。
- Limitations 八条并为六条：(a) 检索/阴性结果+快照覆盖；(b) 编码与可核验性；(c) 样本与价格口径；(d) 模拟假设（含 EXP-27、150 vs 200/300 树不可严格比较）；(e) 空间依赖（含 EXP-25 结果与衰减）；(f) 数据模型与成本假设（GHS-POP 模型估计等）。
- 词数：摘要 142、正文 **3,495**、Methods 4,403；主图 5；ED Figs 1–4；ED Tables 1–27。

## 4. 投稿包与终检（Phase 5）

- 新增 `manuscript_NC.pdf`（pandoc → xelatex，Cambria + Microsoft YaHei，20 页，9 图）；`make_submission_package_nc.py` 含 PDF 构建、ROUND5_SUMMARY、manifest 自指修复。
- cover letter 重写（~640 词，三贡献各对一个文献空位 + 为何适合 NC 跨学科读者 + 数据公开）；`suggested_reviewers_nc.md`（8 + alternates + 回避名单；第 5 位换为 Yu Runxin（Tsinghua，RCR 2023 机器学习核验）；alternates 加入 F. Gilardi）；`pre_response_to_reviewers.md` 追加两条（EXP-25 大块/buffer；EXP-26 OOF 剂量匹配）；`submission_checklist_nc.md`、`FINAL_CHECKLIST.md`、`HUMAN_TASKS.md`、`README.md`、`NOT_REDISTRIBUTED.md` 同步。
- 终检：reproduce_check **170/170**；traceability **58/58**；citation audit 绿；numbering audit 绿；`run_all.py` 全通过（含 EXP-25/26/27）；`submission_package_nc/` 与 `data_repository.zip` 重建；GitHub `chenyongjingg/illicit-env-data-recon` 更新推送。

## 5. 剩余人工事项（仅两项，`HUMAN_TASKS.md`）

1. 用 `ZENODO_TOKEN` 运行 `pipeline/zenodo_upload.py --publish`（或先建草稿再网页 Publish）→ 回填 `[TODO: DOI]`（Methods Data/Code availability、derived_data_README §5、statements/data_code_availability.md）→ 重跑 build/check/package。
2. 机构伦理确认 → 回填 `[TODO: IRB exemption number / institutional approval]` → 重跑 build/check/package。

## 6. 未执行/保留

- ECOSTRESS 未用（需 Earthdata 认证）；Landsat 9 交叉验证已在 Round 4 完成（ED Table 23）。EXP-19、EXP-20、EXP-24 在 Round 4 已处理（EXP-20 由归档四日期敏感性部分覆盖，ED Table 22）。
- 人类双编码仅针对 interpretive 字段（可选，不阻塞主结果）；跨模型家族 LLM 复现无外部 API。

## 7. 占位符清零（投前决定）

- **DOI → GitHub 仓库**：`chenyongjingg/illicit-env-data-recon` 转为 **public** 并打 tag **`v1.0`**（Round 5 快照，含记录/代码/三城 1 km 表/派生说明/审计与复现报告）；Methods Data & Code availability、derived_data_README §5、statements、cover letter 改引 `https://github.com/chenyongjingg/illicit-env-data-recon`（tag v1.0）；Science Data Bank `10.57760/sciencedb.01dcm` 保留为补充（restricted）。
- **IRB 占位符 → 如实声明**：Methods Ethics 改为 "Institutional review was not required: the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data."（不编造任何批号）。
- 全文 `[TODO …]` 0 处（reproduce_check 新增检查：0 TODO、GitHub URL + tag v1.0 在正文、Ethics 声明在正文）；`HUMAN_TASKS.md` 改为"无阻塞人工事项 + 可选后续"；FINAL_CHECKLIST、submission_checklist、reporting summary draft、README、NOT_REDISTRIBUTED 同步。
