# -*- coding: utf-8 -*-
"""Round 5 Phase 2: abstract rewrite (<=150 words), Zenodo-primary data availability, ScienceDB as supplementary (restricted),
HUMAN_TASKS reduced to two items, traceability 58 rows (abstract no longer quotes the Shenzhen count)."""
import io, re
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
def rep(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old); assert n == 1, (path, n, old[:70]); s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)

# 1. abstract
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"; s = io.open(p, encoding="utf-8").read()
old_ab = s.split("## Abstract\n\n")[1].split("\n\n## Introduction")[0]
new_ab = ('Climate-adaptation funds flow through environmental records—monitoring reports, certificates and carbon accounts—produced by regulated firms. '
 'These records can be falsified, and the recorded payments are quantifiable: ¥170–¥18,576 per report in the price layer and ¥30–¥6,430 in the proceeds layer, from 53 coded public records. '
 'In simulation-based experiments on Landsat 8 and GHSL data (3 cities, 3 model classes, 30 draws), directional "compliance-pass" contamination of 10% of training labels removed vulnerable neighbourhoods from a top-decile priority list out-of-fold more often than random contamination, in 9 of 9 city–model configurations '
 '(pooled difference 40.6 percentage points, 95% CI 30.6–50.5; magnitudes vary by setting). '
 'At the same audit budget, a residual-risk audit detected about four times as many poisoned records as random audit (32.9% versus 8.0% at 10% coverage). '
 'In the channels accessible to our protocol, we found no evidence of a market in environmental training data.')
