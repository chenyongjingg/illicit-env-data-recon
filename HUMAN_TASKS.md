# HUMAN_TASKS — 需人类完成的事项（NC 投稿包，Round 3）

日期：2026-12-24（Round 3 更新）。以下事项均不阻塞流程；材料已就绪，仅需人类确认或提交。红队审稿逐条处置见 `pre_response_to_reviewers.md`；本轮总览见 `ROUND3_SUMMARY.md`。

## 1. Zenodo 人工确认发布（DOI）

- 归档包：`submission_package_nc/data_repository.zip`（由 `pipeline/make_repository_package.py` 生成，含 SHA-256 清单 `MANIFEST_SHA256.json`、`LICENSE_DATA.txt`）。
- 自动上传脚本：`pipeline/zenodo_upload.py`（读取环境变量 `ZENODO_TOKEN`，创建 deposition、上传 zip、设置元数据、**不自动 publish**，输出 deposition id 与草稿 DOI）。
- 人类步骤：检查元数据与作者顺序 → 在 Zenodo 网页点击 Publish → 将正式 DOI 替换正文 `[TODO: DOI]` 与 `manuscript_ns/statements/data_code_availability.md`。
- 预印本/预注册时间戳（可选）：将 `00_protocol/protocol.md` 与 `logs/decisions_log.md` 上传 OSF Registries 或 Zenodo 获取公开时间戳，回填 `[TODO: OSF/Zenodo timestamp]`。

## 2. 机构伦理确认

- 正文 Methods 中 `[TODO: IRB exemption number / institutional approval]`。
- 材料：`manuscript_ns/statements/ethics_statement.md`（公开文件分析；暗网仅公共索引；无 .onion 访问；无交易参与；PII 扫描 0 身份证/0 护照/1 手机号形态命中）。
- 人类步骤：向所在机构伦理委员会提交豁免/审批申请，回填批号。

## 3. 人类双编码（投稿后或返修时执行）

- 材料：`human_coding/coding_manual_final.md`（冻结手册）、`coding_sheet_template.csv`、`adjudication_form.csv`、`kappa_human_llm.py`、`recruitment_training_protocol.md`。扩展后的 53 条中 13 条新案亦应纳入人类双编（40 条基础 + 13 条新案）。
- 人类步骤：招募 2 名中文编码员 + 1 名仲裁专家 → 培训 → 独立双编码 40 条 → `python human_coding/kappa_human_llm.py coder1.csv coder2.csv` → 将 human–human 与 human–LLM κ 写入正文 Methods 与 ED Table 13。
- 当前状态：LLM-only 四提示变体（A/B/B2/D）的 Fleiss κ 为 0.31–0.93（asset 0.93、env link 0.79、cross-val 0.88；其余 0.31–0.62）；机制分与角色/层级字段在正文中维持 **exploratory**。

## 4. 投稿前人工操作（非 TODO 占位符）

- 填写 Nature Communications 的 Reporting Summary 与 Author Checklist（投稿系统在线表单）。
- 确认作者顺序、单位、通讯作者、CRediT、基金号（25CSH113）、利益冲突声明。
- 确认建议审稿人（8 人）当前单位与回避关系（`suggested_reviewers_nc.md`）。
- 因外部 API 访问不可用，**跨模型家族 LLM 编码复现**未执行（已在 Limitations 披露）；如作者有 API 额度，可按 `coders/codebook_D.md` 对另一模型家族重跑并运行 `experiments/EXP-12/exp12_robustness.py`（需将该模型输出保存为 `data/coding/coding_<family>.json`）。

## 5. 访问受限渠道（不绕过，已如实披露）

- 中国裁判文书网（JS 门控）、12309 起诉书全文、信用中国系统检索、淘宝/闲鱼实时挂牌：均未突破；已在 Methods/Limitations 与 `analysis/retrieval_expansion.md` 记录。

## 6. Science Data Bank 记录 `10.57760/sciencedb.01dcm` 的开放化（Round 4 核查）

