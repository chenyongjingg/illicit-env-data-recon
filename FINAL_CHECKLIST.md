# FINAL CHECKLIST — NC submission package (Round 4, branch `round3`)

Date: 2026-12-24. Manuscript: `submission_package_nc/manuscript_NC.docx` (+ `.md`). Baseline: Round-3 commit `2a701df` (tag `pre-round3` = `a7117e9` is the pre-Round-3 baseline).

## 1. Pipeline

| Check | Result |
|---|---|
| `python pipeline/reproduce_check.py` | **156 PASS / 0 FAIL of 156** |
| `python pipeline/traceability.py` | **59 / 59 PASS (100%)** — 51 verbatim-anchored, 4 derived, 4 count rows; report `validation/traceability_report.md` |
| `python run_all.py --jobs 8` | one-command rebuild; includes `traceability.py`; heavy experiments reused when outputs exist (`--force-heavy` reruns) |
| Word-count audit | abstract 149 (≤150), main text 3,498 (≤3,500), Methods 4,289; whitespace count after removing `<sup>` tags |
| Snapshot hashes | 135 raw snapshots: 120 match their `.meta.json` SHA-256; the 15 baseline Ahmia HTML files were overwritten by the second-snapshot fetch (recorded in `validation/traceability_report.md`, "Provenance caveat"); all 59 claim rows' snapshots verify |

## 2. Text–figure–data consistency

- 72 references; 38 DOI-bearing references cited are Crossref-verified (48 rows in `references_verified.csv`); one brief attribution corrected and flagged: Chichifoi et al. is arXiv:2512.13207 (preprint), not a Scientific Reports article (`validation/reference_verification_round4.md`). No `[UNVERIFIED]` remains in the manuscript.
- Main display items: Fig. 1 price layers, Fig. 2 supply chains, Fig. 3 EXP-21 out-of-fold primary result, Fig. 4 detection independent vs clustered (renumbered from old Fig. 5), Fig. 5 audit cost–recovery boundary (old Fig. 7), + Table 1 = 6. ED Fig. 3 = allocation consequences (old Fig. 4), ED Fig. 4 = targeting/geometry (old Fig. 6). All vector PDF + 600 dpi PNG, colour-blind-safe palette.
- Main result is direction-consistency-first: 9 of 9 city–model configurations; pooled random-effects difference 40.6 pp (95% CI 30.6–50.5; τ² = 230); I² = 99.9%; 95% prediction interval 3.7–77.4; configuration mean 55.5% (95% CI 37.4–72.4) vs random 12.4%, threshold 59.5%; EXP-1 labelled in-sample sensitivity (47.6% vs 8.9%). Budget numbers use EXP-23 reconciliation (population-weighted main; uniform ¥1,277 / vulnerability ¥1,408 as sensitivity).
- EXP-15 framed as a feasibility boundary under assumed costs (¥50/¥200/¥500 per re-measured record): residual net +¥458 / +¥308 / +¥8 per ¥10,000; random +¥82 / −¥68 / −¥368; no claim of general cost-effectiveness; ED Table 15C holds the three-tier table.
- Hard constraints retained: clustered detection yield drop (23.6% vs 8.0%) and AUC drop (0.71 vs 0.81) in the same sentence; negative result only "in channels accessible to our protocol" from two same-day snapshots.
- Source-verbatim vs interpretive tiers documented (`data/field_tiers.md`); interpretive counts moved to ED Table 21 (exploratory); κ full table only in ED Tables 13/21 (no κ in abstract, main text, legends, cover letter).
- Derived-data documentation: `data/derived_data_README.md` (Landsat 8 scene IDs/dates, GHSL R2023A epoch 2020 — 2025/2030 epochs noted as projections, not used, 1-km average-resampling chain, vulnerability definition); copy at `experiments/_archive_sciencedb/DERIVED_DATA_README.md`; GHS-POP model-based estimate stated in Limitations (g).
- Science Data Bank `10.57760/sciencedb.01dcm`: DataCite findable, registered 2026-12-09, publisher Science Data Bank, creators Chen/Xue/Zhu, V1; rights = restricted access, no licence string → manuscript says "currently marked restricted access"; opening access is in `HUMAN_TASKS.md`.
- EXP-24 (Landsat 9 cross-validation, Nanjing): two Landsat 9 scenes on the same WRS path/row and season (11 Jul 2022; 12 Aug 2022) reproduce the Landsat 8 cell-level pattern (LST r = 0.88–0.89; Spearman 0.87–0.90; NDVI r = 0.92; alignment 0 m; date-specific level offsets +3.7 and +9.2 °C) — ED Table 23, Methods EXP-24. ECOSTRESS was not used (Earthdata authentication). The archived four-date Landsat 8 sensitivity for Nanjing (directional 31.2–49.1% vs random 8.7–14.5%; ED Table 22) is also reported.
- EXP-19 (majority-vote ensemble clean-ranking sensitivity; in-sample EXP-1 protocol): directional 62.4% vs random 12.1%; contrast 50.3 pp (95% CI 46.0–54.3); 90/90 city–draw units positive — ED Table 24, Methods EXP-19.

## 3. TODO inventory (human-dependent, `HUMAN_TASKS.md`)

| Placeholder | Location | Human action |
|---|---|---|
| `[TODO: DOI]` | Methods (Data availability, Code availability) | Run `pipeline/zenodo_upload.py` with `ZENODO_TOKEN` (draft only), review, Publish on Zenodo, replace DOI |
| `[TODO: IRB exemption number / institutional approval]` | Methods (Ethics) | Institutional ethics confirmation |
| Zenodo token | this environment | `ZENODO_TOKEN` is not set (checked 2026-12-24); deposit must be created by a human with a token: `ZENODO_TOKEN=... python pipeline/zenodo_upload.py --publish` (metadata refreshed to round 4) |
| `[TODO: OSF/Zenodo timestamp]` (optional) | HUMAN_TASKS.md | Upload protocol for a public timestamp |
| Reporting Summary | submitted online | Draft mapped to the NC form in `manuscript_ns/statements/reporting_summary_draft.md`; human pastes into the online form |
| ScienceDB access | record `10.57760/sciencedb.01dcm` | Depositor opens access and adds a licence (e.g. CC BY 4.0) |
| Human double coding (interpretive fields only) | `human_coding/` | Optional future validation; not required for the main results |
| Cross-family LLM replication | Limitations | Needs external API access |

## 4. Deliverables

- `submission_package_nc/`: `manuscript_NC.docx`/`.md`, `figures/` (Fig. 1–5 + ED Fig. 1–4), `extended_data/` (ED Tables 1–24 + CSVs), `statements/`, `cover_letter_nc.md/.docx`, `presubmission_enquiry_nc.md`, `suggested_reviewers_nc.md`, `submission_checklist_nc.md`, `highlights_nc.md`, `title_options.md`, `references_verified.csv`, `pre_response_to_reviewers.md`, `redteam_review.md`, `ROUND4_SUMMARY.md`, `FINAL_CHECKLIST.md`, `data_repository.zip`, `MANIFEST_SHA256.json`.
- `ROUND4_SUMMARY.md`: change list, traceability coverage, unresolved items.
