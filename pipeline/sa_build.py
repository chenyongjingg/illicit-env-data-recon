# -*- coding: utf-8 -*-
"""Build the Science Advances manuscript (branch sa-revision) from templates + verified bibliography.
Citations: 72 verified references of the frozen NC list + 2 Crossref-verified additions (dulleck2006, short2010),
renumbered in order of first appearance: main text -> Materials and Methods -> figure captions -> tables.
Outputs: manuscript_sa/manuscript_sa.md, manuscript_sa/build/build_report_sa.json, reference_keys_sa.json
"""
import os, re, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"; NS = os.path.join(ROOT, "manuscript_ns"); SA = os.path.join(ROOT, "manuscript_sa")
keys = json.load(open(os.path.join(NS, "build", "reference_keys.json"), encoding="utf-8"))
frozen = open(os.path.join(NS, "manuscript_ns.md"), encoding="utf-8").read()
refsec = frozen.split("## References")[1].split("## Figure legends")[0] if "## Figure legends" in frozen.split("## References")[1] else frozen.split("## References")[1]
refs_frozen = [re.sub(r"^\d+\.\s", "", l.strip()) for l in refsec.split("\n") if re.match(r"^\d+\.\s", l.strip())]
assert len(refs_frozen) == len(keys) == 72
BIB = dict(zip(keys, refs_frozen))
BIB.update({
 "dulleck2006": "Dulleck, U. & Kerschbamer, R. On doctors, mechanics, and computer specialists: the economics of credence goods. <i>J. Econ. Lit.</i> <b>44</b>, 5–42 (2006). https://doi.org/10.1257/002205106776162717",
 "short2010": "Short, J. L. & Toffel, M. W. Making self-regulation more than merely symbolic: the critical role of the legal environment. <i>Adm. Sci. Q.</i> <b>55</b>, 361–396 (2010). https://doi.org/10.2189/asqu.2010.55.3.361",
})
def render(template_path, order):
    text = open(template_path, encoding="utf-8").read()
    def cite(ks):
        nums = []
        for k in ks:
            if k not in BIB: raise KeyError("unknown cite " + k)
            if k not in order: order.append(k)
            nums.append(order.index(k) + 1)
        return "<sup>%s</sup>" % ",".join(str(n) for n in sorted(set(nums)))
    def repl(m):
        raw = m.group(1).strip()
        if raw == "REFS": return "{{REFS}}"
        ks = [k.strip() for k in raw.split(",")]
        if all(k in BIB for k in ks): return cite(ks)
        raise KeyError("unknown placeholder " + raw)
    return re.sub(r"\{\{([^{}]+)\}\}", repl, text)
order = []
main_txt = render(os.path.join(SA, "sa_template.md"), order)
meth_txt = render(os.path.join(SA, "sa_methods_template.md"), order)
cap_txt = render(os.path.join(SA, "sa_captions_template.md"), order)
supp_txt = ""
supp_path = os.path.join(SA, "supplementary_text_template.md")
if os.path.exists(supp_path):
    supp_txt = render(supp_path, order)
    open(os.path.join(SA, "supplementary_text.md"), "w", encoding="utf-8").write(supp_txt + "\n")
refs = "\n".join("%d. %s" % (i, BIB[k]) for i, k in enumerate(order, 1))
nc = open(os.path.join(NS, "manuscript_ns_template.md"), encoding="utf-8").read()
tbl = nc[nc.index("## Table 1 |"):].rstrip()
tbl_body = tbl.split("\n", 1)[1].lstrip("\n")
body = (main_txt.rstrip() + "\n\n" + meth_txt.strip() + "\n\n## References and Notes\n\n" + refs + "\n\n" + cap_txt.strip()
        + "\n\n" + tbl_body + "\n")
open(os.path.join(SA, "manuscript_sa.md"), "w", encoding="utf-8").write(body)
def wc(s):
    s = re.sub(r"</?sup>", "", s); s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s); return len(s.split())
abstract = body.split("## Abstract")[1].split("## Introduction")[0]
main = body.split("## Introduction")[1].split("## Materials and Methods")[0]
methods = body.split("## Materials and Methods")[1].split("## References and Notes")[0]
rep = {"refs_cited": len(order), "refs_in_bib": len(BIB), "abstract_words": wc(abstract), "main_words_intro_to_limitations": wc(main), "methods_words": wc(methods),
       "new_refs": ["dulleck2006", "short2010"]}
json.dump(rep, open(os.path.join(SA, "build", "build_report_sa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(order, open(os.path.join(SA, "build", "reference_keys_sa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(rep)
uncited = [k for k in BIB if k not in order]; print("uncited refs:", uncited)
