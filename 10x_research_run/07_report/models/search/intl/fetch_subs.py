import sys, json, gzip, pathlib, time
sys.path.insert(0, "/home/user/git_day_2/10x_research_run/01_screen")
from common import sec_json
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
OUT = pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/search/intl/subs"); OUT.mkdir(exist_ok=True)
tk = sec_json("https://www.sec.gov/files/company_tickers_exchange.json")
pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/search/intl/tickers_exchange.json").write_text(json.dumps(tk))
m = {r[2]: r[0] for r in tk["data"]}
u = pd.read_csv("/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv")
u = u[(u.marketCap >= 1.2e8) & (u.marketCap <= 5.5e9)]
rows = []
def get(sym):
    cik = m.get(sym) or m.get(sym.replace("-", "."))
    if cik is None: return sym, None
    p = OUT / f"{cik}.json.gz"
    if p.exists(): return sym, cik
    js = sec_json(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
    if js:
        js.pop("filings", None) if False else None
        p.write_bytes(gzip.compress(json.dumps(js).encode()))
    return sym, cik
with ThreadPoolExecutor(4) as ex:
    res = list(ex.map(get, u.symbol.tolist()))
json.dump(res, open("/tmp/claude-0/s/834364320345/scratchpad/search/intl/sym_cik.json", "w"))
print(len(res), sum(1 for r in res if r[1] is None))
