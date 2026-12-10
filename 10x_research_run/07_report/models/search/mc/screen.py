import sys, json, time
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import yf_screen_all
from yfinance import EquityQuery as Q
mc = Q("btwn", ["intradaymarketcap", 45e6, 320e6])
G = Q("or", [Q("gt", ["totalrevenues1yrgrowth.lasttwelvemonths", 30]), Q("gt", ["quarterlyrevenuegrowth.quarterly", 35])])
qs_all = {}
for label, extra in {
    "gm40": [mc, G, Q("gt", ["grossprofitmargin.lasttwelvemonths", 35])],
    "gm25_40": [mc, G, Q("btwn", ["grossprofitmargin.lasttwelvemonths", 20, 35])],
}.items():
    qs, tot = yf_screen_all(extra, label=label)
    print(label, tot, len(qs))
    for q in qs:
        q['_label'] = label
        qs_all[q['symbol']] = q
json.dump(qs_all, open('/tmp/claude-0/s/834364320345/scratchpad/search/mc/screen_raw.json','w'), default=str)
print(len(qs_all))
