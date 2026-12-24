# -*- coding: utf-8 -*-
"""EXPORT-25 summary: directional vs random contrast per variant; reproduction check of b5 against EXP-6 spatialcv."""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
RES = os.path.join(HERE, "results")
d = pd.read_csv(os.path.join(RES, "draws.csv"))

def boot_ci(v, n_boot=2000, seed=5):
    v = np.asarray(v, float); rng = np.random.default_rng(seed)
    bs = v[rng.integers(0, len(v), size=(n_boot, len(v)))].mean(axis=1)
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))

rows = []; head = {}
for (var, blk, buf), g in d.groupby(["variant", "block_km", "buffer_km"]):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        pv = g.pivot_table(index=["city", "model", "draw"], columns="arm", values=metric)
        dif = (pv["directional"] - pv["random"]).groupby(["city", "model"]).mean()
        m, lo, hi = boot_ci(dif.to_numpy())
        dm = float(pv["directional"].groupby(["city", "model"]).mean().mean()); rm = float(pv["random"].groupby(["city", "model"]).mean().mean())
        rows.append(dict(variant=var, block_km=blk, buffer_km=buf, metric=metric, dir_mean=round(dm, 3), rnd_mean=round(rm, 3),
                         contrast=round(m, 3), ci_lo=round(lo, 3), ci_hi=round(hi, 3), n_pos=int((dif > 0).sum()), n_configs=int(len(dif))))
        if metric == "dropout_pct":
            head.setdefault("variants", {})[var] = dict(block_km=float(blk), buffer_km=float(buf), dir_mean=round(dm, 2), rnd_mean=round(rm, 2),
                                                         contrast=round(m, 2), ci_lo=round(lo, 2), ci_hi=round(hi, 2),
                                                         n_pos=int((dif > 0).sum()), n_configs=int(len(dif)),
                                                         n_blocks_mean=float(g["n_blocks"].mean()), n_train_mean=float(g["n_train_mean"].mean()),
                                                         n_vuln_clean_mean=float(g[g.arm == "directional"]["clean_vuln_in_top"].mean()))
        if metric == "vuln_pop_dropped_per_100k":
            head.setdefault("popdrop", {})[var] = dict(dir_mean=round(dm, 1), rnd_mean=round(rm, 1), contrast=round(m, 1), n_pos=int((dif > 0).sum()))
summ = pd.DataFrame(rows); summ.to_csv(os.path.join(RES, "summary.csv"), index=False)
# reproduction check of b5 against EXP-6 spatialcv (identical protocol by construction)
try:
    e6 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-6/results/draws.csv"))
    e6 = e6[(e6.scheme == "spatialcv") & e6.model.isin(["rf", "gbm", "ridge"]) & e6.arm.isin(["directional", "random"])]
    b5 = d[d.variant == "b5"]
    mg = b5.merge(e6, on=["city", "model", "arm", "draw"], suffixes=("_25", "_6"))
    mad = float(np.max(np.abs(mg["dropout_pct_25"] - mg["dropout_pct_6"]))) if len(mg) else None
    head["b5_vs_exp6"] = dict(n_matched=int(len(mg)), max_abs_diff_dropout_pct=mad)
except Exception as e:
    head["b5_vs_exp6"] = dict(error=repr(e))
head["created_at"] = pd.Timestamp.now(tz="Asia/Shanghai").isoformat(timespec="seconds")
json.dump(head, open(os.path.join(RES, "headline.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(summ[summ.metric == "dropout_pct"].round(2).to_string(index=False))
print("b5 vs EXP-6:", head.get("b5_vs_exp6"))
