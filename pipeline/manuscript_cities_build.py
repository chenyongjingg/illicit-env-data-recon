# -*- coding: utf-8 -*-
"""Build the Nature Cities manuscript (branch nature-cities) from templates + values + verified bibliography.

Values: existing placeholder values are read from manuscript_ns/build/build_report.json (the frozen NC build);
new values (nc_*) are computed from the Round-7 experiment outputs. Citations: the reference strings are taken from
the frozen manuscript's reference list (keyed by manuscript_ns/build/reference_keys.json) and renumbered in order of
first appearance in the new text (main -> Methods -> Supplementary Methods).
Outputs: manuscript_cities/manuscript_cities.md, manuscript_cities/build/build_report_cities.json,
         manuscript_cities/build/reference_keys_cities.json
"""
import os, re, json
import numpy as np, pandas as pd
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
NS = os.path.join(ROOT, "manuscript_ns"); CITIES = os.path.join(ROOT, "manuscript_cities"); EXP = os.path.join(ROOT, "experiments")

# ---- bibliography: key -> reference string, from the frozen manuscript ----
keys = json.load(open(os.path.join(NS, "build", "reference_keys.json"), encoding="utf-8"))
frozen = open(os.path.join(NS, "manuscript_ns.md"), encoding="utf-8").read()
refsec = frozen.split("## References")[1].split("## Figure legends")[0] if "## Figure legends" in frozen.split("## References")[1] else frozen.split("## References")[1]
lines = [l.strip() for l in refsec.split("\n") if re.match(r"^\d+\.\s", l.strip())]
refs_frozen = [re.sub(r"^\d+\.\s", "", l) for l in lines]
assert len(refs_frozen) == len(keys), (len(refs_frozen), len(keys))
BIB = dict(zip(keys, refs_frozen))

V = dict(json.load(open(os.path.join(NS, "build", "build_report.json"), encoding="utf-8"))["values"])

# ---- new values from Round-7 outputs ----
def fmt_sci(x, nd=1):
    if x == 0: return "0"
    e = int(np.floor(np.log10(abs(x)))); m = x / 10 ** e
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return "%s%.*f × 10%s" % ("−" if m < 0 else "", nd, abs(m), str(e).translate(sup))
V["rbudget_abs"] = str(int(round(abs(float(V["rbudget10"])))))
# EXP-36 equity (kelvin)
e36 = os.path.join(EXP, "EXP-36", "results")
if os.path.exists(os.path.join(e36, "equity_k_overall.csv")):
    ov = pd.read_csv(os.path.join(e36, "equity_k_overall.csv")); am = ov[ov.scope == "all_models"].set_index("metric")
    V["nc_eq_gini_n"] = str(int(am.loc["gini", "n_chg_dir_neg"])); V["nc_eq_gini_below"] = str(int(am.loc["gini", "n_dir_below_rnd"]))
    V["nc_eq_gini_chg"] = fmt_sci(float(am.loc["gini", "chg_dir_median"])); V["nc_eq_theil_chg"] = fmt_sci(float(am.loc["theil", "chg_dir_median"]))
    qs = pd.read_csv(os.path.join(e36, "quintile_summary.csv"))
    q5d = float(qs[(qs.arm == "directional") & (qs.quintile == 5)]["dmean_mean"].iloc[0]); q5r = float(qs[(qs.arm == "random") & (qs.quintile == 5)]["dmean_mean"].iloc[0])
    V["nc_eq_q5_dir"] = ("−" if q5d < 0 else "") + "%.2f" % abs(q5d); V["nc_eq_q5_rnd"] = ("−" if q5r < 0 else "") + "%.2f" % abs(q5r)
    V["nc_eq_nq"] = str(int(len(pd.read_csv(os.path.join(e36, "quintile_city_model_dir.csv")))))
