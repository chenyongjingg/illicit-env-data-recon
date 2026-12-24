# -*- coding: utf-8 -*-
"""Round 4 Phase 5: main display items reduced to 5 figures + Table 1; two figures moved to Extended Data (ED Fig. 3-4)."""
import io, os, re, shutil
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"

# 1. figure script output names
p = ROOT + r"\pipeline\ns_figures_exp.py"
s = io.open(p, encoding="utf-8").read()
for a, b in (('"Fig4_exp2_misallocation"', '"ED_Fig3_allocation_misallocation"'), ('"Fig5_detection"', '"Fig4_detection"'),
             ('"Fig6_targeting_geometry"', '"ED_Fig4_targeting_geometry"'), ('"Fig7_cost_recovery"', '"Fig5_cost_recovery"')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 2. template: text references
p = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(p, encoding="utf-8").read()
R = [
 ("(EXP-22; Fig. 6)", "(EXP-22; Extended Data Fig. 4)"),
 ("(EXP-23; Fig. 4; Extended Data Table 19)", "(EXP-23; Extended Data Fig. 3; Extended Data Table 19)"),
 ("(Fig. 5; Extended Data Table 14)", "(Fig. 4; Extended Data Table 14)"),
 ("(Fig. 7; Extended Data Table 15)", "(Fig. 5; Extended Data Table 15)"),
 ("(Fig. 7). (3) Sanctions", "(Fig. 5). (3) Sanctions"),
]
for a, b in R:
    n = s.count(a); assert n >= 1, a; s = s.replace(a, b)

# 3. legends: parse existing 7 blocks and rebuild
head, rest = s.split("## Figure legends", 1)
legs, tail = rest.split("## Table 1", 1)
blocks = re.findall(r"!\[Fig\. (\d)\]\(figures/([^)]+)\)\n\n(\*\*Fig\. \d \| [^\n]+)", legs)
assert len(blocks) == 7, len(blocks)
B = {int(n): (img, txt) for n, img, txt in blocks}
def fmt(img_label, path, txt):
    return "![%s](figures/%s)\n\n%s" % (img_label, path, txt)
new = []
new.append(fmt("Fig. 1", B[1][0], B[1][1]))
new.append(fmt("Fig. 2", B[2][0], B[2][1]))
new.append(fmt("Fig. 3", B[3][0], B[3][1]))
new.append(fmt("Fig. 4", "Fig4_detection.png", B[5][1].replace("**Fig. 5 |", "**Fig. 4 |", 1)))
new.append(fmt("Fig. 5", "Fig5_cost_recovery.png", B[7][1].replace("**Fig. 7 |", "**Fig. 5 |", 1)))
new.append(fmt("Extended Data Fig. 3", "ED_Fig3_allocation_misallocation.png", B[4][1].replace("**Fig. 4 |", "**Extended Data Fig. 3 |", 1)))
new.append(fmt("Extended Data Fig. 4", "ED_Fig4_targeting_geometry.png", B[6][1].replace("**Fig. 6 |", "**Extended Data Fig. 4 |", 1)))
s = head + "## Figure legends\n\n" + "\n\n".join(new) + "\n\n## Table 1" + tail
io.open(p, "w", encoding="utf-8", newline="\n").write(s)

# 4. builder footer
p = ROOT + r"\pipeline\manuscript_ns_build.py"
s = io.open(p, encoding="utf-8").read()
a = "Extended Data Figs. 1–2 and Extended Data Tables 1–21 are provided as separate files"
b = "Extended Data Figs. 1–4 and Extended Data Tables 1–22 are provided as separate files"
assert s.count(a) == 1; io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(a, b))
print("p5 figs patched")
