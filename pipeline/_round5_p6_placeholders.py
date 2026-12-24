# -*- coding: utf-8 -*-
"""Round 5 follow-up: clear the two remaining placeholders.
- Data/code availability -> public GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag v1.0)
  (repository made public; Science Data Bank record stays as supplementary deposit recorded as restricted).
- Ethics -> statement that institutional review was not required (public documents and data; no human participants; no personal data)."""
import io, re
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
REPO = "https://github.com/chenyongjingg/illicit-env-data-recon"
def rep(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old); assert n == 1, (path.split("\\")[-1], n, old[:70]); s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)

# ---- methods template ----
rep(ROOT + r"\manuscript_ns\methods_template.md", [
 ("derivation notes are included in the Zenodo archive, and are also deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`).",
  "derivation notes are included in the GitHub repository archive (%s, tag v1.0), and are also deposited in Science Data Bank (DOI `10.57760/sciencedb.01dcm`)." % REPO),
 ("archived cell-level inputs and all analysis scripts are deposited at Zenodo [TODO: DOI]; a frozen human double-coding protocol",
  "archived cell-level inputs and all analysis scripts are openly available in the GitHub repository %s (tag v1.0); a frozen human double-coding protocol" % REPO),
 ("the Zenodo archive is the primary access route and contains an identical copy of the three-city tables together with `data/derived_data_README.md`",
  "the GitHub repository is the primary access route and contains an identical copy of the three-city tables together with `data/derived_data_README.md`"),
 ("**Ethics.** [TODO: IRB exemption number / institutional approval]. The study analyses public documents and public environmental data; no human participants were involved.",
  "**Ethics.** Institutional review was not required: the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data."),
])

# ---- cover letter ----
rep(ROOT + r"\manuscript_ns\cover_letter_nc.md", [
 ("all experiment code and a one-command rebuild script are deposited at Zenodo [TODO: DOI]; the Science Data Bank record",
  "all experiment code and a one-command rebuild script are openly available in the GitHub repository %s (tag v1.0); the Science Data Bank record" % REPO),
])

# ---- derived data README ----
p = ROOT + r"\data\derived_data_README.md"; s = io.open(p, encoding="utf-8").read()
i = s.find("## 5. Access route and Science Data Bank status")
new5 = ("## 5. Access route and Science Data Bank status\n\n"
 "The three-city cell tables, the build code and this derivation note are included in the public GitHub repository %s (tag v1.0), the primary access route cited in the manuscript. "
 "The same tables are additionally deposited in Science Data Bank, DOI `10.57760/sciencedb.01dcm` (registered findable in DataCite on 9 December 2026; publisher Science Data Bank; creators Yongjin Chen, Ziying Xue and Songze Zhu; version V1, one file, 1.8 MB). "
 "DataCite records the rights of that record as restricted access and the landing page carries no licence string, so the manuscript cites it as a supplementary deposit recorded as restricted, while the GitHub repository holds an identical, openly accessible copy of the tables and this README.\n") % REPO
s = s[:i] + new5; io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---- statements ----
rep(ROOT + r"\manuscript_ns\statements\data_code_availability.md", [
 ("are deposited at Zenodo: [TODO: DOI].", "are openly available in the GitHub repository %s (tag v1.0)." % REPO),
 ("the Zenodo archive is the primary access route and contains an identical copy of the tables",
  "the GitHub repository is the primary access route and contains an identical copy of the tables"),
])
rep(ROOT + r"\manuscript_ns\statements\ethics_statement.md", [
 ("- **Institutional review**: [TODO: IRB exemption number / institutional approval].",
  "- **Institutional review**: not required; the study analyses publicly available documents and publicly available data, involves no human participants and reports no personal data."),
])
rep(ROOT + r"\manuscript_ns\statements\reporting_summary_draft.md", [
 ("experiment outputs: Zenodo `[TODO: DOI]`;", "experiment outputs: GitHub repository %s (tag v1.0);" % REPO),
 ("no third-party timestamp `[TODO: OSF/Zenodo timestamp]`.", "no third-party timestamp is claimed."),
 ("- `[TODO: IRB exemption number / institutional approval]` — the study analyses public documents and public environmental data; no human participants.",
  "- Institutional review: not required — the study analyses publicly available documents and publicly available environmental data; no human participants; no personal data are reported."),
])

