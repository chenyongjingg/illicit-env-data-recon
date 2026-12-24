#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Shared fetch/log helpers for the illicit environmental data market reconnaissance."""
import hashlib, json, os, re, time, datetime, urllib.parse
import requests
from bs4 import BeautifulSoup

ROOT = r"D:\Foresets\illicit_env_data_recon_2026-12-24"
RAW = os.path.join(ROOT, "01_raw")
SCREEN = os.path.join(ROOT, "03_screening")
PROXY = "http://127.0.0.1:7897"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
TZ = datetime.timezone(datetime.timedelta(hours=8))

os.makedirs(SCREEN, exist_ok=True)


def now():
    return datetime.datetime.now(TZ).isoformat(timespec="seconds")


def _sess(proxy=False):
    s = requests.Session()
    s.headers.update({
        "User-Agent": UA,
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    })
    if proxy:
        s.proxies = {"http": PROXY, "https": PROXY}
    else:
        s.trust_env = False
    return s


def _enc(resp):
    ct = resp.headers.get("content-type", "")
    m = re.search(r"charset=([\w\-]+)", ct, re.I)
    if m:
        try:
            return resp.content.decode(m.group(1), "replace")
        except LookupError:
            pass
    for enc in ("utf-8", "gb18030"):
        try:
            return resp.content.decode(enc)
        except UnicodeDecodeError:
            continue
    return resp.content.decode("utf-8", "replace")


