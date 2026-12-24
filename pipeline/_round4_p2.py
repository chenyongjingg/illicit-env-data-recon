# -*- coding: utf-8 -*-
"""Round 4 Phase 2 edits: compress coding narrative; interpretive-only, exploratory."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"

# ---- Methods ----
p = ROOT + r"\manuscript_ns\methods_template.md"
L = io.open(p, encoding="utf-8").read().split("\n")
n_ok = 0
for i, l in enumerate(L):
    if l.startswith("Forty base records were assembled as verbatim evidence packets"):
        L[i] = ("Forty base records were assembled as verbatim evidence packets (`data/records_src/RED-*.txt`). Language-model coders in separate contexts coded the interpretive fields only (transaction role, chain tier, actor type and four mechanism scores; two coding passes and blind arbitration), using a full codebook (`coders/codebook_A.md`), a paraphrased codebook (`coders/codebook_B.md`), a decision-ordered revision (`coders/codebook_B2.md`) and a blind arbitration codebook (`coders/codebook_C.md`). These interpretive fields are exploratory and are not used as evidence in the main results; their cross-prompt-variant agreement is reported in Extended Data Table 13 and their tabulation in Extended Data Table 21. The source-verbatim fields on which the main results rest are anchored directly to quoted snapshot spans (next paragraph)."); n_ok += 1
    if l.startswith("Coders A, B, B2 and D independently coded all 40 base records"):
        L[i] = ("Four prompt variants (A, B, B2 and D; same model family, separate contexts) coded all 40 base records. Fleiss' κ across the four raters was 0.93 for asset type, 0.79 for evidence of an environmental link and 0.88 for cross-validation status, and 0.31–0.62 for the other seven fields (role, chain tier, actor type and four mechanism scores); the full table is Extended Data Table 13. A cross-family comparison was not possible without external API access and is recorded as a limitation.")
        n_ok += 1
assert n_ok == 2, n_ok
s = "\n".join(L)
a = "deposited at Zenodo [TODO: DOI]. Raw third-party web pages are not redistributed;"
b = "deposited at Zenodo [TODO: DOI]; a frozen human double-coding protocol for the interpretive fields is included there for future validation. Raw third-party web pages are not redistributed;"
assert s.count(a) == 1; s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# ---- Main template ----
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 ("Dispersed provenance: testing, operations and consulting firms, subcontractors and internally divided roles produce the record (Fig. 2); structural counts are exploratory because role and chain tier failed the reliability gate.",
  "Dispersed provenance: testing, operations and consulting firms, subcontractors and internally divided roles produce the record (Fig. 2)."),
 ("The four mechanisms also find expression (division of labour, learning through repeat offending, demand, institutional lag), though cross-codebook agreement on mechanism scores was low (Fleiss κ 0.31–0.54), so these labels are exploratory {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}.",
  "Interpretive fields (transaction role, chain tier, actor type and the four mechanism scores, read as division of labour, learning through repeat offending, demand and institutional lag) are exploratory and are not used as evidence in the main results {{xian2017,shaanxi2025,spc2026interp,statecouncil820}}."),
 ("(b) Coding used language-model coders without human coders. Four prompt variants gave Fleiss' κ of 0.93 (asset type), 0.79 (environmental link) and 0.88 (cross-validation status), against 0.31–0.62 for the other seven fields (mean 0.60); disagreements were arbitrated blind, two record-fields remained disputed, and the human double-coding protocol is prepared but not executed. Cross-model-family replication was not possible without external API access.",
  "(b) Coding was performed by language-model coders without human coders. The fields used in the main results are source-verbatim—record identifiers, source type, URL, amounts, quantities, dates, penalties and documented conduct—and each reported case number is anchored to the quoted span of its stored snapshot (Methods); the interpretive fields (transaction role, chain tier, actor type and mechanism scores) are exploratory and are not used as evidence in the main results. Cross-model-family replication was not possible without external API access."),
 ("Role and tier labels are LLM-coded and exploratory (Methods).", "Role and tier labels are interpretive and exploratory (Methods)."),
]
for old, new in R:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("phase2 edits applied")
