# -*- coding: utf-8 -*-
"""Guardrail for the SA final-fix round: compare numeric tokens and citation structure of manuscript_sa/manuscript_sa.md
at tag `pre-sa-final-fix` (before) and in the working tree (after), after removing the authorised declaration text:
  - the funding sentence (before: 'no specific grant'; after: National Social Science Fund of China, Youth Program (25CSH113))
  - the '[TODO: model version]' marker (AI statement)
  - the '(Table S37)' Supplementary pointer added in Results (authorised pointer alignment)
Everything else — numeric tokens, citation superscript groups, DOIs, URLs, reference order — must be identical.
Outputs: validation/sa_final_diff.md
"""
import os, re, subprocess, json
from collections import Counter
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; MS = os.path.join(ROOT, "manuscript_sa", "manuscript_sa.md"); VAL = os.path.join(ROOT, "validation")
before = subprocess.run(["git", "show", "pre-sa-final-fix:manuscript_sa/manuscript_sa.md"], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout
after = open(MS, encoding="utf-8").read()
def strip_decl(s):
    s = re.sub(r"This research was supported by the National Social Science Fund of China, Youth Program \(25CSH113\)\.", "", s)
    s = re.sub(r"This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors\.", "", s)
    s = s.replace("[TODO: model version]", "")
    s = s.replace(" (Table S37)", "")
    s = s.replace("available at https://doi.org/10.5281/zenodo.25627890.", "reserved: [TODO: DOI].")
    return s
b0, a0 = strip_decl(before), strip_decl(after)
def strip_sup(s): return re.sub(r"<sup>[0-9,]+</sup>", "", s)
def nums(s): return Counter(re.findall(r"\d[\d,]*(?:\.\d+)?", strip_sup(s)))
def supg(s): return Counter(re.findall(r"<sup>([0-9,]+)</sup>", s))
def doiset(s): return Counter(re.findall(r"10\.\d{4,9}/[^\s`)\]<>]+", s))
def urls(s): return Counter(re.findall(r"https?://[^\s`)\]<>]+", s))
nb, na = nums(b0), nums(a0); fails = []
def cmp(name, cb, ca):
    add = ca - cb; rem = cb - ca
    if add or rem: fails.append((name, dict(add), dict(rem)))
    return add, rem
L = ["# SA final-fix guardrail — numeric and citation diff (pre-sa-final-fix -> working tree)", "",
     "Authorised text removed before comparison: the funding sentence (before 'no specific grant' -> after NSSFC Youth Program 25CSH113), the `[TODO: model version]` marker in the AI statement, the `(Table S37)` Supplementary pointer added in Results, and the DOI backfill (reserved [TODO: DOI] -> https://doi.org/10.5281/zenodo.25627890, concept DOI of the Zenodo record); the movement of the Ethics and AI-use statements from Methods to the Acknowledgments block leaves every numeric token and citation group unchanged. All other numeric tokens, citation superscript groups, DOIs and URLs must be identical.", ""]
add, rem = cmp("numeric tokens", nb, na)
L += ["| item | before | after | added | removed |", "|---|---:|---:|---|---|", "| numeric tokens (total) | %d | %d | %s | %s |" % (sum(nb.values()), sum(na.values()), dict(add) or "none", dict(rem) or "none")]
gb, ga = supg(b0), supg(a0); add, rem = cmp("sup groups", gb, ga); L.append("| citation superscript groups | %d | %d | %s | %s |" % (sum(gb.values()), sum(ga.values()), dict(add) or "none", dict(rem) or "none"))
db, da = doiset(b0), doiset(a0); add, rem = cmp("DOIs", db, da); L.append("| DOIs | %d | %d | %s | %s |" % (sum(db.values()), sum(da.values()), dict(add) or "none", dict(rem) or "none"))
ub, ua = urls(b0), urls(a0); add, rem = cmp("URLs", ub, ua); L.append("| URLs | %d | %d | %s | %s |" % (sum(ub.values()), sum(ua.values()), dict(add) or "none", dict(rem) or "none"))
# reference order
kb = subprocess.run(["git", "show", "pre-sa-final-fix:manuscript_sa/build/reference_keys_sa.json"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
ka = open(os.path.join(ROOT, "manuscript_sa", "build", "reference_keys_sa.json"), encoding="utf-8").read()
same_refs = json.loads(kb) == json.loads(ka)
L.append("| reference key order identical | | | %s | |" % ("yes" if same_refs else "NO"))
if not same_refs: fails.append(("reference keys",))
# authorised changes present in after
fund_ok = "This research was supported by the National Social Science Fund of China, Youth Program (25CSH113)." in after and "no specific grant" not in after
ai_ok = ("[TODO: model version]" not in after) and ("deepseek-v4-flash" in after) and ("DeepSeek" in after)
L += ["", "- funding sentence present after edit (NSSFC 25CSH113) and old 'no specific grant' sentence absent: **%s**" % ("yes" if fund_ok else "NO"),
      "- AI statement names the model (`deepseek-v4-flash`, DeepSeek) with no `[TODO: model version]` left: **%s**" % ("yes" if ai_ok else "NO")]
if not (fund_ok and ai_ok): fails.append(("declaration text", fund_ok, ai_ok))
# sentence-level text changes (for the record)
import difflib
def sents(s): return [x.strip() for x in re.split(r"(?<=[.!?])\s+|\n\n", s) if x.strip()]
chg = [d for d in difflib.unified_diff(sents(before), sents(after), lineterm="", n=0) if d.startswith(("+", "-")) and not d.startswith(("+++", "---"))]
L += ["", "## Changed sentences (word-level diff; expected: declarations + authorised wording only)", ""] + ["- " + d[:300] for d in chg]
L += ["", "**RESULT: %s**" % ("PASS — no numeric token, citation group, DOI, URL or reference changed outside the authorised declaration text" if not fails else "FAIL — " + str(fails))]
open(os.path.join(VAL, "sa_final_diff.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("diff RESULT:", "PASS" if not fails else fails)
