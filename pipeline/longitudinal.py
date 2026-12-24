# -*- coding: utf-8 -*-
"""Grey supply-side longitudinal cohort: baseline snapshot builder.

A full 8-week series cannot be produced inside one session. This script defines the unit of observation and
records the baseline snapshot (t0 = 2026-12-24). Re-running it on later dates appends weekly snapshots and
enables the replacement / enforcement-alignment analysis.
"""
import os, re, json, hashlib, datetime, sys, urllib.parse
ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from common import PROXY, UA, now
import requests
from bs4 import BeautifulSoup

OUT = os.path.join(ROOT, "data", "longitudinal"); os.makedirs(OUT, exist_ok=True)
TZ = datetime.timezone(datetime.timedelta(hours=8))
stamp = datetime.datetime.now(TZ).strftime("%Y%m%d")

AHMIA_Q = ["shapefile", "GIS data", "satellite imagery", "location data", "phone location", "remote sensing"]
TG_CHANNELS = ["iran_shapefile", "gishusam"]
ECO_Q = ["卫星影像 定制", "高分辨率影像", "环境检测报告", "手机信令数据"]


def ahmia_snapshot():
    s = requests.Session(); s.proxies = {"http": PROXY, "https": PROXY}
    s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    home = s.get("https://ahmia.fi/", timeout=25)
    m = re.search(r'name="df3514" value="([^"]+)"', home.text); token = m.group(1) if m else ""
    out = {}
    for q in AHMIA_Q:
        url = "https://ahmia.fi/search/?q=" + urllib.parse.quote(q) + ("&df3514=" + token if token else "")
        try:
            r = s.get(url, timeout=30, headers={"Referer": "https://ahmia.fi/"})
            soup = BeautifulSoup(r.text, "lxml"); txt = soup.get_text(" ", strip=True)
            mm = re.search(r"Displaying (\d+) matches?", txt)
            items = []
            for li in soup.select("li.result, div.result, article"):
                a = li.select_one("a[href*='.onion']")
                if a:
                    t = re.sub(r"\s+", " ", li.get_text(" ", strip=True))[:300]
                    items.append({"title": t, "href": a.get("href", "")})
            out[q] = {"n_matches": int(mm.group(1)) if mm else 0, "items": items[:20],
                      "sha256": hashlib.sha256(r.text.encode()).hexdigest()}
        except Exception as e:
            out[q] = {"error": repr(e)}
    return out


def telegram_snapshot():
    s = requests.Session(); s.proxies = {"http": PROXY, "https": PROXY}; s.headers["User-Agent"] = UA
    out = {}
    for ch in TG_CHANNELS:
        try:
            r = s.get("https://t.me/s/" + ch, timeout=30)
            soup = BeautifulSoup(r.text, "lxml")
            msgs = [re.sub(r"\s+", " ", d.get_text(" ", strip=True))[:400] for d in soup.select("div.tgme_widget_message_text")]
            out[ch] = {"status": r.status_code, "n_msgs": len(msgs), "latest": msgs[-3:],
                       "sha256": hashlib.sha256(r.text.encode()).hexdigest()}
        except Exception as e:
            out[ch] = {"error": repr(e)}
    return out


def ecommerce_snapshot():
    s = requests.Session(); s.trust_env = False
    s.headers.update({"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9"})
    out = {}
    for q in ECO_Q:
        try:
            r = s.get("https://s.taobao.com/search?q=" + urllib.parse.quote(q), timeout=25)
            txt = re.sub(r"\s+", " ", BeautifulSoup(r.text, "lxml").get_text(" ", strip=True))
            out[q] = {"status": r.status_code, "bytes": len(r.content),
                      "machine_readable_listings": bool(re.search(r"¥|价格|销量", txt)) and "登录" not in txt[:80],
                      "text_head": txt[:120]}
        except Exception as e:
            out[q] = {"error": repr(e)[:160]}
    out["_xianyu"] = {"status": 0, "note": "www.xianyu.com unreachable from this host (connection error); no listing data"}
    return out


if __name__ == "__main__":
    snap = {"date": stamp, "retrieved_at": now(), "ahmia": ahmia_snapshot(),
            "telegram_public_previews": telegram_snapshot(), "ecommerce_public_search": ecommerce_snapshot()}
    p = os.path.join(OUT, "snapshot_%s.json" % stamp)
    json.dump(snap, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", p)
    print("ahmia:", {k: v.get("n_matches", v.get("error", "")) for k, v in snap["ahmia"].items()})
    print("telegram:", {k: (v.get("n_msgs", v.get("error", ""))) for k, v in snap["telegram_public_previews"].items()})
    print("ecommerce:", {k: v.get("machine_readable_listings", v.get("note", v.get("error", ""))) for k, v in snap["ecommerce_public_search"].items()})
