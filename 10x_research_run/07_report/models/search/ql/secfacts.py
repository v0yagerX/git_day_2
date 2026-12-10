import sys, json
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
import pandas as pd
tk=sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange")
m={r[2]:(r[0],r[1],r[3]) for r in tk['data']}
T=sys.argv[1].split(',')
out={}
def series(f,ns,tag,unit,form_filter=None,dur=None):
    try: arr=f['facts'][ns][tag]['units'][unit]
    except KeyError: return []
    return arr
for t in T:
    cik,name,exch=m.get(t,(None,None,None))
    if not cik: print(t,'NO CIK'); continue
    f=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"cf_{cik}")
    res={'cik':cik,'name':name,'exch':exch}
    # shares outstanding (dei)
    so=series(f,'dei','EntityCommonStockSharesOutstanding','shares')
    so=sorted({(x['end'],x['val']) for x in so})
    res['dei_shares']=so[-14:]
    wa=series(f,'us-gaap','WeightedAverageNumberOfDilutedSharesOutstanding','shares')
    # quarterly (duration ~90d)
    q=[]
    for x in wa:
        if 'start' in x:
            dd=(pd.Timestamp(x['end'])-pd.Timestamp(x['start'])).days
            if 80<dd<100: q.append((x['end'],x['val']))
    q=sorted(set(q))
    res['wad_q']=q[-14:]
    out[t]=res
    print(t,cik,name,exch)
    print('  dei so:',so[-8:])
    print('  diluted WASO q:',q[-14:])
json.dump(out,open('/tmp/claude-0/s/834364320345/scratchpad/search/ql/sec_shares.json','w'),indent=1)
