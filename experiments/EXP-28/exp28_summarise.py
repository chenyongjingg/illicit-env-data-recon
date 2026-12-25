# -*- coding: utf-8 -*-
"""EXP-28 summarise: cross-city out-of-fold contrasts at 10% contamination, city traits, descriptive moderation,
and random-effects pooling of the OOF configuration contrasts (DerSimonian-Laird, same estimator as EXP-16).

Inputs : experiments/EXP-21/results/draws.csv (nanjing, beijing, shanghai; EXP-21 protocol)
         experiments/EXP-28/results/oof_draws.csv (10 extra cities; same protocol)
         experiments/EXP-28/results/cities/*/cells.csv and city.json/provenance.json (traits, climate, scene)
Outputs: results/city_summary.csv, results/city_model_rate10.csv, results/traits_moderation.csv,
         results/oof_meta_pooled.csv, results/headline.json
"""
import os, sys, json
import numpy as np, pandas as pd
from scipy.stats import spearmanr, chi2, t as tdist
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
RES = os.path.join(HERE, "results")
ORIG = ["nanjing", "beijing", "shanghai"]; ARCH_EXTRA = ["hangzhou", "hefei", "wuhan", "xian", "zhengzhou"]; NEW = ["phoenix", "delhi", "singapore", "athens", "berlin"]
ARCH_CITIES = os.path.join(ROOT, "experiments", "_archive_sciencedb", "nanjing", "results", "cities")

def load_all():
    a = pd.read_csv(os.path.join(ROOT, "experiments/EXP-21/results/draws.csv")); a["set"] = np.where(a.city.isin(ORIG), "original_3", "other")
    b = pd.read_csv(os.path.join(RES, "oof_draws.csv")); b["set"] = np.where(b.city.isin(ARCH_EXTRA), "archived_cn_5", np.where(b.city.isin(NEW), "new_intl_5", "other"))
    d = pd.concat([a[a.city.isin(ORIG)], b[b.city.isin(ARCH_EXTRA + NEW)]], ignore_index=True)
    return d

def dl(effects, variances):
    effects = np.asarray(effects, float); variances = np.asarray(variances, float)
    w = 1 / variances; fe = (w * effects).sum() / w.sum()
    Q = (w * (effects - fe) ** 2).sum(); k = len(effects); df = k - 1
    C = w.sum() - (w ** 2).sum() / w.sum(); tau2 = max(0.0, (Q - df) / C) if C > 0 else 0.0
    ws = 1 / (variances + tau2); mu = (ws * effects).sum() / ws.sum(); se = np.sqrt(1 / ws.sum())
    ci = (mu - 1.96 * se, mu + 1.96 * se); tcrit = tdist.ppf(0.975, max(df, 1))
    pi = (mu - tcrit * np.sqrt(tau2 + se ** 2), mu + tcrit * np.sqrt(tau2 + se ** 2))
    I2 = max(0.0, (Q - df) / Q) * 100 if Q > 0 else 0.0
    return dict(k=int(k), pooled=float(mu), se=float(se), ci_lo=float(ci[0]), ci_hi=float(ci[1]), tau2=float(tau2), I2=float(I2),
                pi_lo=float(pi[0]), pi_hi=float(pi[1]), Q=float(Q), p_Q=float(1 - chi2.cdf(Q, df)))

def city_traits():
    rows = []
    for c in ORIG + ARCH_EXTRA + NEW:
        p_new = os.path.join(RES, "cities", c, "cells.csv"); p_arch = os.path.join(ARCH_CITIES, c, "cells.csv")
        cells = pd.read_csv(p_new if os.path.exists(p_new) else p_arch)
        n = len(cells); pop = cells["pop"].to_numpy(); vuln = (pop >= np.percentile(pop, 70)) & (cells["ndvi"] <= cells["ndvi"].quantile(0.5))
        meta = {}
        for p in (os.path.join(RES, "cities", c, "city.json"), os.path.join(ARCH_CITIES, c, "city.json")):
            if os.path.exists(p): meta = json.load(open(p, encoding="utf-8")); break
        prov = {}
        p = os.path.join(RES, "cities", c, "provenance.json")
        if os.path.exists(p): prov = json.load(open(p, encoding="utf-8"))
        koppen = meta.get("koppen") or {"nanjing": "Cfa", "beijing": "Dwa", "shanghai": "Cfa", "hangzhou": "Cfa", "hefei": "Cfa", "wuhan": "Cfa", "xian": "Cfa", "zhengzhou": "Cwa"}.get(c, "")
        rows.append(dict(city=c, set=("original_3" if c in ORIG else "archived_cn_5" if c in ARCH_EXTRA else "new_intl_5"),
                         country=meta.get("country", "China"), koppen=koppen, bbox=str(meta.get("bbox")),
                         n_cells=n, n_vuln=int(vuln.sum()), vuln_share=round(float(vuln.mean()), 4),
                         ndvi_mean=round(float(cells["ndvi"].mean()), 4), pop_mean_per_km2=round(float(pop.mean()), 1),
                         built_mean=round(float(cells["built_frac"].fillna(0).mean()), 4), lst_mean_c=round(float(cells["lst_c"].mean()), 2),
                         lst_sd_c=round(float(cells["lst_c"].std()), 2), lst_p90_c=round(float(cells["lst_c"].quantile(0.9)), 2),
                         scene=meta.get("scene", ""), scene_cloud_pct=meta.get("scene_cloud_pct"), scene_date=(meta.get("scene_datetime") or "")[:10],
                         utm_zone=meta.get("utm_zone"), fallback_used=bool(prov.get("fallback_used", False))))
    return pd.DataFrame(rows)

