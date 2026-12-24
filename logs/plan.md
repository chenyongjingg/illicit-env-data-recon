# Execution plan — Illicit Environmental Data Market Study (automated mode)

Date: 2026-12-24 (Asia/Shanghai). Operator: Claude Code (sole agent, no human in the loop).
Root: `D:\Foresets\illicit_env_data_recon_2026-12-24\`

## What was already executed before this plan (reconnaissance phase, same session)
- [x] Protocol pre-registered (`00_protocol/protocol.md`) before the first search.
- [x] Public-source queries executed via 360 Search, WebSearch, Ahmia (public index), Telegram public previews (`t.me/s/*`), direct regulator/court/procuratorate sites. All queries logged (`03_screening/queries.jsonl`).
- [x] 103 raw snapshots saved with URL, timestamp, bytes, SHA-256 (`01_raw/`); clean text extracted (`data/corpus/`, `data/corpus_index.json`).
- [x] 40 records assembled as verbatim evidence packets (`data/records_src/RED-*.txt`), metadata in `data/records_meta.json`.
- [x] Codebooks written: `coders/codebook_A.md` (full), `coders/codebook_B.md` (paraphrased), `coders/codebook_C.md` (blind arbitration). Note: the user-referenced `coders/codebook_B.md`/`codebook_C.md` did not exist on disk; they were authored here and this is logged in `logs/decisions_log.md`.
- [x] Encoder A pass written (`data/coding/coding_A.json`).

## Pipeline phases and status targets
| Phase | Task | Acceptance gate | Status target today |
|---|---|---|---|
| A | Judicial/regulatory collection | ≥95% of planned query groups executed; screens recorded | DONE (all 12 Chinese keyword groups + legal anchors executed; wenshu.court.gov.cn not machine-readable → substituted per protocol with 12309/SPP, 人民法院案例库 via 陕西生态环境厅, court websites, press reports of judgments) |
| B | Screening + dual coding | screener AUC ≥0.85; dual-coder κ ≥0.75 on ≥80% of fields; ≥5 case files with timeline+role network+price point | B1 screener: DONE (see `data/screening/screener_report.md`); B2 dual coding + κ + arbitration: DONE on 40 records; B3 case files: DONE (6 cases) |
| C | Grey supply-side longitudinal cohort | 8 weekly snapshots; replacement scan; enforcement event alignment | INFRASTRUCTURE + baseline snapshot today (`data/longitudinal/`). 8-week window CANNOT be completed in-session → reported as not yet met (M3 = PENDING), not fabricated |
| D | Demand side + price spread | government procurement price distribution vs grey asking prices | PARTIAL: grey asking prices extracted from records (see `data/analysis/prices.json`); government procurement portal not scraped this session → marked pending |
| E | Mechanism triangulation | each mechanism ≥2 independent source_types, or marked 待补 | DONE on current corpus (`data/analysis/mechanism_matrix.*`) |
| F | Publication outputs | ≥3 publication-grade figures + mechanism matrix table + captions + methods + limitations + final_status | DONE (4 figures, matrix, captions, methods draft, limitations, final_status) |

## Compliance (alternative 4)
- `pipeline/compliance_engine.py` runs as a separate process: URL allowlist check (`config/allowlist.json`), 5 s/host rate limit (state file), PII regex scan (18-digit ID, 11-digit mobile, passport-like), AES-encrypted pseudonym mapping in `data/pii/` (never in analysis outputs), audit log `data/audit/`.
- Because the reconnaissance fetches preceded the engine's creation, the engine was run as a post-hoc audit over the stored corpus and logs this explicitly.

## Deliverables
- `report/report.md` — scoping + empirical report.
- `report/methods_draft.md`, `report/limitations.md`, `report/figure_captions.md`.
- `data/figures/fig1..fig4` (300 dpi PNG + PDF).
- `logs/final_status.txt`, `logs/decisions_log.md`, `state.json`.
