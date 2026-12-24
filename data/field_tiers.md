# Field tiers — source-verbatim vs interpretive

Date: 2026-12-24 (Round 4). Purpose: state which record fields the main analysis depends on, and how each is anchored to the stored snapshot.

## Tier 1 — Source-verbatim (the only record-level inputs to the main results)

A value is Tier 1 when it can be read directly from a quoted span of a stored snapshot (raw HTML in `01_raw/<source>/<tag>.html`, plain text in `data/corpus/<doc_id>.txt`, provenance in the paired `.meta.json` and `data/corpus_index.json`: URL, fetch time, SHA-256 of the raw snapshot). Each Tier-1 value used in the Abstract or main text is listed in `validation/claim_traceability.csv` with its record ID, doc ID, the quoted span (start and end character offsets in the whitespace-normalised `data/corpus/<doc_id>.txt`), the snapshot SHA-256 and URL; `pipeline/traceability.py` checks value ↔ data file ↔ quote ↔ snapshot and writes `validation/traceability_report.md`.

| Field (records_final.jsonl unless noted) | Tier | Anchor |
|---|---|---|
| `record_id` | metadata | assigned by the pipeline; `data/records_meta.json` |
| `source_type`, `source_url`, `retrieval_date` | metadata | retrieval log; URLs re-checked against `01_raw/*/*.meta.json` |
| `asset_type` (product category: environmental monitoring, GIS layer, location trace, remote sensing, other) | 1 | the document names the product; nearly objective under codebook (κ 0.92); used for Table 1 panel A and record counts |
| `evidence_of_environmental_link` (direct / multi / indirect) | 1 | document states the environmental-monitoring or data object; κ 0.88 |
| `cross_validation_status` (single source / multi-source / unverified) | 1 (derived) | count of independent stored documents/sources per record; κ 0.81 |
| `price_or_quantity`, `price_point` | 1 | verbatim amount/quantity sentences; numbers transcribed into `data/price_layers.csv` (amount_low, amount_high, unit, raw_text) |
| `data_volume` | 1 | verbatim quantity sentences |
| `sentence_outcome` (offence, fine, sentence) | 1 | verbatim judgment/penalty sentences |
| `prosecution_year` | 1 | verbatim date |
| `repeat_offense` | 1 | verbatim prior-sanction sentences (or "unknown") |
| `enforcement_trigger` | 1 | verbatim detection sentence |
| `notes` | mixed | contains the record title (Tier 1) and pipeline bookkeeping |
| expansion_records.csv: `exp_id`, `source_type`, `source_doc`, `title`, `volume`, `amount_rmb`, `amount_layer`, `quote`, `quote_verified` | 1 | every amount/quantity is an exact substring of the stored text (`quote_verified = True`, 14/14); `note` is derived commentary |

Derived Tier-1 quantities (unit prices, medians, ranges, USD conversions) are arithmetic on Tier-1 values and the exchange rate in `news__ce_2025_stat_communique` ("1美元兑7.1429元人民币"); they are traced in `validation/claim_traceability.csv` as derived rows.

## Tier 2 — Interpretive (exploratory only; not used as evidence in the main results)

| Field | Tier | Why interpretive | Where reported |
|---|---|---|---|
| `transaction_role` (supply / demand / brokerage / full_chain) | 2 | analyst classification of the record's position; LLM-coded; disputed record RED-INT-002 excluded from counts | Extended Data Table 21 (exploratory) |
| `chain_tier` (acquisition / processing / monetization) | 2 | analyst classification | Extended Data Table 21 |
| `actors.type` (vendor / insider / broker / unknown), `actors.role` (free text) | 2 | analyst classification | Extended Data Table 21; qualitative narrative in Results |
| `framework_mechanism_evidence.{structural,learning,demand,institutional}` (0–2) | 2 | coded mechanism scores; low cross-codebook agreement | Extended Data Tables 8, 13, 21; Discussion labelled exploratory |
| `supply_chain_position`, `victim_domain` | 2 | analyst summary fields | not used in main text |
| `coding_audit` (coder A/B values, disputed fields) | meta | coding audit trail | Extended Data Table 8 |

## Consequences for the manuscript

- Abstract and Results report: counts of records by `asset_type` and source category; prices and quantities; fines and sentences; and the simulation-derived quantities (EXP-14/15/16/21/22/23 are model outputs, traced by `pipeline/reproduce_check.py`).
- The structural tabulation (role distribution, chain tier, actor type, mechanism scores) is moved to Extended Data Table 21 and labelled exploratory.
- Because Tier-1 values are sentences in stored public documents, any reader can re-check them without a human-coding step; the human double-coding protocol in `human_coding/` concerns only the interpretive fields and is offered for future validation.
