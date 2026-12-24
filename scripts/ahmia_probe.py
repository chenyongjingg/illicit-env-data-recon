# -*- coding: utf-8 -*-
import re, json, os, sys, time, hashlib, datetime, urllib.parse
import requests
from bs4 import BeautifulSoup
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT, RAW, PROXY, UA, now, log_query

S = requests.Session()
S.proxies = {"http": PROXY, "https": PROXY}
S.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
OUT = os.path.join(ROOT, "01_raw", "ahmia"); os.makedirs(OUT, exist_ok=True)

home = S.get("https://ahmia.fi/", timeout=25)
m = re.search(r'name="df3514" value="([^"]+)"', home.text)
token = m.group(1) if m else ""
# keep cookies from homepage
queries = sys.argv[1:] or ["shapefile", "GIS data", "satellite imagery", "remote sensing", "location data",
                            "phone location", "geolocation data", "NDVI", "land cover", "population data",
                            "mobility data", "drone imagery", "LiDAR", "environmental data", "maps"]
allres = {}
for q in queries:
    url = "https://ahmia.fi/search/?q=" + urllib.parse.quote(q) + ("&df3514=" + token if token else "")
    try:
        r = S.get(url, timeout=30, headers={"Referer": "https://ahmia.fi/"})
        t = r.text
        tag = "ahmia_" + hashlib.md5(q.encode()).hexdigest()[:8]
        with open(os.path.join(OUT, tag + ".html"), "w", encoding="utf-8") as f:
            f.write(t)
        with open(os.path.join(OUT, tag + ".meta.json"), "w", encoding="utf-8") as f:
            json.dump({"url": url, "fetched_at": now(), "status": r.status_code, "sha256": hashlib.sha256(t.encode()).hexdigest()}, f, ensure_ascii=False)
        soup = BeautifulSoup(t, "lxml")
        txt = soup.get_text(" ", strip=True)
        mm = re.search(r"Displaying (\d+) matches?", txt)
        n = int(mm.group(1)) if mm else 0
        items = []
        for li in soup.select("li.result, div.result, article"):
            a = li.select_one("a[href*='.onion']")
            if a:
                items.append({"title": li.get_text(" ", strip=True)[:300], "onion": a.get("href")})
        allres[q] = {"n": n, "items": items[:10], "status": r.status_code, "final": r.url}
    except Exception as e:
        allres[q] = {"n": -1, "err": repr(e)}
    log_query("ahmia", "ahmia", q, allres[q].get("n", -1))
    time.sleep(1.5)
print(json.dumps(allres, ensure_ascii=False, indent=1)[:6000])
json.dump(allres, open(os.path.join(ROOT, "04_analysis", "ahmia_results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
