# -*- coding: utf-8 -*-
"""Frozen-facts guardrail for copy-editing (Round 6).

Extract a fingerprint of every numeric token, record ID, citation superscript group, DOI and URL from
manuscript_ns/manuscript_ns.md, plus section word counts. Usage:
    python pipeline/frozen_facts.py before          -> validation/frozen_facts_before.json (+ wordcount_before.json)
    python pipeline/frozen_facts.py after           -> validation/frozen_facts_after.json
    python pipeline/frozen_facts.py diff            -> validation/frozen_facts_diff.md
Diff semantics: the SET of distinct facts must be identical (no numeric token / ID / citation group / DOI / URL added
or removed). Occurrence-count decreases are reported as "de-duplication" only when the token is still present elsewhere;
occurrence increases or any set difference are failures.
"""
import os, re, sys, json
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(ROOT, "manuscript_ns", "manuscript_ns.md")
VAL = os.path.join(ROOT, "validation"); os.makedirs(VAL, exist_ok=True)

def wc(s):
    s = re.sub(r"</?sup>", "", s); s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    return len(s.split())

def sections(t):
    out = {}
    out["abstract"] = t.split("## Abstract")[1].split("## Introduction")[0]
    out["introduction"] = t.split("## Introduction")[1].split("## Results")[0]
    out["results"] = t.split("## Results")[1].split("## Discussion")[0]
    out["discussion"] = t.split("## Discussion")[1].split("## Limitations")[0]
    out["limitations"] = t.split("## Limitations")[1].split("## References")[0]
    out["methods"] = t.split("## Methods")[1].split("## Extended Data")[0]
    return out

def extract(path):
    t = open(path, encoding="utf-8").read()
    t_no_sup = re.sub(r"<sup>[0-9,]+</sup>", " ", t)
    nums = Counter(re.findall(r"\d[\d,]*(?:\.\d+)?", t_no_sup))
    ids = Counter(re.findall(r"\b(?:RED-[A-Z]+-\d+|EXP-R\d+|CASE-\d+)\b", t))
    sup_groups = Counter(re.findall(r"<sup>([0-9,]+)</sup>", t))
    sup_numbers = Counter(x for g in re.findall(r"<sup>([0-9,]+)</sup>", t) for x in g.split(","))
    dois = sorted(set(re.findall(r"10\.\d{4,9}/[^\s)\]<>\"',;]+", t)))
    urls = sorted(set(re.findall(r"https?://[^\s)\]<>\"']+", t)))
    refs_sec = t.split("## References")[1].split("## Figure legends")[0]
    ref_nums = re.findall(r"^(\d+)\. ", refs_sec, flags=re.M)
    secs = sections(t)
    words = {k: wc(v) for k, v in secs.items()}
    words["main_intro_results_discussion"] = words["introduction"] + words["results"] + words["discussion"]
    words["main_intro_to_limitations"] = words["main_intro_results_discussion"] + words["limitations"]
    return dict(nums=dict(nums), ids=dict(ids), sup_groups=dict(sup_groups), sup_numbers=dict(sup_numbers), dois=dois, urls=urls,
                n_refs=len(ref_nums), ref_nums_ok=(ref_nums == [str(i) for i in range(1, len(ref_nums) + 1)]), words=words, total_words=wc(t))

