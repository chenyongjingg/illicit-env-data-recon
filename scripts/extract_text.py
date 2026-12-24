# -*- coding: utf-8 -*-
import os, re, json, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, RAW, get_text, now

OUT = os.path.join(ROOT, "data", "corpus"); os.makedirs(OUT, exist_ok=True)
index = []
for meta_path in sorted(glob.glob(os.path.join(RAW, "*", "*.meta.json"))):
    m = json.load(open(meta_path, encoding="utf-8"))
    html_path = meta_path[:-len(".meta.json")] + ".html"
    if not os.path.exists(html_path):
        continue
    raw = open(html_path, "rb").read()
    if raw[:4] == b"%PDF":
        txt = "[PDF binary %d bytes; extract separately]" % len(raw)
    else:
        try:
            html = raw.decode("utf-8")
        except UnicodeDecodeError:
            try:
                html = raw.decode("gb18030", "replace")
            except Exception:
                html = raw.decode("utf-8", "replace")
        txt = get_text(html)
    src = m.get("source") or os.path.basename(os.path.dirname(meta_path))
    tag = m.get("tag") or os.path.basename(meta_path)[:-len(".meta.json")]
    doc_id = src + "__" + tag
    with open(os.path.join(OUT, doc_id + ".txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    rec = {"doc_id": doc_id, "source": src, "tag": tag, "url": m["url"],
           "status": m.get("status"), "bytes": m.get("bytes"), "sha256": m.get("sha256"),
           "chars": len(txt), "fetched_at": m.get("fetched_at", "")}
    index.append(rec)
json.dump(index, open(os.path.join(ROOT, "data", "corpus_index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("docs:", len(index), "| chars total:", sum(r["chars"] for r in index))
for r in index:
    if r["status"] != 200 or r["chars"] < 600:
        print("  LOW/ERR:", r["doc_id"], r["status"], r["chars"])
