# -*- coding: utf-8 -*-
"""EXP-26 summary: out-of-fold dose-matched controls (nonvuln, randsign) vs the EXP-21 out-of-fold directional arm."""
import os, json
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
RES = os.path.join(HERE, "results")
d26 = pd.read_csv(os.path.join(RES, "draws.csv"))
d21 = pd.read_csv(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv"))
d21 = d21[d21.rate_pct == 10.0].copy()
dir21 = d21[d21.arm == "directional"][["city", "model", "draw", "dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k", "jaccard", "spearman_rho"]]
dir21 = dir21.rename(columns={c: c + "_dir" for c in dir21.columns if c not in ("city", "model", "draw")})
rnd21 = d21[d21.arm == "random"][["city", "model", "draw", "dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"]].rename(columns={"dropout_pct": "dropout_pct_rnd", "budget_shift_per_10k": "budget_shift_per_10k_rnd", "vuln_pop_dropped_per_100k": "vuln_pop_dropped_per_100k_rnd"})
KEY = {"dropout_pct": "dropout", "budget_shift_per_10k": "budget", "vuln_pop_dropped_per_100k": "popdrop"}

def boot_ci(v, n_boot=2000, seed=5):
    v = np.asarray(v, float); rng = np.random.default_rng(seed)
    bs = v[rng.integers(0, len(v), size=(n_boot, len(v)))].mean(axis=1)
    return float(v.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))

head = {"protocol": "out-of-fold 5-fold random CV, 200 trees, rate 10%, delta 2 C, 30 draws; directional arm = EXP-21 (identical folds/seed); controls = EXP-26 (EXP-22 seed key)", "rate10": {}}
for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
    K = KEY[metric]
    for arm in ("nonvuln", "randsign"):
        sub = d26[d26.arm == arm]
        head["rate10"].setdefault(arm, {})[K] = round(float(sub[metric].groupby([sub.city, sub.model]).mean().mean()), 2)
    head["rate10"].setdefault("directional", {})[K] = round(float(dir21[metric + "_dir"].groupby([dir21.city, dir21.model]).mean().mean()), 2)
    head["rate10"].setdefault("random", {})[K] = round(float(rnd21[metric + "_rnd"].groupby([rnd21.city, rnd21.model]).mean().mean()), 2)

# paired contrasts: per (city, model) mean over draws, then mean + bootstrap CI over the 9 configurations
cont = []
for arm in ("nonvuln", "randsign"):
    a = d26[d26.arm == arm].merge(dir21, on=["city", "model", "draw"])
    for metric, dircol in (("dropout_pct", "dropout_pct_dir"), ("budget_shift_per_10k", "budget_shift_per_10k_dir"), ("vuln_pop_dropped_per_100k", "vuln_pop_dropped_per_100k_dir")):
        a["diff"] = a[dircol] - a[metric]
        cd = a.groupby(["city", "model"])["diff"].mean()
        m, lo, hi = boot_ci(cd.to_numpy())
        cont.append(dict(control=arm, metric=metric, contrast=round(m, 3), ci_lo=round(lo, 3), ci_hi=round(hi, 3), n_pos=int((cd > 0).sum()), n_configs=int(len(cd))))
c = pd.DataFrame(cont); c.to_csv(os.path.join(RES, "contrasts.csv"), index=False)
for arm in ("nonvuln", "randsign"):
    for metric in ("dropout_pct", "budget_shift_per_10k", "vuln_pop_dropped_per_100k"):
        r = c[(c.control == arm) & (c.metric == metric)].iloc[0]
        head["rate10"].setdefault("contrasts_dir_minus_" + arm, {})[("dropout" if metric == "dropout_pct" else ("budget" if metric == "budget_shift_per_10k" else "popdrop"))] = dict(mean=float(r.contrast), ci_lo=float(r.ci_lo), ci_hi=float(r.ci_hi), n_pos=int(r.n_pos), n_configs=int(r.n_configs))
# per city-model means table
tab = []
for arm in ("directional", "nonvuln", "randsign", "random"):
    if arm == "directional":
        g = d21[d21.arm == "directional"]
    elif arm == "random":
        g = d21[d21.arm == "random"]
    else:
        g = d26[d26.arm == arm]
    for (city, model), gg in g.groupby(["city", "model"]):
        tab.append(dict(arm=arm, city=city, model=model, dropout_mean=round(float(gg["dropout_pct"].mean()), 2), budget_mean=round(float(gg["budget_shift_per_10k"].mean()), 1)))
pd.DataFrame(tab).to_csv(os.path.join(RES, "by_config.csv"), index=False)
head["created_at"] = pd.Timestamp.now(tz="Asia/Shanghai").isoformat(timespec="seconds")
json.dump(head, open(os.path.join(RES, "headline.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(head["rate10"], ensure_ascii=False)[:900]); print(c.to_string(index=False))
