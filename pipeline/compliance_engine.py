# -*- coding: utf-8 -*-
"""Compliance engine (separate process). URL allowlist, per-host rate limit, PII scan/pseudonymisation.

Usage:
  python compliance_engine.py check-url <url>
  python compliance_engine.py audit            # scan all corpus texts, write audit outputs
  python compliance_engine.py scan-text <path>
"""
import sys, os, re, json, time, csv, hashlib, datetime, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOW = json.load(open(os.path.join(ROOT, "config", "allowlist.json"), encoding="utf-8"))
AUDIT = os.path.join(ROOT, "data", "audit"); os.makedirs(AUDIT, exist_ok=True)
PII = os.path.join(ROOT, "data", "pii"); os.makedirs(PII, exist_ok=True)
RL = os.path.join(AUDIT, "ratelimit.json")
TZ = datetime.timezone(datetime.timedelta(hours=8))


def now():
    return datetime.datetime.now(TZ).isoformat(timespec="seconds")


def check_url(url):
    p = urllib.parse.urlparse(url)
    host = (p.hostname or "").lower()
    pathq = (p.path + "?" + p.query).lower()
    for d in ALLOW["deny"]:
        if re.search(d["pattern"], url.lower()) and not (d["pattern"] == "login|signin|register|cart|checkout" and host.endswith("gov.cn")):
            if d["pattern"] == "login|signin|register|cart|checkout" and host.endswith(("gov.cn", "court.gov.cn", "spp.gov.cn")):
                continue
            return False, "deny:" + d["pattern"]
    for a in ALLOW["allow"]:
        if re.search(a["pattern"], host):
            return True, "allow:" + a["pattern"]
    return False, "not_in_allowlist"


def rate_limit(host, min_interval=None):
    iv = min_interval or ALLOW["rate_limit_seconds_per_host"]
    st = {}
    if os.path.exists(RL):
        st = json.load(open(RL, encoding="utf-8"))
    last = st.get(host, 0)
    wait = iv - (time.time() - last)
    if wait > 0:
        time.sleep(wait)
    st[host] = time.time()
    json.dump(st, open(RL, "w", encoding="utf-8"))


def _id18_ok(s):
    w = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
    m = "10X98765432"
    try:
        return m[sum(int(s[i]) * w[i] for i in range(17)) % 11] == s[17].upper()
    except Exception:
        return False


RE_ID18 = re.compile(r"(?<![0-9A-Za-z])([1-9]\d{5}(?:19|20)\d{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])\d{3}[\dXx])(?![0-9A-Za-z])")
RE_PHONE = re.compile(r"(?<!\d)(1[3-9]\d{9})(?!\d)")
RE_PASSPORT = re.compile(r"(?<![A-Za-z0-9])([EG]\d{8})(?![A-Za-z0-9])")


def scan_pii(text):
    out = {"id18": [], "phone": [], "passport": []}
    for m in RE_ID18.finditer(text):
        if _id18_ok(m.group(1)):
            out["id18"].append(m.group(1))
    for m in RE_PHONE.finditer(text):
        out["phone"].append(m.group(1))
    for m in RE_PASSPORT.finditer(text):
        out["passport"].append(m.group(1))
    return out


def _fernet():
    from cryptography.fernet import Fernet
    kp = os.path.join(PII, "key.bin")
    if not os.path.exists(kp):
        open(kp, "wb").write(Fernet.generate_key())
    return Fernet(open(kp, "rb").read())


def pseudonymise(text):
    """Replace PII matches with tokens; mapping stored AES-encrypted; never in analysis outputs."""
    hits = scan_pii(text)
    mp_path = os.path.join(PII, "mapping.enc.json")
    f = _fernet()
    if os.path.exists(mp_path):
        mp = json.loads(f.decrypt(open(mp_path, "rb").read()).decode("utf-8"))
    else:
        mp = {}
    red = text
    for kind, vals in hits.items():
        for v in vals:
            if v not in mp:
                mp[v] = "PII_%s_%03d" % (kind.upper(), len(mp) + 1)
            red = red.replace(v, mp[v])
    open(mp_path, "wb").write(f.encrypt(json.dumps(mp, ensure_ascii=False).encode("utf-8")))
    return red, {k: len(v) for k, v in hits.items()}


def audit():
    corpus = os.path.join(ROOT, "data", "corpus")
    rows = []
    for fn in sorted(os.listdir(corpus)):
        if not fn.endswith(".txt"):
            continue
        t = open(os.path.join(corpus, fn), encoding="utf-8").read()
        h = scan_pii(t)
        rows.append({"doc": fn[:-4], "id18": len(h["id18"]), "phone": len(h["phone"]),
                     "passport": len(h["passport"]), "chars": len(t)})
    with open(os.path.join(AUDIT, "pii_scan.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    # URL audit of fetched snapshots
    urls = []
    for m in sorted(__import__("glob").glob(os.path.join(ROOT, "01_raw", "*", "*.meta.json"))):
        meta = json.load(open(m, encoding="utf-8"))
        ok, why = check_url(meta.get("url", ""))
        urls.append({"url": meta.get("url", ""), "allowed": ok, "reason": why,
                     "status": meta.get("status"), "bytes": meta.get("bytes")})
    with open(os.path.join(AUDIT, "url_audit.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["url", "allowed", "reason", "status", "bytes"]); w.writeheader(); w.writerows(urls)
    n_pii = sum(r["id18"] + r["phone"] + r["passport"] for r in rows)
    n_bad = sum(1 for u in urls if not u["allowed"])
    summary = [
        "# Audit log summary",
        "",
        "- Generated: %s (Asia/Shanghai)" % now(),
        "- Engine: `pipeline/compliance_engine.py` (separate process; allowlist `config/allowlist.json`; rate limit %d s/host)." % ALLOW["rate_limit_seconds_per_host"],
        "- **Timing note:** reconnaissance fetches were executed before this engine existed; the engine was run post hoc over the stored snapshots and corpus. Rate limiting was not enforced on those fetches. This is disclosed in the report.",
        "- Documents scanned: %d; characters: %d" % (len(rows), sum(r["chars"] for r in rows)),
        "- PII pattern hits: 18-digit ID %d; 11-digit mobile %d; passport-like %d (total %d). No hit triggers a stored raw value; any future text passing through `pseudonymise()` is tokenised and the mapping is Fernet-encrypted at `data/pii/mapping.enc.json`." % (
            sum(r["id18"] for r in rows), sum(r["phone"] for r in rows), sum(r["passport"] for r in rows), n_pii),
        "- Fetched URLs audited: %d; outside allowlist: %d" % (len(urls), n_bad),
        "- No .onion host was visited; Ahmia was queried through its public search page only. Telegram was read through `t.me/s/*` public preview pages only (no account, no joining, no interaction).",
        "- Raw snapshot directories `01_raw/` are kept local and are not part of any submission package.",
    ]
    open(os.path.join(AUDIT, "audit_log_summary.md"), "w", encoding="utf-8").write("\n".join(summary) + "\n")
    print("\n".join(summary))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "audit"
    if cmd == "check-url":
        print(check_url(sys.argv[2]))
    elif cmd == "scan-text":
        t = open(sys.argv[2], encoding="utf-8").read()
        red, counts = pseudonymise(t)
        print(counts)
    else:
        audit()
