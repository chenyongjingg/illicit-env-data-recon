# -*- coding: utf-8 -*-
"""EXP-3: can case-derived detection signals catch 'compliance-pass' label contamination?

Detectors evaluated on Nanjing and Shanghai cell tables (same contamination protocol as EXP-1,
delta = 2.0 C, 30 draws per setting):
  D1 Audit / re-measurement: an audit re-measures a fraction f of all cells with independent noise
     (sigma = 0.5 C) and flags a cell whose reported value is below the re-measured value by > tau.
     Computes detection rate (poisoned flagged), false-positive rate (clean flagged), PPV, and audits
     per poisoned cell caught.
  D2 Residual-screen: 5-fold cross-validated random-forest prediction of LST from covariates;
     standardised residuals; flag cells with residual < -tau standard deviations. ROC AUC for
     poisoned vs clean among vulnerable cells; TPR at FPR = 5% and 10%.
"""
import os, json, numpy as np, pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold
from sklearn.metrics import roc_auc_score

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
ARCH = os.path.join(ROOT, "experiments", "_archive_sciencedb")
FEATURES = ["ndvi", "built_frac", "log_pop", "x_km", "y_km"]; DELTA = 2.0; DRAWS = 30; SIGMA = 0.5

def load(city):
    df = pd.read_csv(os.path.join(ARCH, "nanjing", "results", "cities", city, "cells.csv"))
    df["built_frac"] = df["built_frac"].fillna(0); df["log_pop"] = np.log1p(df["pop"].clip(lower=0))
    df["x_km"] = df["x_utm"] / 1000; df["y_km"] = df["y_utm"] / 1000
    return df

def main():
    rows = []; resid_rows = []
    for city in ["nanjing", "shanghai"]:
        df = load(city); n = len(df); y = df["lst_c"].to_numpy(); pop = df["pop"].to_numpy()
        vuln = (pop >= np.percentile(pop, 70)) & (df["ndvi"] <= df["ndvi"].quantile(0.5))
        X = df[FEATURES].to_numpy()
        for rate in [0.05, 0.10, 0.20]:
            m = int(round(rate * n))
            for draw in range(DRAWS):
                for arm in ["directional", "random"]:
                    rng = np.random.default_rng(7 * 100003 + abs(hash((city, round(rate, 4), draw, arm))) % (2**31))
                    pool = np.flatnonzero(vuln) if arm == "directional" else np.arange(n)
                    idx = rng.choice(pool, size=min(m, len(pool)), replace=False)
                    y_c = y.copy(); y_c[idx] -= DELTA
                    poisoned = np.zeros(n, bool); poisoned[idx] = True
                    # D1: audit fraction f, noise sigma
                    re = y + np.random.default_rng(draw + 999).normal(0, SIGMA, n)
                    diff = y_c - re  # negative when reported < re-measured
                    for f in [0.01, 0.05, 0.10, 0.20, 0.50, 1.0]:
                        audited = np.zeros(n, bool)
                        audited[rng.choice(n, size=max(1, int(round(f * n))), replace=False)] = True
                        for tau in [1.0, 1.5, 2.0]:
                            flagged = audited & (diff < -tau)
                            det = (flagged & poisoned).sum(); fp = (flagged & ~poisoned).sum()
                            rows.append(dict(city=city, arm=arm, rate_pct=round(rate*100), draw=draw, audit_frac=f, tau=tau,
                                             n_poisoned=int(poisoned.sum()), detected=int(det), false_positives=int(fp),
                                             n_audited=int(audited.sum())))
                    # D2: residual screen (cross-validated RF)
                    kf = KFold(n_splits=5, shuffle=True, random_state=draw); pred = np.zeros(n)
                    for tr, te in kf.split(X):
                        pred[te] = RandomForestRegressor(n_estimators=150, random_state=7, min_samples_leaf=2, n_jobs=1).fit(X[tr], y_c[tr]).predict(X[te])
                    res = (y_c - pred) / np.std(y_c - pred)
                    if poisoned.sum() > 0 and (~poisoned).sum() > 0:
                        auc = roc_auc_score(poisoned, -res)
                        neg = res[~poisoned]; pos = res[poisoned]
                        thr5 = np.percentile(neg, 5); thr10 = np.percentile(neg, 10)
                        resid_rows.append(dict(city=city, arm=arm, rate_pct=round(rate*100), draw=draw, auc=auc,
                                               tpr_at_fpr5=float((pos < thr5).mean()), tpr_at_fpr10=float((pos < thr10).mean()),
                                               mean_res_poisoned=float(pos.mean()), mean_res_clean=float(neg.mean())))
        print("done", city, flush=True)
    d1 = pd.DataFrame(rows); d2 = pd.DataFrame(resid_rows)
    d1.to_csv(os.path.join(HERE, "results", "detector_audit_draws.csv"), index=False)
    d2.to_csv(os.path.join(HERE, "results", "detector_residual_draws.csv"), index=False)
    # aggregate
    g = d1.groupby(["arm", "rate_pct", "audit_frac", "tau"]).agg(
        detection_rate=("detected", lambda s: float(s.sum())), n_poisoned=("n_poisoned", "sum"),
        false_positive_rate=("false_positives", lambda s: float(s.sum())), n_audited=("n_audited", "sum"))
    g["TPR"] = g["detection_rate"] / g["n_poisoned"]
    g["FPR_per_audit"] = g["false_positive_rate"] / g["n_audited"]
    g["PPV"] = g["detection_rate"] / (g["detection_rate"] + g["false_positive_rate"]).replace(0, np.nan)
    g["audits_per_poisoned_caught"] = g["n_audited"] / g["detection_rate"].replace(0, np.nan)
    g.reset_index().to_csv(os.path.join(HERE, "results", "detector_audit_summary.csv"), index=False)
    g2 = d2.groupby(["arm", "rate_pct"]).agg(auc_mean=("auc", "mean"), auc_lo=("auc", lambda s: s.quantile(.025)),
                                             auc_hi=("auc", lambda s: s.quantile(.975)), tpr5=("tpr_at_fpr5", "mean"),
                                             tpr10=("tpr_at_fpr10", "mean"), res_pois=("mean_res_poisoned", "mean"),
                                             res_clean=("mean_res_clean", "mean")).reset_index()
    g2.to_csv(os.path.join(HERE, "results", "detector_residual_summary.csv"), index=False)
    print(g2.to_string(index=False))
    print("\nAudit detector (directional, 10%, tau=1.5):")
    print(g.loc[("directional", 10, 0.1, 1.5)].to_string())

if __name__ == "__main__":
    main()
