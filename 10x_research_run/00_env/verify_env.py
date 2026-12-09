"""Stage 0: verify Python packages and data endpoints. Writes 00_env/env_check.json."""
import json, sys, time, importlib, datetime as dt, pathlib
import requests

OUT = pathlib.Path(__file__).parent / "env_check.json"
UA = {"User-Agent": "10x-research-pipeline research-bot@example.com"}  # SEC requires a UA; generic contact
now = lambda: dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
res = {"run_utc": now(), "python": sys.version.split()[0], "packages": {}, "endpoints": {}}

for p in ["yfinance", "pandas", "numpy", "requests", "bs4", "lxml", "openpyxl"]:
    try:
        m = importlib.import_module(p); res["packages"][p] = getattr(m, "__version__", "ok")
    except Exception as e:
        res["packages"][p] = f"MISSING: {e}"

def probe(name, fn):
    t = time.time()
    try:
        detail = fn(); res["endpoints"][name] = {"ok": True, "detail": detail, "secs": round(time.time() - t, 1), "checked_utc": now()}
    except Exception as e:
        res["endpoints"][name] = {"ok": False, "error": repr(e)[:300], "checked_utc": now()}

def sec(url):
    r = requests.get(url, headers=UA, timeout=30); r.raise_for_status(); return r

probe("sec_company_tickers_exchange", lambda: f"{len(sec('https://www.sec.gov/files/company_tickers_exchange.json').json()['data'])} listed tickers")
probe("sec_xbrl_companyfacts", lambda: f"AAPL us-gaap concepts={len(sec('https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json').json()['facts']['us-gaap'])}")
probe("sec_xbrl_frames", lambda: f"{len(sec('https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2025Q3.json').json()['data'])} filers CY2025Q3 Revenues")
probe("sec_submissions", lambda: f"AAPL recent filings={len(sec('https://data.sec.gov/submissions/CIK0000320193.json').json()['filings']['recent']['form'])}")
probe("sec_full_text_search", lambda: f"hits={sec('https://efts.sec.gov/LATEST/search-index?q=%22remaining%20performance%20obligations%22&forms=10-Q&dateRange=custom&startdt=2026-10-01&enddt=2026-12-08').json()['hits']['total']['value']}")

def yf_checks():
    import yfinance as yf
    from yfinance import EquityQuery as Q
    t = yf.Ticker("AAPL")
    px = t.fast_info["lastPrice"]
    qf = t.quarterly_income_stmt; cf = t.quarterly_cashflow
    ins = t.insider_transactions
    r = yf.screen(Q("and", [Q("eq", ["region", "us"]), Q("btwn", ["intradaymarketcap", 150e6, 10e9])]), size=5)
    return {"aapl_last": round(px, 2), "q_income_cols": len(qf.columns), "q_cashflow_rows": len(cf.index),
            "insider_rows": 0 if ins is None else len(ins), "screener_universe_150M_10B": r.get("total")}
probe("yfinance_quote_fundamentals_screener", yf_checks)

for name, url in [("yahoo_raw_http", "https://query1.finance.yahoo.com/v8/finance/chart/AAPL?range=5d&interval=1d"),
                  ("fmp_api_nokey", "https://financialmodelingprep.com/api/v3/quote/AAPL"),
                  ("polygon_api_nokey", "https://api.polygon.io/v2/aggs/ticker/AAPL/prev"),
                  ("nasdaq_screener_api", "https://api.nasdaq.com/api/screener/stocks?tableonly=true&limit=5")]:
    try:
        r = requests.get(url, headers=UA, timeout=15); res["endpoints"][name] = {"ok": r.ok, "http": r.status_code, "checked_utc": now()}
    except Exception as e:
        res["endpoints"][name] = {"ok": False, "error": repr(e)[:200], "checked_utc": now()}

OUT.write_text(json.dumps(res, indent=2)); print(json.dumps(res, indent=2))
