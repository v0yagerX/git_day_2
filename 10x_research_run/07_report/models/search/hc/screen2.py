import sys, json
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import yf_screen_all
from yfinance import EquityQuery as Q
base = [Q("eq", ["sector", "Healthcare"]), Q("btwn", ["intradaymarketcap", 1.3e8, 5.5e9])]
res = {}
for label, extra in [
  ("qgrowth", [Q("gt", ["quarterlyrevenuegrowth.quarterly", 30]), Q("gt", ["totalrevenues.lasttwelvemonths", 1.5e7])]),
  ("ttmgrowth", [Q("gt", ["totalrevenues1yrgrowth.lasttwelvemonths", 30]), Q("gt", ["totalrevenues.lasttwelvemonths", 1.5e7])]),
]:
    try:
        out, total = yf_screen_all(base+extra, label=label)
        print(label, total)
        for q in out: res[q['symbol']] = q
    except Exception as e:
        print(label, "ERR", e)
json.dump(res, open('hc_growth.json','w'), default=str)
print(len(res))
print(sorted(res))
