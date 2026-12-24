# -*- coding: utf-8 -*-
"""Automated screening: char n-gram TF-IDF and jieba word TF-IDF logistic regression with stratified CV."""
import os, json, re, sys, csv
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import roc_auc_score, precision_score, recall_score, f1_score, confusion_matrix

ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
CORP = os.path.join(ROOT, "data", "corpus")
meta = json.load(open(os.path.join(ROOT, "data", "records_meta.json"), encoding="utf-8"))
ev = set()
for m in meta:
    for d in m["docs"]:
        if d != "ahmia":
            ev.add(d)
idx = json.load(open(os.path.join(ROOT, "data", "corpus_index.json"), encoding="utf-8"))
docs, y = [], []
for r in idx:
    p = os.path.join(CORP, r["doc_id"] + ".txt")
    if not os.path.exists(p):
        continue
    t = open(p, encoding="utf-8").read()
    if r["status"] is not None and r["status"] != 200:
        continue
    if len(t) < 300:
        continue
    docs.append((r["doc_id"], t))
    y.append(1 if r["doc_id"] in ev else 0)
ids = [d[0] for d in docs]; texts = [d[1] for d in docs]; y = np.array(y)
print("docs:", len(texts), "relevant:", int(y.sum()), "non-relevant:", int((1 - y).sum()))

def run(vec, name):
    X = vec.fit_transform(texts)
    clf = LogisticRegression(max_iter=2000, C=4.0)
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    prob = cross_val_predict(clf, X, y, cv=skf, method="predict_proba")[:, 1]
    pred = (prob >= 0.5).astype(int)
    auc = roc_auc_score(y, prob)
    return {"name": name, "auc": float(auc), "precision": float(precision_score(y, pred)),
            "recall": float(recall_score(y, pred)), "f1": float(f1_score(y, pred)),
            "cm": confusion_matrix(y, pred).tolist(), "prob": prob, "pred": pred}

a = run(TfidfVectorizer(analyzer="char", ngram_range=(2, 4), min_df=2, max_features=20000), "char_tfidf_lr")
import jieba
jieba.setLogLevel(20)
corp_tok = [" ".join(jieba.cut(t)) for t in texts]
def run_tok():
    vec = TfidfVectorizer(analyzer="word", token_pattern=r"(?u)\b\w+\b", ngram_range=(1, 2), min_df=2, max_features=20000)
    X = vec.fit_transform(corp_tok)
    clf = LogisticRegression(max_iter=2000, C=4.0)
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    prob = cross_val_predict(clf, X, y, cv=skf, method="predict_proba")[:, 1]
    pred = (prob >= 0.5).astype(int)
    return {"name": "jieba_tfidf_lr", "auc": float(roc_auc_score(y, prob)), "precision": float(precision_score(y, pred)),
            "recall": float(recall_score(y, pred)), "f1": float(f1_score(y, pred)),
            "cm": confusion_matrix(y, pred).tolist(), "prob": prob, "pred": pred}
b = run_tok()
disagree = float(np.mean(a["pred"] != b["pred"]))
print("A:", {k: a[k] for k in ("auc", "precision", "recall", "f1", "cm")})
print("B:", {k: b[k] for k in ("auc", "precision", "recall", "f1", "cm")})
print("cross-model disagreement on same corpus: %.3f" % disagree)

# full-corpus scoring with the char model for bucketing
vec = TfidfVectorizer(analyzer="char", ngram_range=(2, 4), min_df=2, max_features=20000)
X = vec.fit_transform(texts); clf = LogisticRegression(max_iter=2000, C=4.0).fit(X, y)
oof = (a["prob"] + b["prob"]) / 2
rows = []
for i, doc in enumerate(ids):
    p = float(oof[i])
    bucket = "high" if p >= 0.7 else ("borderline" if p >= 0.3 else "low")
    rows.append({"doc_id": doc, "label": int(y[i]), "oof_prob": round(p, 4),
                 "agree_models": bool(a["pred"][i] == b["pred"][i]), "bucket": bucket})
with open(os.path.join(ROOT, "data", "screening", "screening_results.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
os.makedirs(os.path.join(ROOT, "data", "screening"), exist_ok=True)
json.dump({"n_docs": len(texts), "n_pos": int(y.sum()), "char_model": {k: a[k] for k in ("auc", "precision", "recall", "f1", "cm")},
           "word_model": {k: b[k] for k in ("auc", "precision", "recall", "f1", "cm")},
           "cross_model_disagreement": disagree,
           "buckets": {b_: sum(1 for r in rows if r["bucket"] == b_) for b_ in ("high", "borderline", "low")}},
          open(os.path.join(ROOT, "data", "screening", "screener_metrics.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
