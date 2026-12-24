# -*- coding: utf-8 -*-
"""Round 6 Phase 5 prep: reserved [TODO: DOI] after GitHub URL; Zenodo-GitHub release steps/metadata; HUMAN_TASKS two items;
cover letter sync with refined abstract; title subtitle candidates; pre_response pointer; reproduce_check TODO rule."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
REPO = "https://github.com/chenyongjingg/illicit-env-data-recon"
def rep(path, pairs):
    s = io.open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = s.count(old); assert n == 1, (path.split("\\")[-1], n, old[:70]); s = s.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="\n").write(s)

# pre_response pointer
rep(ROOT + r"\pre_response_to_reviewers.md", [
 ("Limitations (g) states the assumed mapping", "Limitations (f) states the assumed mapping"),
])

# methods: reserved DOI line after the GitHub citation
rep(ROOT + r"\manuscript_ns\methods_template.md", [
 ("(tag v1.0); a frozen human double-coding protocol for the interpretive fields is included there for future validation.",
  "(tag v1.0); a DOI-bearing Zenodo archive of this release is reserved ([TODO: DOI]); a frozen human double-coding protocol for the interpretive fields is included there for future validation."),
 ("the GitHub repository is the primary access route and contains an identical copy of the three-city tables together with `data/derived_data_README.md`",
  "the GitHub repository is the primary access route and contains an identical copy of the three-city tables together with `data/derived_data_README.md` (a DOI-bearing Zenodo archive of the same release is reserved: [TODO: DOI])"),
])
# statements + derived README reserved line
rep(ROOT + r"\manuscript_ns\statements\data_code_availability.md", [
 ("are openly available in the GitHub repository %s (tag v1.0)." % REPO,
  "are openly available in the GitHub repository %s (tag v1.0). A DOI-bearing Zenodo archive of the same release is reserved ([TODO: DOI])." % REPO),
])
p = ROOT + r"\data\derived_data_README.md"; s = io.open(p, encoding="utf-8").read()
a = "the primary access route cited in the manuscript."
b = "the primary access route cited in the manuscript; a DOI-bearing Zenodo archive of the same release is reserved ([TODO: DOI])."
assert s.count(a) == 1; s = s.replace(a, b); io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# reproduce_check: exactly one reserved [TODO: DOI], located after the GitHub URL
p = ROOT + r"\pipeline\reproduce_check.py"; s = io.open(p, encoding="utf-8").read()
old = '''todos = re.findall(r"\\[TODO[^\\]]*\\]", t)
rec("no unresolved [TODO] placeholders", len(todos), len(todos) == 0, "; ".join(todos))'''
new = '''todos = re.findall(r"\\[TODO[^\\]]*\\]", t)
rec("exactly one reserved [TODO: DOI], placed after the GitHub URL", "[TODO: DOI]", todos == ["[TODO: DOI]"] and 0 <= t.find("https://github.com/chenyongjingg/illicit-env-data-recon") < t.find("[TODO: DOI]"), "; ".join(todos))'''
assert s.count(old) == 1
s = s.replace(old, new); io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# HUMAN_TASKS: two items only
io.open(ROOT + r"\HUMAN_TASKS.md", "w", encoding="utf-8", newline="\n").write("""# HUMAN_TASKS — two items

Date: 2026-12-24 (Round 6). The manuscript is submission-ready apart from two confirmations that only a human can make. No other tasks are pending (the repository is public at tag `v1.0`; the reserved DOI line is the only placeholder in the manuscript).

## 1. Publish the Zenodo archive and backfill the DOI

The data and code are openly available in the GitHub repository https://github.com/chenyongjingg/illicit-env-data-recon (tag `v1.0`). A DOI-bearing copy is reserved in the Data availability text as `[TODO: DOI]`. Two ways to obtain the DOI (see `manuscript_ns/ZENODO_GITHUB_RELEASE_STEPS.md` for the full steps and metadata):

- **A. GitHub–Zenodo webhook (recommended).** Enable the repository at zenodo.org → GitHub; on GitHub create a Release for the existing tag `v1.0` (title "v1.0", attach `illicit-env-data-recon_v1.0_zenodo.zip` from `submission_package_nc/`); Zenodo archives the release and mints a DOI automatically.
- **B. Manual upload.** Zenodo → New upload → upload `illicit-env-data-recon_v1.0_zenodo.zip`; paste title/description/creators/keywords/licence from `zenodo_metadata.json` → Publish.

Then replace `[TODO: DOI]` (Methods Data availability, twice; `manuscript_ns/statements/data_code_availability.md`; `data/derived_data_README.md`) with the DOI, and rerun:
`python pipeline/manuscript_ns_build.py && python pipeline/reproduce_check.py && python pipeline/make_repository_package.py && python pipeline/make_submission_package_nc.py`.

## 2. Confirm the institutional ethics self-determination is valid

The Methods Ethics statement reads: "Institutional review was not required: the study analyses publicly available documents and publicly available environmental data, involves no human participants and reports no personal data." Confirm with your institution that this self-determination (no formal approval number required for research on publicly available documents and data involving no human participants) is consistent with its rules. If the institution issues a written exemption reference, add it to that sentence and rebuild as above; no other change is needed.
""")

# cover letter sync with refined abstract opening
rep(ROOT + r"\manuscript_ns\cover_letter_nc.md", [
 ("**The problem.** Climate-adaptation funds flow through environmental records—monitoring reports, certificates and carbon accounts—produced by regulated firms and their contractors. If those records can be falsified and bought, the allocation that depends on them inherits the market.",
  "**The problem.** Climate-adaptation funds go where environmental records—monitoring reports, certificates and carbon accounts—say they should. Those records are produced by regulated firms and their contractors and can be falsified and bought, so the allocation that depends on them inherits the market."),
 ("is a supplementary deposit recorded there as restricted.",
  "is a supplementary deposit recorded there as restricted; a DOI-bearing Zenodo archive of the same release is reserved (DOI to be inserted in the Data availability text)."),
])

# title options: subtitle candidates (for the authors; not applied)
p = ROOT + r"\manuscript_ns\title_options.md"; s = io.open(p, encoding="utf-8").read()
s += ("\n\n## Subtitle candidates (Round 6; for the authors' decision; the title is unchanged in the manuscript)\n\n"
      "- Main title + subtitle A: **Pricing environmental compliance: data fraud and the integrity of climate-adaptation investment — evidence from 53 coded records, a multi-city out-of-fold simulation and an audit cost–recovery boundary**\n"
      "- Main title + subtitle B: **Pricing environmental compliance: data fraud and the integrity of climate-adaptation investment — from 53 coded records to priority lists and audit recovery**\n\n"
      "Neither subtitle is applied; the submitted title remains option 1 above.\n")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("final docs edits applied")
