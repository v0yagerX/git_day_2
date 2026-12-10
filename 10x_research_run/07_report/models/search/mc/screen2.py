import sys, json
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import yf_screen_all
from yfinance import EquityQuery as Q
mc = Q("btwn", ["intradaymarketcap", 45e6, 320e6])
G20 = Q("or", [Q("gt", ["totalrevenues1yrgrowth.lasttwelvemonths", 20]), Q("gt", ["quarterlyrevenuegrowth.quarterly", 25])])
out = {}
for label, extra in {
  "ebitda_pos_g20": [mc, G20, Q("gt", ["grossprofitmargin.lasttwelvemonths", 38]), Q("gt", ["ebitdamargin.lasttwelvemonths", -8]), Q("gt", ["totalrevenues.lasttwelvemonths", 10e6])],
  "ocf_pos_g20": [mc, G20, Q("gt", ["cashfromoperations.lasttwelvemonths", 0]), Q("gt", ["totalrevenues.lasttwelvemonths", 10e6])],
  "ebitda_g": [mc, Q("gt", ["ebitda1yrgrowth.lasttwelvemonths", 50]), Q("gt", ["grossprofitmargin.lasttwelvemonths", 38]), Q("gt", ["ebitdamargin.lasttwelvemonths", 0])],
}.items():
    qs, tot = yf_screen_all(extra, label=label)
    print(label, tot)
    for q in qs:
        out.setdefault(q['symbol'], q).setdefault('_labels', []).append(label)
json.dump(out, open('screen2_raw.json','w'), default=str)
old = json.load(open('screen_raw.json'))
seen=set(json.load(open('/home/user/git_day_2/10x_research_run/06_search/seen_r1.json')))|{'RLX'}
new=[s for s in out if s not in old and s not in seen and (out[s].get('averageDailyVolume3Month') or 0)*(out[s].get('regularMarketPrice') or 0)>=0.4e6]
print(len(out), 'new liquid:', len(new))
print(','.join(new))
