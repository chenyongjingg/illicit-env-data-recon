# -*- coding: utf-8 -*-
import os, re, sys, json
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
C = os.path.join(ROOT, "data", "corpus")
kws = ["元", "万", "份", "条", "判", "刑", "罚金", "违法所得", "报价", "价格", "运维", "篡改", "伪造", "出售", "购买", "数据", "服务器", "境外"]
for doc in sys.argv[1:]:
    p = os.path.join(C, doc + ".txt")
    if not os.path.exists(p):
        print("MISSING", doc); continue
    t = open(p, encoding="utf-8").read()
    t = re.sub(r"\s+", " ", t)
    print("\n=====", doc, "chars", len(t))
    print("HEAD:", t[:700])
    sents = re.split(r"(?<=[。！？；])", t)
    seen = set(); n = 0
    for s in sents:
        if any(k in s for k in kws) and 8 < len(s) < 260 and s not in seen:
            seen.add(s); n += 1
            print("  ·", s.strip()[:240])
            if n >= 14: break
