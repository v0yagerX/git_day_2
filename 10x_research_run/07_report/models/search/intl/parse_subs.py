import json, gzip, pathlib, pandas as pd
D = pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/search/intl")
tk = json.loads((D/"tickers_exchange.json").read_text())
m = {r[2]: r[0] for r in tk["data"]}
u = pd.read_csv("/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv")
u = u[(u.marketCap >= 1.2e8) & (u.marketCap <= 5.5e9)].copy()
US = set('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY DC PR'.split())
rows = []
for _, r in u.iterrows():
    cik = m.get(r.symbol) or m.get(r.symbol.replace("-", "."))
    if cik is None: continue
    p = D/"subs"/f"{cik}.json.gz"
    if not p.exists(): continue
    js = json.loads(gzip.decompress(p.read_bytes()))
    ba = js.get("addresses", {}).get("business", {}) or {}
    ma = js.get("addresses", {}).get("mailing", {}) or {}
    rec = js.get("filings", {}).get("recent", {})
    forms = rec.get("form", [])[:200]
    fpi = any(f in ("20-F", "40-F", "6-K", "20-F/A", "40-F/A") for f in forms)
    st = ba.get("stateOrCountry"); std = ba.get("stateOrCountryDescription")
    inc = js.get("stateOfIncorporation"); incd = js.get("stateOfIncorporationDescription")
    nonus = (st not in US and st is not None) or fpi
    rows.append(dict(symbol=r.symbol, name=r.longName, exch=r.exchange, mcap=r.marketCap/1e6, price=r.regularMarketPrice,
                     hi52=r.fiftyTwoWeekHigh, lo52=r.fiftyTwoWeekLow, sector=r.sector, industry=r.industry,
                     cik=cik, biz=std or st, inc=incd or inc, fpi=fpi, nonus=nonus, sic=js.get("sicDescription"),
                     lastform=forms[0] if forms else None))
df = pd.DataFrame(rows)
df.to_csv(D/"countries.csv", index=False)
x = df[df.nonus]
print(len(df), len(x))
print(x.biz.value_counts().to_string())