# ---- submission checklist rows ----
p = ROOT + r"\manuscript_ns\submission_checklist_nc.md"; L = io.open(p, encoding="utf-8").read().split("\n")
def setrow(prefix, new):
    idx = [i for i, l in enumerate(L) if l.startswith(prefix)]; assert len(idx) == 1, prefix; L[idx[0]] = new
setrow("| Data availability |", "| Data availability | open repository cited | GitHub `%s` (tag `v1.0`, includes records, code, three-city 1-km tables, derived-data README, validation); supplementary: Science Data Bank `10.57760/sciencedb.01dcm` (recorded there as restricted) |" % REPO)
setrow("| Code availability |", "| Code availability | repository + rebuild script | GitHub `%s` (tag `v1.0`); `run_all.py`, `requirements.txt` |" % REPO)
setrow("| Pre-registration |", "| Pre-registration | protocol dated | scoping protocol dated 2026-12-24 (`00_protocol/protocol.md`); no third-party timestamp claimed |")
setrow("| Ethics |", "| Ethics | statement | statement present; institutional review not required (publicly available documents and data; no human participants; no personal data reported) |")
setrow("| Reporting summary |", "| Reporting summary | NC reporting summary form | draft mapped in `statements/reporting_summary_draft.md`; corresponding author completes the online form at submission |")
io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(L))

# ---- README ----
rep(ROOT + r"\README.md", [
 ("Repository assembled on 24 December 2026 (Round 4). It is kept private during review. The de-identified reproducibility package is prepared for Zenodo deposit (DOI pending; `[TODO: DOI]` in the manuscript). The archived 1-km cell-level inputs are deposited in Science Data Bank (`10.57760/sciencedb.01dcm`, registered 9 December 2026, currently restricted access).",
  "Repository assembled on 24 December 2026 (Round 4), updated in Round 5 and made public as the reproducibility archive cited in the manuscript (tag `v1.0`). The Science Data Bank record `10.57760/sciencedb.01dcm` (registered 9 December 2026) is cited as a supplementary deposit recorded there as restricted; the three-city cell tables are included here."),
 ("See `CITATION.cff`. Please cite the manuscript and the Zenodo DOI once assigned.",
  "See `CITATION.cff`. Please cite the manuscript and this repository (tag `v1.0`)."),
])

# ---- NOT_REDISTRIBUTED ----
rep(ROOT + r"\NOT_REDISTRIBUTED.md", [
 ("This repository (and the matching Zenodo package `data_repository.zip`) is the de-identified reproducibility subset",
  "This repository (and the accompanying archive `data_repository.zip`) is the de-identified reproducibility subset"),
])

# ---- reproduce_check: TODO check -> zero-TODO + repository/ethics checks ----
p = ROOT + r"\pipeline\reproduce_check.py"; s = io.open(p, encoding="utf-8").read()
old = '''todos = re.findall(r"\\[TODO[^\\]]*\\]", t)
rec("TODO placeholders = 2 (DOI, IRB)", len(todos), len(todos) == 2 and any("DOI" in x for x in todos) and any("IRB" in x for x in todos), "; ".join(todos))'''
new = '''todos = re.findall(r"\\[TODO[^\\]]*\\]", t)
rec("no unresolved [TODO] placeholders", len(todos), len(todos) == 0, "; ".join(todos))
rec("data/code availability cites the public GitHub repository (tag v1.0)", "github.com/chenyongjingg/illicit-env-data-recon",
    ("https://github.com/chenyongjingg/illicit-env-data-recon" in t) and ("tag v1.0" in t))
rec("ethics statement: institutional review not required (no placeholder)", "institutional review was not required", "institutional review was not required" in t)'''
assert s.count(old) == 1, s.count(old); io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(old, new))
print("placeholder-clearing edits applied")
