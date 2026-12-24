# -*- coding: utf-8 -*-
"""EXP-18: second snapshot of the darknet public index (Ahmia) and Telegram public previews; comparison with the 2026-12-24 baseline.
No .onion host is visited; only the public search page and public t.me/s previews are read."""
import os, re, json, time, hashlib, urllib.parse, datetime
import requests
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(HERE, "results"); RAW = os.path.join(ROOT, "01_raw", "ahmia"); os.makedirs(RAW, exist_ok=True)
PROXY = "http://127.0.0.1:7897"; UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
Q15 = ["shapefile", "GIS data", "satellite imagery", "remote sensing", "location data", "phone location", "geolocation data",
       "NDVI", "land cover", "population data", "mobility data", "drone imagery", "LiDAR", "environmental data", "maps"]
EXTRA = ["China satellite data", "China GIS shapefile", "huanjing jiance", "weijian shuju", "位置 数据", "遥感 影像", "地图 数据", "环境监测数据"]
ALL = Q15 + EXTRA
S = requests.Session(); S.proxies = {"http": PROXY, "https": PROXY}; S.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
def snap(q):
    home = S.get("https://ahmia.fi/", timeout=25)
    hs = BeautifulSoup(home.text, "lxml")
    hidden = hs.select_one("input[type=hidden]")
    token = ""
    if hidden is not None:
        token = urllib.parse.urlencode({hidden.get("name", ""): hidden.get("value", "")})
    url = "https://ahmia.fi/search/?q=" + urllib.parse.quote(q) + ("&" + token if token else "")
    r = S.get(url, timeout=30, headers={"Referer": "https://ahmia.fi/"})
    t = r.text; tag = "ahmia2_" + hashlib.md5(q.encode()).hexdigest()[:8]
    open(os.path.join(RAW, tag + ".html"), "w", encoding="utf-8").write(t)
    soup = BeautifulSoup(t, "lxml"); txt = soup.get_text(" ", strip=True)
    mm = re.search(r"Displaying (\d+) matches?", txt); n = int(mm.group(1)) if mm else 0
    items = []
    for li in soup.select("li.result, div.result, article"):
        a = li.select_one("a[href*='.onion']")
        if a: items.append({"title": re.sub(r"\s+", " ", li.get_text(" ", strip=True))[:400], "href": a.get("href", "")})
    return {"n": n, "items": items[:40], "sha256": hashlib.sha256(t.encode()).hexdigest(), "status": r.status_code}
def tg(ch):
    try:
        r = S.get("https://t.me/s/" + ch, timeout=30); soup = BeautifulSoup(r.text, "lxml")
        msgs = [re.sub(r"\s+", " ", d.get_text(" ", strip=True))[:300] for d in soup.select("div.tgme_widget_message_text")]
        return {"status": r.status_code, "n_msgs": len(msgs), "latest": msgs[-2:], "sha256": hashlib.sha256(r.text.encode()).hexdigest()}
    except Exception as e: return {"error": repr(e)[:120]}
out = {"fetched_at": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds"), "ahmia": {}, "telegram": {}}
for q in ALL:
    try: out["ahmia"][q] = snap(q)
    except Exception as e: out["ahmia"][q] = {"error": repr(e)[:120], "n": -1}
    time.sleep(1.0); status = out["ahmia"][q].get("n", out["ahmia"][q].get("error")); print("ahmia", q, status, flush=True)
for ch in ["iran_shapefile", "gishusam", "GISData", "remotesensing"]:
    out["telegram"][ch] = tg(ch); print("tg", ch, out["telegram"][ch].get("status", out["telegram"][ch].get("error")), flush=True)
json.dump(out, open(os.path.join(OUT, "snapshot2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# comparison with baseline (first snapshot, 04_analysis/ahmia_results.json)
base = json.load(open(os.path.join(ROOT, "04_analysis", "ahmia_results.json"), encoding="utf-8"))
cmp = {}
for q in Q15:
    b = base.get(q, {}); a = out["ahmia"].get(q, {})
    bt = set(re.sub(r"\s+", " ", i["title"])[:200] for i in b.get("items", [])); at = set(re.sub(r"\s+", " ", i["title"])[:200] for i in a.get("items", []))
    cmp[q] = {"n_baseline": b.get("n"), "n_second": a.get("n"), "n_common": len(bt & at), "n_new": len(at - bt), "n_missing": len(bt - at),
              "new_titles": sorted(list(at - bt))[:5]}
json.dump(cmp, open(os.path.join(OUT, "baseline_vs_second.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("comparison summary:")
for q, c in cmp.items(): print("  %-20s n1=%-4s n2=%-4s common=%-3s new=%-3s missing=%-3s" % (q, c["n_baseline"], c["n_second"], c["n_common"], c["n_new"], c["n_missing"]))
