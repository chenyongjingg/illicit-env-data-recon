# -*- coding: utf-8 -*-
"""EXP-27: validation-fold label contamination (exploratory, time-boxed optional experiment).

Protocol: 5-fold random CV out-of-fold predictions as in EXP-21 (KFold shuffle, random_state=draw; 200 trees; seed 7;
3 cities x 3 model classes x 30 draws; rate 10%, delta = 2 C). Here the contamination acts on the labels of the
VALIDATION fold (not the training folds): a set S of m cells is selected once per draw (directional: m vulnerable
cells; random: m random cells) and the labels of validation-fold cells in S are lowered by delta when the model is
evaluated. Training folds keep clean labels and the clean reference predictions are the same OOF predictions.

Reported per city x arm x draw:
  - apparent validation RMSE: on clean validation labels vs on contaminated validation labels, per model;
  - model selection: argmin RMSE among {rf, gbm, ridge} on clean vs contaminated validation labels; whether the
    selection changes and the regret in clean RMSE of the contaminated-selected model;
  - priority list: clean reference = model selected on clean validation fitted on clean labels; two counterfactuals
    for the final list after the labels of S are corrupted in the dataset: (i) selection fixed (clean-selected model
    refitted on corrupted labels) and (ii) selection + labels (contaminated-selected model refitted on corrupted
    labels). Dropout of vulnerable cells from the clean top decile, Jaccard and budget shift per Y10,000.
"""
import os, sys, json, time, zlib
import numpy as np, pandas as pd
from multiprocessing import Pool
from sklearn.model_selection import KFold
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EXP-1"))
from exp1_poisoning import load_city, make_model, zscore, FEATURES
TREES = 200; DRAWS = 30; RATE = 0.10; DELTA = 2.0; SEED = 7; K = 5
CITIES = ["nanjing", "beijing", "shanghai"]; MODELS = ["rf", "gbm", "ridge"]; ARMS = ["directional", "random"]

def task(city):
    df = load_city(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
    vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
    vs = zscore(pop) - zscore(df["ndvi"].to_numpy()); top_n = int(round(0.10 * n)); X = df[FEATURES].to_numpy()
    m = int(round(RATE * n)); sel_rows = []; rmse_rows = []
    for draw in range(DRAWS):
        fold = np.zeros(n, int)
        for i, (_, te) in enumerate(KFold(K, shuffle=True, random_state=draw).split(X)): fold[te] = i
        # clean OOF predictions per model (train on clean training folds, predict validation fold)
        pc = {k: np.zeros(n) for k in MODELS}
        for k in MODELS:
            for f in range(K):
                tr = fold != f; te = ~tr
                pc[k][te] = make_model(k, TREES, SEED).fit(X[tr], y[tr]).predict(X[te])
        for arm in ARMS:
            rng = np.random.default_rng(int(zlib.crc32(("%d|%s|%.4f|%d|%s_val" % (SEED, city, RATE, draw, arm)).encode()) & 0x7FFFFFFF))
            if arm == "directional":
                S = rng.choice(np.flatnonzero(vuln), size=min(m, int(vuln.sum())), replace=False)
            else:
                S = rng.choice(np.arange(n), size=min(m, n), replace=False)
            y_val_contam = y.copy(); y_val_contam[S] -= DELTA
            rmse_clean = {}; rmse_contam = {}
            for k in MODELS:
                rmse_clean[k] = float(np.sqrt(np.mean((pc[k] - y) ** 2)))
                rmse_contam[k] = float(np.sqrt(np.mean((pc[k] - y_val_contam) ** 2)))
                rmse_rows.append(dict(city=city, arm=arm, draw=draw, model=k, rmse_clean=round(rmse_clean[k], 4), rmse_valcontam=round(rmse_contam[k], 4)))
            mc = min(MODELS, key=lambda k: rmse_clean[k]); mv = min(MODELS, key=lambda k: rmse_contam[k])
            # final lists: clean reference (mc on clean labels) and the two counterfactuals after the labels of S are corrupted
            pred_ref = make_model(mc, TREES, SEED).fit(X, y).predict(X)
            top_ref = np.zeros(n, bool); top_ref[np.argsort(-pred_ref)[:top_n]] = True
            clean_budget = float(pop[top_ref & vuln].sum() / max(pop[top_ref].sum(), 1e-9))
            row = dict(city=city, arm=arm, draw=draw, n=n, n_poisoned=int(len(S)), model_clean=mc, model_contam=mv, sel_changed=bool(mc != mv),
                       regret_clean_rmse=round(rmse_clean[mv] - rmse_clean[mc], 4),
                       delta_rmse_mean=round(float(np.mean([rmse_contam[k] - rmse_clean[k] for k in MODELS])), 4),
                       delta_rmse_min=round(float(min(rmse_contam[k] - rmse_clean[k] for k in MODELS)), 4))
            for tag, kind in (("label", mc), ("full", mv)):
                pred_c = make_model(kind, TREES, SEED).fit(X, y_val_contam).predict(X)
                top = np.zeros(n, bool); top[np.argsort(-pred_c)[:top_n]] = True
                dropped = vuln & top_ref & ~top
                row["dropout_%s_pct" % tag] = round(100.0 * dropped.sum() / max((vuln & top_ref).sum(), 1), 3)
                row["jaccard_%s" % tag] = round(float(np.logical_and(top, top_ref).sum() / max(np.logical_or(top, top_ref).sum(), 1)), 4)
                row["budget_shift_%s_per_10k" % tag] = round(10000.0 * (clean_budget - float(pop[top & vuln].sum() / max(pop[top].sum(), 1e-9))), 2)
                row["popdrop_%s_per_100k" % tag] = round(100000.0 * float(pop[dropped].sum()) / max(pop.sum(), 1e-9), 2)
            sel_rows.append(row)
    return sel_rows, rmse_rows

def main():
    t0 = time.time(); RES = os.path.join(HERE, "results"); os.makedirs(RES, exist_ok=True)
    sel = []; rms = []
    with Pool(3) as p:
        for s, r in p.imap_unordered(task, CITIES): sel.extend(s); rms.extend(r); print("done city elapsed %.0fs" % (time.time() - t0), flush=True)
    s = pd.DataFrame(sel).sort_values(["city", "arm", "draw"]).reset_index(drop=True); r = pd.DataFrame(rms).sort_values(["city", "arm", "draw", "model"]).reset_index(drop=True)
    s.to_csv(os.path.join(RES, "selection_and_list.csv"), index=False, lineterminator="\n"); r.to_csv(os.path.join(RES, "rmse_by_model.csv"), index=False, lineterminator="\n")
    json.dump({"cities": CITIES, "models": MODELS, "arms": ARMS, "rate_pct": 100 * RATE, "delta": DELTA, "draws": DRAWS, "trees": TREES, "folds": K, "seed": SEED,
               "contamination": "validation-fold labels only (training folds and clean reference predictions unchanged)",
               "seed_scheme": "crc32('%d|city|%.4f|draw|arm_val')", "elapsed_s": round(time.time() - t0, 1), "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z")},
              open(os.path.join(RES, "run_metadata.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", len(s), "selection rows,", len(r), "rmse rows; elapsed", round(time.time() - t0, 1))

if __name__ == "__main__":
    main()
