# -*- coding: utf-8 -*-
"""One-command rebuild of all derived tables, statistics, experiments and figures from stored snapshots.

Usage:  python run_all.py [--jobs 8] [--force-heavy]
Heavy experiments (EXP-1, EXP-6, EXP-7, EXP-8+residual AUC, EXP-9, EXP-10) are reused when their result files exist;
pass --force-heavy to rerun them (about 45-60 minutes on 8 workers). All seeds are deterministic
(zlib.crc32 of a canonical key), so a forced rerun reproduces the same outputs.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); PY = sys.executable
JOBS = "8"; FORCE = "--force-heavy" in sys.argv
for i, a in enumerate(sys.argv):
    if a == "--jobs" and i + 1 < len(sys.argv): JOBS = sys.argv[i + 1]
def run(rel, args=None, optional=False):
    cmd = [PY, os.path.join(ROOT, rel)] + (args or [])
    print("\n>>>", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, cwd=ROOT)
    if r.returncode != 0:
        if optional: print("  (optional step failed, continuing)"); return
        raise SystemExit("FAILED: " + rel)
def heavy(rel, args, out_rel):
    if (not FORCE) and os.path.exists(os.path.join(ROOT, out_rel)):
        print("\n[reuse] %s (output exists: %s; use --force-heavy to rerun)" % (rel, out_rel), flush=True); return
    run(rel, args)
steps = [
 ("pipeline/compliance_engine.py", ["audit"]),
 ("pipeline/screener.py", []),
 ("pipeline/reliability.py", []),
 ("pipeline/finalize.py", []),
 ("pipeline/sensitivity.py", []),
 ("pipeline/prices.py", []),
 ("pipeline/figures.py", []),
 ("pipeline/make_report.py", []),
 ("pipeline/final_status.py", []),
 ("pipeline/price_layers.py", []),
 ("pipeline/manuscript_data.py", []),
 ("pipeline/make_analysis_notes.py", []),
 ("pipeline/fig_prisma.py", []),
 ("experiments/EXP-4/exp4_expansion.py", []),
 ("experiments/EXP-12/exp12_robustness.py", []),
]
for rel, args in steps: run(rel, args)
heavy("experiments/EXP-1/exp1_poisoning.py",
      ["--cities","nanjing","beijing","shanghai","--models","rf","gbm","ridge","--rates","0.01","0.05","0.10","0.20","--arms","directional","random","threshold","--draws","30","--jobs",JOBS,"--out","experiments/EXP-1/results/draws.csv"],
      "experiments/EXP-1/results/draws.csv")
if FORCE or not os.path.exists(os.path.join(ROOT, "experiments/EXP-1/results/headline.json")):
    run("experiments/EXP-1/summarise_exp1.py", [])
if FORCE or not os.path.exists(os.path.join(ROOT, "experiments/EXP-2/results/exp2_headline.json")):
    run("experiments/EXP-2/exp2_misallocation.py", [])
heavy("experiments/EXP-7/exp7_sensitivity.py", ["--trees","150","--jobs",JOBS,"--out","experiments/EXP-7/results/draws.csv"], "experiments/EXP-7/results/draws.csv")
run("experiments/EXP-7/exp7_summarise.py", [])
heavy("experiments/EXP-6/exp6_spatial.py", [], "experiments/EXP-6/results/summary.csv")
run("experiments/EXP-6/exp6_summarise.py", [])
heavy("experiments/EXP-8/exp8_audit.py", [], "experiments/EXP-8/results/summary.csv")
heavy("experiments/EXP-8/residual_auc3.py", [], "experiments/EXP-8/results/residual_summary_3city.csv")
heavy("experiments/EXP-9/exp9_targeting.py", [], "experiments/EXP-9/results/summary.csv")
heavy("experiments/EXP-10/exp10_rules.py", [], "experiments/EXP-10/results/summary.csv")
# --- Round 3 (clustering, dose, decomposition, cost-recovery, second snapshot, OOF primary) ---
heavy("experiments/EXP-14/exp14_clustered.py", ["--jobs", JOBS], "experiments/EXP-14/results/clustered_draws.csv")
run("experiments/EXP-14/exp14_summarise.py", [])
heavy("experiments/EXP-14/exp14_detection.py", ["--jobs", JOBS], "experiments/EXP-14/results/detection_draws.csv")
run("experiments/EXP-15/exp15_costbenefit.py", [])
run("experiments/EXP-16/exp16_decomposition.py", [])
heavy("experiments/EXP-18/exp18_channels.py", [], "experiments/EXP-18/results/snapshot2.json")
run("experiments/EXP-18/exp18_summary.py", [])
run("experiments/EXP-21/exp21_oof_primary.py", ["--jobs", JOBS]) if (FORCE or not os.path.exists(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv"))) else print("\n[reuse] EXP-21 (output exists; use --force-heavy to rerun)", flush=True)
heavy("experiments/EXP-22/exp22_dose.py", ["--jobs", JOBS], "experiments/EXP-22/results/draws.csv")
run("experiments/EXP-22/exp22_summarise.py", [])
run("experiments/EXP-23/exp23_reconcile.py", ["--jobs", JOBS])
heavy("experiments/EXP-19/exp19_ensemble.py", [], "experiments/EXP-19/results/draws.csv")
heavy("experiments/EXP-24/exp24_landsat9.py", [], "experiments/EXP-24/results/cross_validation.csv")
heavy("experiments/EXP-25/exp25_blocks.py", ["--jobs", JOBS], "experiments/EXP-25/results/draws.csv")
run("experiments/EXP-25/exp25_summarise.py", [])
heavy("experiments/EXP-26/exp26_oof_dose.py", [], "experiments/EXP-26/results/draws.csv")
run("experiments/EXP-26/exp26_summarise.py", [])
heavy("experiments/EXP-27/exp27_valcontam.py", [], "experiments/EXP-27/results/selection_and_list.csv")
run("experiments/EXP-27/exp27_summarise.py", [])
for rel, args in [("pipeline/ns_figures.py", []), ("pipeline/ns_figures_exp.py", []), ("pipeline/fig_supply_network.py", []), ("pipeline/fig_prisma.py", []), ("pipeline/ns_extended_data.py", []),
                  ("pipeline/manuscript_ns_build.py", []), ("pipeline/reproduce_check.py", []), ("pipeline/traceability.py", []), ("pipeline/citation_audit.py", []), ("pipeline/numbering_audit.py", []), ("pipeline/make_submission_package_nc.py", [])]:
    run(rel, args)
print("\nALL DONE")

# --- Round 7 (Nature Cities build; branch nature-cities) ---
heavy("experiments/EXP-28/exp28_oof.py", ["--jobs", JOBS], "experiments/EXP-28/results/oof_draws.csv")
run("experiments/EXP-28/exp28_summarise.py", [])
heavy("experiments/EXP-28/exp28_sweep.py", ["--jobs", JOBS], "experiments/EXP-28/results/sweep_draws.csv")
run("experiments/EXP-28/exp28_sweep_summarise.py", [])
heavy("experiments/EXP-29/exp29_multiobjective.py", ["--jobs", JOBS], "experiments/EXP-29/results/mo_draws.csv")
run("experiments/EXP-29/exp29_summarise.py", [])
heavy("experiments/EXP-29/exp29_multiobjective.py", ["--cities","phoenix","delhi","singapore","athens","berlin","--models","rf","ridge","--cells-dir","experiments/EXP-29/cities500","--outdir","experiments/EXP-29/results_500m","--jobs",JOBS], "experiments/EXP-29/results_500m/mo_draws.csv")
heavy("experiments/EXP-30/exp30_budget.py", ["--jobs", JOBS], "experiments/EXP-30/results/allocation_summary.csv")
heavy("experiments/EXP-34/exp34_mapping.py", ["--jobs", JOBS], "experiments/EXP-34/results/mapping_draws.csv")
run("experiments/EXP-34/exp34_summarise.py", [])
heavy("experiments/EXP-35/exp35_repair.py", ["--jobs", JOBS], "experiments/EXP-35/results/repair_draws.csv")
run("experiments/EXP-35/exp35_summarise.py", [])
heavy("experiments/EXP-36/exp36_equity.py", ["--jobs", JOBS], "experiments/EXP-36/results/equity_k_draws.csv")
run("experiments/EXP-36/exp36_summarise.py", [])
run("experiments/EXP-30/exp30_exp35_link.py", [])
for rel, args in [("pipeline/manuscript_cities_build.py", []), ("pipeline/ncities_extended_data.py", []), ("pipeline/ncities_figures.py", []), ("pipeline/ncities_check.py", [])]:
    run(rel, args)

# --- Round 8 (Science Advances build; branch sa-revision) ---
for rel, args in [("experiments/EXP-28/exp28_threshold.py", []), ("experiments/EXP-38/exp38_legit_fee.py", []), ("experiments/EXP-39/exp39_evidence_audit.py", []), ("experiments/EXP-40/exp40_disclosure.py", []),
                  ("pipeline/sa_build.py", []), ("pipeline/sa_figures.py", []), ("pipeline/sa_supplementary.py", []), ("pipeline/sa_check.py", []), ("pipeline/make_sa_package.py", [])]:
    run(rel, args)