def fetch(url, source, tag, proxy=False, timeout=30, method="GET", data=None, headers=None, allow_redirects=True):
    """Fetch url, save snapshot + meta. Returns dict(path, text, meta)."""
    d = os.path.join(RAW, source)
    os.makedirs(d, exist_ok=True)
    s = _sess(proxy)
    if headers:
        s.headers.update(headers)
    err = ""
    try:
        r = s.request(method, url, timeout=timeout, data=data, allow_redirects=allow_redirects)
        text = _enc(r)
        status = r.status_code
        final = r.url
    except Exception as e:  # noqa
        text, status, final, err = "", 0, url, repr(e)
    b = text.encode("utf-8")
    sha = hashlib.sha256(b).hexdigest()
    path = os.path.join(d, tag + ".html")
    with open(path, "wb") as f:
        f.write(b)
    meta = {
        "url": url, "final_url": final, "status": status, "fetched_at": now(),
        "bytes": len(b), "sha256": sha, "source": source, "tag": tag,
        "proxy": proxy, "error": err,
    }
    with open(os.path.join(d, tag + ".meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return {"path": path, "text": text, "meta": meta}


def log_query(source, engine, query, n_hits, note=""):
    rec = {"ts": now(), "source": source, "engine": engine, "query": query,
           "n_hits": n_hits, "note": note}
    with open(os.path.join(SCREEN, "queries.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def _slug(q):
    h = hashlib.md5(q.encode("utf-8")).hexdigest()[:8]
    return h


def bing(query, source, first=1, proxy=True, extra="", save=True):
    url = "https://www.bing.com/search?q=" + urllib.parse.quote(query) + "&count=30&first=%d&setlang=zh-Hans&cc=CN" % first + extra
    if not save:
        r = _sess(proxy).get(url, timeout=30)
        html = _enc(r)
    else:
        res = fetch(url, source, "bing_" + _slug(query) + "_%d" % first, proxy=proxy)
        html = res["text"]
    soup = BeautifulSoup(html, "lxml")
    out = []
    for li in soup.select("li.b_algo"):
        a = li.select_one("h2 a")
        if not a:
            continue
        href = a.get("href", "")
        title = a.get_text(" ", strip=True)
        sn = li.select_one(".b_caption p") or li.select_one("p")
        snippet = sn.get_text(" ", strip=True) if sn else ""
        out.append({"title": title, "url": href, "snippet": snippet})
    if save:
        log_query(source, "bing", query, len(out), "first=%d" % first)
    return out


def ddg(query, source, proxy=True, save=True):
    url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(query)
    if not save:
        html = _enc(_sess(proxy).get(url, timeout=30))
    else:
        res = fetch(url, source, "ddg_" + _slug(query), proxy=proxy)
        html = res["text"]
    soup = BeautifulSoup(html, "lxml")
    out = []
    for res in soup.select(".result"):
        a = res.select_one("a.result__a")
        if not a:
            continue
        href = a.get("href", "")
        if "uddg=" in href:
            href = urllib.parse.unquote(re.search(r"uddg=([^&]+)", href).group(1))
        sn = res.select_one(".result__snippet")
        out.append({"title": a.get_text(" ", strip=True), "url": href,
                    "snippet": sn.get_text(" ", strip=True) if sn else ""})
    if save:
        log_query(source, "ddg", query, len(out))
    return out


def get_text(html):
    soup = BeautifulSoup(html, "lxml")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    return re.sub(r"\n\s*\n+", "\n", soup.get_text("\n", strip=True))


def so360(query, source, page=1, proxy=True, save=True, extra=""):
    """360 Search (so.com). Returns list of dict(title,url,snippet,domain)."""
    url = "https://www.so.com/s?q=" + urllib.parse.quote(query) + ("&pn=%d" % ((page - 1) * 10 + 1) if page > 1 else "") + extra
    if save:
        res = fetch(url, source, "so360_" + _slug(query) + "_p%d" % page, proxy=proxy)
        html = res["text"]
    else:
        html = _enc(_sess(proxy).get(url, timeout=30))
    soup = BeautifulSoup(html, "lxml")
    out = []
    for li in soup.select("li.res-list"):
        a = li.select_one("h3 a")
        if not a:
            continue
        txt = li.get_text(" ", strip=True)
        dom = ""
        m = re.search(r"(?:^|\s)((?:[\w\-]+\.)+(?:com|cn|net|org|gov|edu|io)(?:\.cn)?)(?:\s|$)", txt)
        if m:
            dom = m.group(1)
        out.append({"title": a.get_text(" ", strip=True), "url": a.get("href", ""),
                    "snippet": txt[:600], "domain": dom})
    if save:
        log_query(source, "so360", query, len(out), "page=%d %s" % (page, extra))
    return out


_warm = {"done": False}


def resolve(url, proxy=True, timeout=20):
    """Resolve a 360 redirect URL to its final location (needs session cookies + referer)."""
    if "so.com/link" not in url:
        return url
    s = _sess(proxy)
    try:
        if not _warm["done"]:
            s.get("https://www.so.com/", timeout=timeout)
            _warm["done"] = True
        r = s.get(url, timeout=timeout, headers={"Referer": "https://www.so.com/"})
        t = _enc(r)
        m = re.search(r'location\.replace\("([^"]+)"\)', t) or re.search(r"URL='([^']+)'", t)
        return m.group(1) if m else r.url
    except Exception:
        return url


def gnews(query, source, hl="zh-CN", gl="CN", ceid="CN:zh-Hans", save=True, proxy=True):
    """Google News RSS search; returns list of dict(title,url,pubDate,source)."""
    import xml.etree.ElementTree as ET
    url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(query) +
           "&hl=%s&gl=%s&ceid=%s" % (hl, gl, ceid))
    if save:
        res = fetch(url, source, "gnews_" + _slug(query), proxy=proxy)
        raw = res["text"].encode("utf-8")
    else:
        raw = _sess(proxy).get(url, timeout=30).content
    out = []
    try:
        root = ET.fromstring(raw)
    except Exception:
        return out
    for it in root.findall(".//item"):
        src = it.find("source")
        out.append({"title": it.findtext("title") or "", "url": it.findtext("link") or "",
                    "pubDate": it.findtext("pubDate") or "",
                    "source": src.text if src is not None else ""})
    if save:
        log_query(source, "gnews", query, len(out))
    return out