# EXP-29 MAUP (500 m vs 1 km on the five new cities; four cities with a non-degenerate clean list)
def fmt_signed(x): return ("−" if x < 0 else "") + "%.1f" % abs(x + 0.0)
r500 = os.path.join(EXP, "EXP-29", "results_500m", "mo_draws.csv")
if os.path.exists(r500):
    d5 = pd.read_csv(r500); d5 = d5[(d5.rule == "single_lst") & d5.arm.isin(["directional", "random"])]
    p5 = d5.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); p5["diff"] = p5["directional"] - p5["random"]
    city5 = p5.groupby(["city", "model"])["diff"].mean().groupby("city").mean()
    o1 = pd.concat([pd.read_csv(os.path.join(EXP, "EXP-21", "results", "draws.csv")), pd.read_csv(os.path.join(EXP, "EXP-28", "results", "oof_draws.csv"))]); o1 = o1[o1.rate_pct == 10.0]
    p1 = o1.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index(); p1["diff"] = p1["directional"] - p1["random"]
    city1 = p1.groupby(["city", "model"])["diff"].mean().groupby("city").mean()
    nd = city5.drop("athens"); n1 = city1.loc[nd.index]
    def fx(v): return ("%.1f" % v).replace("-", "−")
    V["nc_maup"] = ("Rebuilding the five new cities at 500 m from the same scenes and inclusion rules, the four cities with a non-degenerate clean list give out-of-fold contrasts of %s (Berlin), %s (Delhi), %s (Phoenix) and %s (Singapore) percentage points against %s, %s, %s and %s at 1 km (medians %s and %s; Extended Data Table 29): the direction is unchanged, magnitudes are similar or larger, and Athens stays degenerate (at 500 m the random-forest clean top again contains no vulnerable cell and the ridge clean top about one, removed under directional contamination)."
                    % (fx(nd["berlin"]), fx(nd["delhi"]), fx(nd["phoenix"]), fx(nd["singapore"]), fx(n1["berlin"]), fx(n1["delhi"]), fx(n1["phoenix"]), fx(n1["singapore"]), fx(nd.median()), fx(n1.median())))
    V["_maup_detail"] = {"city_1km": {k: round(float(v), 2) for k, v in city1.items()}, "city_500m": {k: round(float(v), 2) for k, v in city5.items()}}
else:
    V["nc_maup"] = "[500 m MAUP results pending]"

# ---- render ----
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
        if raw in V: return str(V[raw])
        raise KeyError("unknown placeholder " + raw)
    return re.sub(r"\{\{([^{}]+)\}\}", repl, text)

order = []
main_txt = render(os.path.join(CITIES, "manuscript_cities_template.md"), order)
meth_txt, order = render(os.path.join(CITIES, "methods_cities_template.md"), order), order
supp_txt = ""
supp_path = os.path.join(CITIES, "supplementary_methods_template.md")
if os.path.exists(supp_path):
    supp_txt = render(supp_path, order)
    open(os.path.join(CITIES, "supplementary_methods.md"), "w", encoding="utf-8").write(supp_txt + "\n")
refs = "\n".join("%d. %s" % (i, BIB[k]) for i, k in enumerate(order, 1))
main_txt = main_txt.replace("{{REFS}}", refs)
body = main_txt + "\n\n" + meth_txt
body += "\n\n## Extended Data\n\nExtended Data Figs. 1–4 and Extended Data Tables 1–27 are carried over from the companion Nature Communications version (`manuscript_ns/extended_data/`); Extended Data Tables 28–33 are provided in `manuscript_cities/extended_data/`.\n"
open(os.path.join(CITIES, "manuscript_cities.md"), "w", encoding="utf-8").write(body)

def wc(s):
    s = re.sub(r"</?sup>", "", s); s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    return len(s.split())
abstract = body.split("## Abstract")[1].split("## Introduction")[0]
main = body.split("## Introduction")[1].split("## References")[0]
methods = body.split("## Methods")[1].split("## References")[0] if "## References" in body.split("## Methods")[1] else body.split("## Methods")[1]
if "## Supplementary" in methods: methods = methods.split("## Supplementary")[0]
rep = {"refs": len(order), "abstract_words": wc(abstract), "main_words": wc(main), "methods_words": wc(methods), "nc_values": {k: V[k] for k in V if k.startswith("nc_") or k.startswith("_maup")}}
json.dump(rep, open(os.path.join(CITIES, "build", "build_report_cities.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(order, open(os.path.join(CITIES, "build", "reference_keys_cities.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("refs cited:", len(order), "| abstract words:", wc(abstract), "| main words (Intro-Limitations):", wc(main), "| methods words:", wc(methods))
print("nc keys:", sorted([k for k in V if k.startswith("nc_")]))
print("maup keys ok:", "nc_maup" in V)
