"""Shared helpers for the Stage 1 screen: paths, timestamps, rate-limited/cached SEC access,
retrying yfinance screener, and the funnel log."""
import json, time, pathlib, datetime as dt, threading, gzip
import requests

ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data"; DATA.mkdir(exist_ok=True)
CACHE = DATA / "cache"; CACHE.mkdir(exist_ok=True)
FUNNEL = ROOT / "funnel_log.json"
SEC_UA = {"User-Agent": "10x-research-pipeline research-bot@example.com", "Accept-Encoding": "gzip, deflate"}

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")

def funnel(step, **kw):
    log = json.loads(FUNNEL.read_text()) if FUNNEL.exists() else []
    log = [e for e in log if e.get("step") != step]
    log.append({"step": step, "logged_utc": now(), **kw})
    FUNNEL.write_text(json.dumps(log, indent=2, default=str))

# ---------------- SEC (<= ~8 req/s, disk cache) ----------------
_lock = threading.Lock(); _last = [0.0]
def _throttle(min_gap=0.13):
    with _lock:
        wait = _last[0] + min_gap - time.time()
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()

def sec_json(url, cache_name=None, max_age_h=48):
    """GET SEC JSON with throttle, retries, and optional gzip disk cache."""
    if cache_name:
        p = CACHE / (cache_name + ".json.gz")
        if p.exists() and (time.time() - p.stat().st_mtime) < max_age_h * 3600:
            return json.loads(gzip.decompress(p.read_bytes()))
    for a in range(5):
        _throttle()
        try:
            r = requests.get(url, headers=SEC_UA, timeout=40)
            if r.status_code == 404: return None
            if r.status_code in (429, 503): time.sleep(2 * (a + 1)); continue
            r.raise_for_status()
            js = r.json()
            if cache_name: (CACHE / (cache_name + ".json.gz")).write_bytes(gzip.compress(json.dumps(js).encode()))
            return js
        except Exception:
            time.sleep(1.5 * (a + 1))
    return None

def sec_text(url):
    for a in range(4):
        _throttle()
        try:
            r = requests.get(url, headers=SEC_UA, timeout=40)
            if r.status_code == 404: return None
            if r.ok: return r.text
        except Exception: pass
        time.sleep(1.5 * (a + 1))
    return None

# ---------------- yfinance screener with backoff ----------------
LISTED = ["NMS", "NYQ", "NGM", "NCM", "ASE"]
def yf_screen_all(extra, page=250, label=""):
    """Return all quotes for a screener query (region us + listed exchanges + extra)."""
    import yfinance as yf
    from yfinance import EquityQuery as Q
    q = Q("and", [Q("eq", ["region", "us"]), Q("is-in", ["exchange", *LISTED])] + extra)
    out, off, total = [], 0, None
    while True:
        for a in range(6):
            try:
                r = yf.screen(q, size=page, offset=off, sortField="intradaymarketcap", sortAsc=False)
                break
            except Exception as e:
                time.sleep([5, 15, 30, 45, 60, 90][a])
        else:
            raise RuntimeError(f"screen failed {label} offset={off}")
        total = r.get("total", 0); qs = r.get("quotes", [])
        out += qs; off += page
        time.sleep(0.8)
        if off >= total or not qs: break
    return out, total

# ---------------- disk cache for per-ticker yfinance calls ----------------
import pickle, hashlib
def yf_cached(key, fn, max_age_h=24):
    p = CACHE / ("yf_" + hashlib.md5(key.encode()).hexdigest() + ".pkl")
    if p.exists() and (time.time() - p.stat().st_mtime) < max_age_h * 3600:
        return pickle.loads(p.read_bytes())
    v = fn()
    if v is not None: p.write_bytes(pickle.dumps(v))
    return v
