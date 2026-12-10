import sys, json, time
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import yf_screen_all
from yfinance import EquityQuery as Q
inds = ["Aerospace & Defense", "Communication Equipment", "Scientific & Technical Instruments", "Electronic Components", "Specialty Chemicals", "Semiconductors", "Software - Application", "Specialty Industrial Machinery", "Computer Hardware", "Electrical Equipment & Parts", "Security & Protection Services","Information Technology Services","Software - Infrastructure","Telecom Services","Metal Fabrication"]
rows=[]
for ind in inds:
    try:
        qs,tot = yf_screen_all([Q("eq",["industry",ind]), Q("btwn",["intradaymarketcap",120e6,6e9])], label=ind)
    except Exception as e:
        print("fail",ind,e); continue
    print(ind, tot)
    for q in qs:
        rows.append(dict(ind=ind, sym=q.get("symbol"), name=q.get("longName") or q.get("shortName"), cap=q.get("marketCap"), px=q.get("regularMarketPrice"), exch=q.get("exchange"), chg52=q.get("fiftyTwoWeekChangePercent"), hi52=q.get("fiftyTwoWeekHigh"), lo52=q.get("fiftyTwoWeekLow")))
    time.sleep(1)
json.dump(rows, open('/tmp/claude-0/s/834364320345/scratchpad/search/ds_screen.json','w'), indent=1)
print(len(rows))