def main():
    d = load_all()
    # ---------- rate-10 config table ----------
    d10 = d[d.rate_pct == 10.0]
    d10 = d10.copy(); d10["n_dropped"] = d10["dropout_pct"] / 100.0 * d10["clean_vuln_in_top"]
    piv = d10.pivot_table(index=["city", "model", "draw"], columns="arm", values="dropout_pct").reset_index()
    piv["diff_dr"] = piv["directional"] - piv["random"]; piv["diff_dt"] = piv["directional"] - piv["threshold"]
    nd = d10.groupby(["city", "model", "arm"])["n_dropped"].mean().unstack().reset_index().rename(columns={"directional": "n_dropped_dir", "random": "n_dropped_rnd", "threshold": "n_dropped_thr"})
    cm = piv.groupby(["city", "model"]).agg(drop_dir=("directional", "mean"), drop_rnd=("random", "mean"), drop_thr=("threshold", "mean"),
                                              contrast_dr=("diff_dr", "mean"), contrast_dr_sd=("diff_dr", "std"), contrast_dr_se=("diff_dr", lambda x: x.std(ddof=1) / np.sqrt(len(x))),
                                              contrast_dt=("diff_dt", "mean"), n_draws=("diff_dr", "size")).reset_index().round(3)
    cv = d10.groupby(["city", "model"]).agg(n=("n", "first"), n_vuln=("n_vuln", "first"), clean_vuln_in_top=("clean_vuln_in_top", "first"),
                                             rho_clean=("rho_clean", "first")).reset_index()
    cv["clean_vuln_share_of_vuln"] = (cv.clean_vuln_in_top / cv.n_vuln.clip(lower=1)).round(4)
    cv["clean_vuln_share_of_top"] = (cv.clean_vuln_in_top / (0.10 * cv.n).round().clip(lower=1)).round(4)
    bs = d10[d10.arm == "directional"].groupby(["city", "model"])["budget_shift_per_10k"].mean().reset_index().rename(columns={"budget_shift_per_10k": "budget_shift_dir"})
    cv = cv.merge(bs, on=["city", "model"], how="left")
    cm = cm.merge(cv, on=["city", "model"], how="left"); cm = cm.merge(nd, on=["city", "model"], how="left")
    cm["share_all_vuln_dir"] = (cm["n_dropped_dir"] / cm["n_vuln"].clip(lower=1)).round(4); cm["share_all_vuln_rnd"] = (cm["n_dropped_rnd"] / cm["n_vuln"].clip(lower=1)).round(4)
    cm.to_csv(os.path.join(RES, "city_model_rate10.csv"), index=False, lineterminator="\n")
    cs = cm.groupby("city").agg(contrast_dr=("contrast_dr", "mean"), drop_dir=("drop_dir", "mean"), drop_rnd=("drop_rnd", "mean"), drop_thr=("drop_thr", "mean"),
                                contrast_dt=("contrast_dt", "mean"), n_models_pos=("contrast_dr", lambda x: int((x > 0).sum())), n_models=("contrast_dr", "size"),
                                n_cells=("n", "first"), n_vuln=("n_vuln", "first"), clean_vuln_in_top=("clean_vuln_in_top", "mean"),
                                clean_vuln_share_of_vuln=("clean_vuln_share_of_vuln", "mean"), rho_clean=("rho_clean", "mean"),
                                n_dropped_dir=("n_dropped_dir", "mean"), n_dropped_rnd=("n_dropped_rnd", "mean"),
                                share_all_vuln_dir=("share_all_vuln_dir", "mean"), share_all_vuln_rnd=("share_all_vuln_rnd", "mean")).reset_index()
    tr = city_traits().drop(columns=["n_cells", "n_vuln"]); cs = cs.merge(tr, on="city", how="left")
    cs["contrast_dr"] = cs["contrast_dr"].round(2); cs["clean_vuln_in_top"] = cs["clean_vuln_in_top"].round(1)
    cs = cs.sort_values("contrast_dr", ascending=False)
    cs.to_csv(os.path.join(RES, "city_summary.csv"), index=False, lineterminator="\n")

    # ---------- random-effects pooling of OOF config contrasts ----------
    meta_rows = []
    def pool(sub, label):
        e = sub.groupby(["city", "model"]).agg(mean=("diff_dr", "mean"), var=("diff_dr", "var"), cnt=("diff_dr", "count")).reset_index()
        degen = e["var"] <= 0.0   # configurations with no variance (Athens: the clean top decile contains no vulnerable cell)
        r = dl(e.loc[~degen, "mean"].to_numpy(), np.maximum((e.loc[~degen, "var"] / e.loc[~degen, "cnt"]).to_numpy(), 1e-6))
        r["scope"] = label; r["k_excluded_zero_variance"] = int(degen.sum()); return r
    meta_rows.append(pool(piv[piv.city.isin(ORIG)], "original_3_OOF_9configs"))
    meta_rows.append(pool(piv[piv.city.isin(NEW)], "new_intl_5_OOF_15configs"))
    meta_rows.append(pool(piv[piv.city.isin(ARCH_EXTRA)], "archived_cn_5_OOF_15configs"))
    meta_rows.append(pool(piv, "all_13_cities_OOF_39configs"))
    meta_df = pd.DataFrame(meta_rows).round(3); meta_df.to_csv(os.path.join(RES, "oof_meta_pooled.csv"), index=False, lineterminator="\n")

    # ---------- descriptive moderation (n = 13 cities; Spearman rank, descriptive only) ----------
    traits = ["n_cells", "vuln_share", "ndvi_mean", "pop_mean_per_km2", "built_mean", "lst_mean_c", "clean_vuln_share_of_vuln"]
    mod = []
    for t in traits:
        x = cs[t].astype(float); y = cs["contrast_dr"].astype(float)
        rho, p = spearmanr(x, y)
        # permutation p (two-sided) over 20,000 label permutations: design-based check of the rank association
        rng = np.random.default_rng(7); cnt = 0; B = 20000
        for _ in range(B):
            if abs(spearmanr(x, rng.permutation(y)).statistic) >= abs(rho) - 1e-12: cnt += 1
        mod.append(dict(trait=t, n=len(cs), spearman_rho=round(float(rho), 3), asym_p=round(float(p), 4), perm_p_two_sided=round((cnt + 1) / (B + 1), 4)))
    mod_df = pd.DataFrame(mod); mod_df.to_csv(os.path.join(RES, "traits_moderation.csv"), index=False, lineterminator="\n")

    # ---------- climate-group and set summaries ----------
    grp = cs.groupby("koppen").agg(n=("city", "size"), contrast_median=("contrast_dr", "median"), contrast_min=("contrast_dr", "min"), contrast_max=("contrast_dr", "max")).reset_index()
    grp.to_csv(os.path.join(RES, "climate_group_summary.csv"), index=False, lineterminator="\n")
    gset = cs.groupby("set").agg(n=("city", "size"), contrast_median=("contrast_dr", "median"), contrast_min=("contrast_dr", "min"), contrast_max=("contrast_dr", "max"),
                                 n_cities_pos=("contrast_dr", lambda x: int((x > 0).sum()))).reset_index()
    gset.to_csv(os.path.join(RES, "set_summary.csv"), index=False, lineterminator="\n")

    # original city-model configs at rate10 from EXP-21 for quick reference
    headline = dict(n_cities=int(len(cs)), cities_positive_city_mean=int((cs.contrast_dr > 0).sum()),
                    cities_models_positive=int((cm.contrast_dr > 0).sum()), city_models_total=int(len(cm)),
                    contrast_range=[float(cs.contrast_dr.min()), float(cs.contrast_dr.max())],
                    median_contrast=float(cs.contrast_dr.median()),
                    lowest=cs.sort_values("contrast_dr").iloc[0][["city", "contrast_dr"]].to_dict(),
                    highest=cs.sort_values("contrast_dr").iloc[-1][["city", "contrast_dr"]].to_dict(),
                    meta_pooled=meta_rows, moderation=mod,
                    dir_thr_positive_configs=int((cm.contrast_dt > 0).sum()), dir_thr_total=int(len(cm)))
    json.dump(headline, open(os.path.join(RES, "headline.json"), "w"), indent=1, default=str)
    print("cities:", len(cs), "| city-mean positive:", headline["cities_positive_city_mean"], "| configs positive:", headline["cities_models_positive"], "/", len(cm))
    print(cs[["city", "set", "koppen", "n_cells", "n_vuln", "contrast_dr", "n_models_pos", "drop_dir", "drop_rnd", "clean_vuln_in_top"]].to_string(index=False))
    print(meta_df.to_string(index=False)); print(grp.to_string(index=False)); print(gset.to_string(index=False)); print(mod_df.to_string(index=False))

if __name__ == "__main__":
    main()