- 现状（DataCite API，2026-12-24 核查）：DOI 状态 `findable`，2026-12-09 注册，publisher = Science Data Bank，creators = Yongjin Chen / Ziying Xue / Songze Zhu，V1，1 file，1.8 MB；**rights = restricted access**，落盘页面 payload 无 licence 字段 ⇒ 目前**不是**公开下载。正文 Methods/Data Availability 已如实写「registered … currently marked restricted access」，未写成已公开。
- 人类步骤：登录 Science Data Bank → 进入该数据集（`https://www.scidb.cn/detail?dataSetId=95533a51e8224d368a5f44e3d953e9c7`）→ 将访问权限改为公开（开放获取）并选择许可（建议 CC BY 4.0）→ 确认公开下载链接可用 → 回填 `data/derived_data_README.md` 第 5 节与正文 Data Availability 一句（把 "currently marked restricted access…" 改为 open access + licence）。
- 派生数据文档已补齐：`data/derived_data_README.md`（场景 ID、获取日期、GHSL R2023A 版本与 epoch、1 km 聚合与脆弱性定义链），并复制到归档根目录 `experiments/_archive_sciencedb/DERIVED_DATA_README.md`。

## 7. 编码与可核验性（Round 4 更新）

- 主文与摘要的案例数字已全部挂原文 span（`validation/claim_traceability.csv` 59/59，`validation/traceability_report.md`）；`pipeline/traceability.py` 可重跑。
- 解释性字段（transaction role / chain tier / actor type / mechanism scores）只在 Extended Data Table 21 与 ED Table 13 呈现（exploratory）；人类双编码协议仅用于这些解释性字段的未来验证，不再阻塞任何主结果。
- 新增参考文献核验记录见 `validation/reference_verification_round4.md`（含一条 `[UNVERIFIED]` 归属：Chichifoi et al. 实为 arXiv:2512.13207 预印本，非 Scientific Reports）。

## 8. Round-4 遗留项执行状态（2026-12-24 续）

| 遗留项 | 状态 | 说明 |
|---|---|---|
| EXP-19 多数票集成排名敏感性 | **已执行** | `experiments/EXP-19/`；方向 62.4% vs 随机 12.1%（差 50.3 pp，95% CI 46.0–54.3；90/90）；ED Table 24；正文一句 + Methods EXP-19 |
| EXP-24 Landsat 9 同路径同时相 LST 交叉验证（南京） | **已执行** | `experiments/EXP-24/`；两景 LC09（2022-07-11 / 2022-08-12，WRS 120/038）：LST r = 0.88–0.89、Spearman 0.87–0.90、NDVI r = 0.92、对齐误差 0 m、日期特异水平差 +3.7/+9.2 °C；ED Table 23；Methods EXP-24。ECOSTRESS 未用（需 Earthdata 认证） |
| Zenodo 存缴 / DOI | **仍待人类** | 本环境无 `ZENODO_TOKEN`（已查环境变量与凭据管理器）；`pipeline/zenodo_upload.py` 元数据已更新到 Round 4；有 token 后执行 `ZENODO_TOKEN=... python pipeline/zenodo_upload.py --publish`，回填 `[TODO: DOI]` |
| ScienceDB 记录开放化 | **仍待人类** | 需 depositor 登录改为公开并加许可 |
| IRB 批号 | **仍待人类** | 机构伦理确认 |
| Reporting Summary | **草稿已就绪** | `manuscript_ns/statements/reporting_summary_draft.md`（按 NC 在线表单字段映射）；人在线粘贴提交 |
| 人类双编码（interpretive 层） | 可选 | 不阻塞主结果 |
| 跨模型家族 LLM 复现 | 未执行 | 无外部 API |
| Ahmia 基线快照 15 个原始字节 | 不可恢复 | 已记录（`data/raw_snapshot_manifest.json` 标 raw_ok=false） |
