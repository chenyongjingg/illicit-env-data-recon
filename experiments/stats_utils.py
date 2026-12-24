# -*- coding: utf-8 -*-
"""Shared statistics helpers: bootstrap percentile CI (paired by draw), Wilcoxon, Benjamini-Hochberg."""
import numpy as np
from scipy.stats import wilcoxon

def boot_ci(x, n_boot=2000, seed=0, alpha=0.05):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(n_boot, len(x)))
    means = x[idx].mean(axis=1)
    return float(np.percentile(means, 100 * alpha / 2)), float(np.percentile(means, 100 * (1 - alpha / 2)))

def paired_contrast(a, b, n_boot=2000, seed=0):
    d = np.asarray(a, float) - np.asarray(b, float)
    lo, hi = boot_ci(d, n_boot=n_boot, seed=seed)
    try: p = float(wilcoxon(d).pvalue)
    except Exception: p = float("nan")
    return float(d.mean()), lo, hi, p

def bh(pvals):
    """Benjamini-Hochberg adjusted q-values: q_(i) = min_{j>=i} (n/j * p_(j)); NaN treated as 1."""
    p = np.asarray(pvals, float); p = np.where(np.isnan(p), 1.0, p); n = len(p)
    order = np.argsort(p); q = np.empty(n); prev = 1.0
    for rank in range(n, 0, -1):
        i = order[rank - 1]
        val = min(prev, p[i] * n / rank); q[i] = val; prev = val
    return q