def diff(before, after):
    fails = []; dedup = []
    for key in ("nums", "ids", "sup_groups", "sup_numbers"):
        b = before[key]; a = after[key]
        new = sorted(set(a) - set(b)); gone = sorted(set(b) - set(a))
        if new: fails.append("%s: NEW tokens %s" % (key, new[:20]))
        if gone: fails.append("%s: MISSING tokens %s" % (key, gone[:20]))
        for k in sorted(set(a) & set(b)):
            if a[k] < b[k]:
                tag = "de-dup (token still present)" if a[k] > 0 else "REMOVED"
                (dedup if a[k] > 0 else fails).append("%s %r: %d -> %d (%s)" % (key, k, b[k], a[k], tag))
            elif a[k] > b[k]:
                fails.append("%s %r: %d -> %d (occurrences increased)" % (key, k, b[k], a[k]))
    for key in ("dois", "urls"):
        new = sorted(set(after[key]) - set(before[key])); gone = sorted(set(before[key]) - set(after[key]))
        if new: fails.append("%s: NEW %s" % (key, new))
        if gone: fails.append("%s: MISSING %s" % (key, gone))
    if before["n_refs"] != after["n_refs"] or not after["ref_nums_ok"]: fails.append("reference count/numbering changed: %s -> %s" % (before["n_refs"], after["n_refs"]))
    return fails, dedup

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "before"
    if cmd in ("before", "after"):
        d = extract(MD)
        json.dump(d, open(os.path.join(VAL, "frozen_facts_%s.json" % cmd), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump(d["words"], open(os.path.join(VAL, "wordcount_%s.json" % cmd), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("%s: %d numeric tokens (%d distinct), %d ids, %d sup groups, %d sups, %d DOIs, %d URLs, refs %d | words: %s" % (
            cmd, sum(d["nums"].values()), len(d["nums"]), sum(d["ids"].values()), len(d["sup_groups"]), sum(d["sup_numbers"].values()), len(d["dois"]), len(d["urls"]), d["n_refs"],
            {k: d["words"][k] for k in ("abstract", "introduction", "results", "discussion", "limitations", "main_intro_results_discussion", "main_intro_to_limitations", "methods")}))
    elif cmd == "diff":
        b = json.load(open(os.path.join(VAL, "frozen_facts_before.json"), encoding="utf-8")); a = json.load(open(os.path.join(VAL, "frozen_facts_after.json"), encoding="utf-8"))
        fails, dedup = diff(b, a)
        L = ["# Frozen-facts diff (before vs after copy-editing)", "", "Generated by `pipeline/frozen_facts.py diff` from `validation/frozen_facts_before.json` and `validation/frozen_facts_after.json`.", "",
             "| Category | Before | After | Set diff |", "|---|---|---|---|",
             "| numeric tokens (total / distinct) | %d / %d | %d / %d | %s |" % (sum(b["nums"].values()), len(b["nums"]), sum(a["nums"].values()), len(a["nums"]), "none" if not (set(a["nums"]) ^ set(b["nums"])) else "DIFF"),
             "| record / expansion IDs (total / distinct) | %d / %d | %d / %d | %s |" % (sum(b["ids"].values()), len(b["ids"]), sum(a["ids"].values()), len(a["ids"]), "none" if not (set(a["ids"]) ^ set(b["ids"])) else "DIFF"),
             "| citation superscript groups (distinct) | %d | %d | %s |" % (len(b["sup_groups"]), len(a["sup_groups"]), "none" if set(a["sup_groups"]) == set(b["sup_groups"]) else "DIFF"),
             "| citation numbers (distinct) | %d | %d | %s |" % (len(b["sup_numbers"]), len(a["sup_numbers"]), "none" if set(a["sup_numbers"]) == set(b["sup_numbers"]) else "DIFF"),
             "| DOIs | %d | %d | %s |" % (len(b["dois"]), len(a["dois"]), "none" if set(a["dois"]) == set(b["dois"]) else "DIFF"),
             "| URLs | %d | %d | %s |" % (len(b["urls"]), len(a["urls"]), "none" if set(a["urls"]) == set(b["urls"]) else "DIFF"),
             "| reference list numbers | %d (contiguous: %s) | %d (contiguous: %s) | %s |" % (b["n_refs"], b["ref_nums_ok"], a["n_refs"], a["ref_nums_ok"], "none" if (b["n_refs"] == a["n_refs"] and a["ref_nums_ok"]) else "DIFF"),
             "", "**Result: %s**" % ("PASS - no numeric token, record ID, citation number/group, DOI or URL was added, removed or changed." if not fails else "FAIL - see below"), ""]
        if fails:
            L += ["## FAILURES", ""] + ["- " + f for f in fails]
        L += ["", "## Occurrence-count decreases that are de-duplication only (token still present elsewhere; allowed by the editing brief)", ""]
        L += (["- " + d for d in dedup] if dedup else ["(none)"])
        open(os.path.join(VAL, "frozen_facts_diff.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
        print("RESULT:", "PASS" if not fails else "FAIL", "| dedup entries:", len(dedup))
        for f in fails: print("  FAIL:", f)
        raise SystemExit(0 if not fails else 1)
if __name__ == "__main__":
    main()
