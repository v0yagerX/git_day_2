import sys, json
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import yf_screen_all
from yfinance import EquityQuery as Q
extra = [Q("eq", ["sector", "Healthcare"]), Q("btwn", ["intradaymarketcap", 1.3e8, 5.5e9])]
out, total = yf_screen_all(extra, label="hc")
print("total", total, len(out))
rows=[]
for q in out:
    rows.append({k:q.get(k) for k in ["symbol","shortName","exchange","marketCap","regularMarketPrice","industry","fullExchangeName"]})
json.dump(out, open('/tmp/claude-0/s/834364320345/scratchpad/search/hc/hc_universe.json','w'), default=str)
for r in rows[:5]: print(r)
print(set(q.get('industry') for q in out))