assert s.count(old_ab) == 1; s = s.replace(old_ab, new_ab)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 2. methods: Data paragraph and Data availability
p = ROOT + r"\manuscript_ns\methods_template.md"; s = io.open(p, encoding="utf-8").read()
R = [
 ("**Data.** Cell-level tables for Nanjing, Beijing and Shanghai come from the archived Science Data Bank release (`10.57760/sciencedb.01dcm`; registered in DataCite on 9 December 2026, access currently recorded as restricted).",
  "**Data.** Cell-level tables for Nanjing, Beijing and Shanghai come from the archived release; the same three-city tables, build code and derivation notes are included in the Zenodo archive, and are also deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`)."),
 ("The archived cell-level tables are deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`; registered in DataCite on 9 December 2026); the record is currently marked restricted access, so public download depends on the depositor opening access (see `HUMAN_TASKS.md`).",
  "The same cell-level tables are additionally deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`; recorded there as restricted access); the Zenodo archive is the primary access route and contains an identical copy of the three-city tables together with `data/derived_data_README.md` (scene IDs, acquisition dates, GHSL R2023A epoch-2020 layers, 1-km aggregation chain and vulnerability definition)."),
 ("The registry has 59 rows (51 anchored to a verbatim quote, 4 derived arithmetically from anchored rows, 4 aggregate counts); all 59 passed,",
  "The registry has 58 rows (50 anchored to a verbatim quote, 4 derived arithmetically from anchored rows, 4 aggregate counts); all 58 passed,"),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 3. traceability: drop abstract Shenzhen row, update AB-03 anchor
p = ROOT + r"\pipeline\traceability.py"; s = io.open(p, encoding="utf-8").read()
i = s.find('add(id="AB-04"'); j = s.find('# --- Price-layer cases ---')
assert i > 0 and j > i; s = s[:i] + s[j:]
a = '"From 53 coded public records we document fees and illegal gains for falsified compliance records"'
b = '"from 53 coded public records."'
assert s.count(a) == 1; s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 4. derived_data_README section 5
p = ROOT + r"\data\derived_data_README.md"; s = io.open(p, encoding="utf-8").read()
i = s.find("## 5. Access status of the Science Data Bank record")
new5 = ("## 5. Access route and Science Data Bank status\n\n"
 "The three-city cell tables, the build code and this derivation note are included in the Zenodo archive (primary access route; DOI `[TODO: DOI]` in the manuscript). The same tables are additionally deposited in Science Data Bank, DOI `10.57760/sciencedb.01dcm` (registered findable in DataCite on 9 December 2026; publisher Science Data Bank; creators Yongjin Chen, Ziying Xue and Songze Zhu; version V1, one file, 1.8 MB). DataCite records the rights of that record as restricted access and the landing page carries no licence string, so the manuscript cites it as a supplementary deposit recorded as restricted, while the Zenodo archive holds an identical copy of the tables and this README.\n")
s = s[:i] + new5
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 5. data/code availability statement
p = ROOT + r"\manuscript_ns\statements\data_code_availability.md"
io.open(p, "w", encoding="utf-8", newline="\n").write("""# Data and code availability

The de-identified record-level dataset (53 records: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index, Telegram, academic or non-China records — and 13 new expansion cases; the 14 de-duplicated expansion entries include one duplicate refinement), the codebooks and arbitration decisions, the layered price tables, the claim-traceability registry (`validation/claim_traceability.csv`, generated by `pipeline/traceability.py`), the field-tier definition (`data/field_tiers.md`), the derived-data documentation (`data/derived_data_README.md`), the three-city 1-km cell tables (`experiments/_archive_sciencedb/nanjing/results/cities/{nanjing,beijing,shanghai}/cells.csv`), a frozen human double-coding protocol for the interpretive fields and templates, and all analysis and figure scripts are deposited at Zenodo: [TODO: DOI]. The deposit contains a SHA-256 manifest and `run_all.py`, which rebuilds every table and figure from the stored data. Raw third-party web pages are not redistributed; retrieval metadata and SHA-256 hashes are retained and available from the authors.

The same cell-level tables are additionally deposited in Science Data Bank, DOI `10.57760/sciencedb.01dcm` (registered in DataCite on 9 December 2026; recorded there as restricted access); the Zenodo archive is the primary access route and contains an identical copy of the tables with `data/derived_data_README.md` (Landsat 8 scene IDs and acquisition dates, GHSL R2023A epoch-2020 layers, 1-km aggregation chain and vulnerability definition).
""")

# 6. HUMAN_TASKS: two items only
io.open(ROOT + r"\HUMAN_TASKS.md", "w", encoding="utf-8", newline="\n").write("""# HUMAN_TASKS — two items that require a human

Date: 2026-12-24 (Round 5). Everything else that previously needed a human is resolved or no longer blocks the submission: the de-identified data, code, three-city derived tables and derivation notes are in the Zenodo-ready package (`submission_package_nc/data_repository.zip`, `submission_package_nc/MANIFEST_SHA256.json`), so public access no longer depends on opening the Science Data Bank record (it is cited as a supplementary deposit recorded as restricted); the Reporting Summary is drafted in `manuscript_ns/statements/reporting_summary_draft.md`; interpretive-field coding is exploratory and not needed for the main results.

## 1. Publish the Zenodo deposit and backfill the DOI

1. Create a Zenodo access token with scopes `deposit:write` and `deposit:actions` (zenodo.org → Account → Applications).
2. From the workspace root run (this creates the deposition, uploads the zip, sets the metadata and publishes):
   `ZENODO_TOKEN=<token> python pipeline/zenodo_upload.py --publish`
   (Without `--publish` it creates a draft and prints the record URL; review it, then publish on the Zenodo page.)
3. The script prints the DOI and writes `submission_package_nc/zenodo_deposition.json`. Replace `[TODO: DOI]` in `manuscript_ns/methods_template.md` (Data and Code availability), `data/derived_data_README.md` (§5), and `manuscript_ns/statements/data_code_availability.md`; then rerun `python pipeline/manuscript_ns_build.py`, `python pipeline/reproduce_check.py`, `python pipeline/make_submission_package_nc.py` (the DOCX/PDF must carry the DOI).

## 2. Institutional ethics confirmation number

1. Submit the ethics exemption/approval request to the institutional committee: the study analyses public documents and public satellite/population data; no human participants; no hidden-service host visited; no seller contacted (`manuscript_ns/statements/ethics_statement.md`).
2. Replace `[TODO: IRB exemption number / institutional approval]` in `manuscript_ns/methods_template.md` (Ethics) with the number, then rerun `python pipeline/manuscript_ns_build.py`, `python pipeline/reproduce_check.py` and `python pipeline/make_submission_package_nc.py`.
""")

# 7. zenodo upload metadata text
p = ROOT + r"\pipeline\zenodo_upload.py"; s = io.open(p, encoding="utf-8").read()
a = "De-identified coded records (53: 40 base records and 14 de-duplicated expansion entries), codebooks, arbitration, layered price tables, claim-traceability registry (59/59),"
b = "De-identified coded records (53: 40 base records — 27 Chinese enforcement or judicial cases, two Chinese press investigations and 11 market-index/Telegram/academic/non-China records — plus 13 new expansion cases; 14 de-duplicated expansion entries), codebooks, arbitration, layered price tables, claim-traceability registry (58/58), field tiers, derived-data README, three-city 1-km cell tables,"
assert s.count(a) == 1; s = s.replace(a, b)
s = s.replace("claim-traceability registry (59/59), field tiers, derived-data README, three-city 1-km cell tables, field tiers, derived-data README,", "claim-traceability registry (58/58), field tiers, derived-data README, three-city 1-km cell tables,")
s = s.replace("reproduce_check 156/156, traceability 59/59)", "reproduce_check 156/156, traceability 58/58)")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 8. count strings in current-facing docs
for rel in [r"manuscript_ns\cover_letter_nc.md", r"manuscript_ns\submission_checklist_nc.md", r"manuscript_ns\statements\reporting_summary_draft.md",
            r"NOT_REDISTRIBUTED.md", r"pipeline\fig_prisma.py", r"README.md", r"FINAL_CHECKLIST.md", r"pre_response_to_reviewers.md"]:
    p = ROOT + "\\" + rel; s = io.open(p, encoding="utf-8").read()
    s2 = s.replace("59/59", "58/58").replace("59 rows", "58 rows").replace("51 verbatim", "50 verbatim").replace("51 anchored", "50 anchored").replace("59 claims", "58 claims").replace("59 claim", "58 claim")
    if s2 != s: io.open(p, "w", encoding="utf-8", newline="\n").write(s2)
print("phase2 edits applied")
