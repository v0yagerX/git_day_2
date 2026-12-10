import sys, json, time
sys.path.insert(0, "/home/user/git_day_2/10x_research_run/01_screen")
from common import yf_screen_all
from yfinance import EquityQuery as Q
inds = ["Semiconductors","Semiconductor Equipment & Materials","Electronic Components","Communication Equipment",
        "Electrical Equipment & Parts","Computer Hardware","Scientific & Technical Instruments","Specialty Industrial Machinery",
        "Building Products & Equipment","Engineering & Construction","Specialty Industrial Machinery"]
out = {}
for ind in dict.fromkeys(inds):
    try:
        qs, tot = yf_screen_all([Q("btwn", ["intradaymarketcap", 120e6, 6e9]), Q("eq", ["industry", ind])], label=ind)
    except Exception as e:
        print(ind, "ERR", e); continue
    print(ind, tot, len(qs))
    for q in qs:
        out[q["symbol"]] = {"ind": ind, "name": q.get("longName") or q.get("shortName"), "mc": q.get("marketCap"),
                            "px": q.get("regularMarketPrice"), "exch": q.get("exchange"), "ts": q.get("regularMarketTime")}
json.dump(out, open("industry_universe.json","w"), indent=1)
print(len(out))
