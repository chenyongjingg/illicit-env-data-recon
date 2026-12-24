# -*- coding: utf-8 -*-
"""Round 6 copy-editing, pass C: move the adjacent-configurations scope sentence from Results to Methods; final tightening
to reach the 10-15% compression target for the main text (Introduction/Results/Discussion)."""
import io
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
P = ROOT + r"\manuscript_ns\manuscript_ns_template.md"
s = io.open(P, encoding="utf-8").read()
def sub(old, new):
    global s
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)

# (1) move scope sentence to Methods
sub(" Adjacent configurations (location and geospatial data; unauthorised acquisition or export of environmental and meteorological data) are not treated as compliance-market prices (Extended Data Table 4).", "")
M = ROOT + r"\manuscript_ns\methods_template.md"; ms = io.open(M, encoding="utf-8").read()
a = "plus 13 new expansion cases from official releases; Chinese cases therefore total 40."
b = ("plus 13 new expansion cases from official releases; Chinese cases therefore total 40. Adjacent configurations (location and geospatial data; "
     "unauthorised acquisition or export of environmental and meteorological data) are not treated as compliance-market prices (Extended Data Table 4).")
if "Adjacent configurations (location and geospatial data" not in ms:
    assert ms.count(a) == 1; ms = ms.replace(a, b); io.open(M, "w", encoding="utf-8", newline="\n").write(ms)

# (2) tightening
sub("The proceeds layer is lower and more dispersed. Xi'an reported", "Xi'an reported")
sub("the 2025 annual average {{nbs2025}}", "the 2025 average {{nbs2025}}")
sub("Further releases add four cases without a transaction amount—", "Further releases add four cases without an amount—")
sub("had previously been penalised for data falsification (RED-CRT-002", "had been penalised for data falsification (RED-CRT-002")
sub("**Sensitivity to design, spatial dependence, geometry, shift size, targeting and allocation rules.**", "**Sensitivity to design, spatial dependence, geometry, shift size and allocation rules.**")
sub("(21 of 21 model–city contrasts positive; Extended Data Table 9)", "(21 of 21 contrasts positive; Extended Data Table 9)")
sub("reproduced the Nanjing cell-level pattern (Extended Data Tables 22 and 23).", "reproduced the Nanjing pattern (Extended Data Tables 22 and 23).")
sub("so the magnitude is setting-dependent (Fig. 3; Extended Data Table 16)", "so magnitude is setting-dependent (Fig. 3; Extended Data Table 16)")
sub("Under a population-weighted budget share, directional contamination", "Under a population-weighted share, directional contamination")
sub("Audit re-measurement is precise but low-yield at random locations:", "Audit re-measurement is precise but low-yield at random:")
sub("The coded corpus contains no canopy-inventory or population-grid record,", "The corpus contains no canopy-inventory or population-grid record,")
sub("The records meet the four scope conditions of our framework: value", "The records meet all four scope conditions: value")
sub("no falsified compliance record was observed entering a planning model in our corpus, and our perturbations act on land-surface-temperature labels, not monitoring reports.",
    "no falsified compliance record was observed entering a planning model in our corpus, and perturbations act on land-surface-temperature labels, not monitoring reports.")
sub("coordinate removal, a spatial-error model, clustered poisoning and a shift–rate sweep; it scales with the dose delivered, and at matched dose the systematic direction roughly doubles the harm",
    "coordinate removal, spatial error, clustered poisoning and a shift–rate sweep; it scales with the dose delivered, and at matched dose the systematic direction roughly doubles the harm")
sub("shows the same direction in every documented case outside China—towards pass or under-reporting—though the mechanisms differ:",
    "shows the same direction outside China—towards pass or under-reporting—though mechanisms differ:")
sub("they support only the narrower claim that insider or verifier falsification of compliance records is not unique to one jurisdiction.",
    "they support only the narrower claim that insider or verifier falsification is not unique to one jurisdiction.")
sub("(1) Verification as a condition of use: re-measure boundary labels before they enter allocation models, with risk scores combining residual, uncertainty and spatial signals and retrained as geometry changes.",
    "(1) Verification as a condition of use: re-measure boundary labels before allocation, with risk scores combining residual, uncertainty and spatial signals, retrained as geometry changes.")
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("pass C applied")
