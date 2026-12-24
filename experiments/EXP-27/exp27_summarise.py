# -*- coding: utf-8 -*-
"""EXP-27 summary: validation-fold contamination -> apparent RMSE, model-selection change, priority-list effect."""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, "results")
s = pd.read_csv(os.path.join(RES, "selection_and_list.csv")); r = pd.read_csv(os.path.join(RES, "rmse_by_model.csv"))
def boot(v, n_boot=2000, seed=5):
    v = np.asarray(v, float); rng = np.random.default_rng(seed)
    bs = v[rng.integers(0, len(v), size=(n_boot, len(v)))].mean(axis=1)
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
rc = r[r.model == "rf"].set_index(["city", "arm", "draw"])["rmse_clean"]  # placeholder to get clean RMSE level per unit below
head = {"rate10": {}}
rows = []
for arm, g in s.groupby("arm"):
    rg = r[r.arm == arm]
    clean_level = float(rg[rg.model == "rf"]["rmse_clean"].mean())
    d = dict(n_units=int(len(g)), rmse_clean_rf=round(clean_level, 3), delta_rmse_mean=round(float(g["delta_rmse_mean"].mean()), 4),
             delta_rmse_min=round(float(g["delta_rmse_min"].mean()), 4), sel_changed_frac=round(float(g["sel_changed"].mean()), 3),
             regret_clean_rmse=round(float(g["regret_clean_rmse"].mean()), 4))
    for tag in ("label", "full"):
        m, lo, hi = boot(g["dropout_%s_pct" % tag].to_numpy()); d["dropout_%s_pct" % tag] = round(m, 2); d["dropout_%s_ci" % tag] = [round(lo, 2), round(hi, 2)]
        d["jaccard_%s" % tag] = round(float(g["jaccard_%s" % tag].mean()), 4)
        b, blo, bhi = boot(g["budget_shift_%s_per_10k" % tag].to_numpy()); d["budget_%s_per_10k" % tag] = round(b, 1); d["budget_%s_ci" % tag] = [round(blo, 1), round(bhi, 1)]
        d["popdrop_%s_per_100k" % tag] = round(float(g["popdrop_%s_per_100k" % tag].mean()), 1)
    head["rate10"][arm] = d
    for city, gg in g.groupby("city"):
        rows.append(dict(arm=arm, city=city, n=len(gg), sel_changed_frac=round(float(gg["sel_changed"].mean()), 3), regret_clean_rmse=round(float(gg["regret_clean_rmse"].mean()), 4),
                         delta_rmse_mean=round(float(gg["delta_rmse_mean"].mean()), 4), dropout_label_pct=round(float(gg["dropout_label_pct"].mean()), 2),
                         dropout_full_pct=round(float(gg["dropout_full_pct"].mean()), 2), budget_full_per_10k=round(float(gg["budget_shift_full_per_10k"].mean()), 1)))
pd.DataFrame(rows).to_csv(os.path.join(RES, "summary.csv"), index=False)
sel_counts = s.groupby(["arm", "model_clean"]).size().to_dict()
head["model_clean_counts"] = {"%s|%s" % k: int(v) for k, v in sel_counts.items()}
contam_sel = s.groupby(["arm", "model_contam"]).size().to_dict()
head["model_contam_counts"] = {"%s|%s" % k: int(v) for k, v in contam_sel.items()}
head["created_at"] = pd.Timestamp.now(tz="Asia/Shanghai").isoformat(timespec="seconds")
json.dump(head, open(os.path.join(RES, "headline.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(head, ensure_ascii=False, indent=1)[:1600])
