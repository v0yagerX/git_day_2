import sys, json, datetime as dt
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
m=sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=72)
fields=m['fields']; idx={r[2]:r for r in m['data']}
ticks=sys.argv[1].split(',')
res={}
for t in ticks:
    r=idx.get(t)
    if not r: print(t,'no CIK'); continue
    cik=r[0]
    cf=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"cf_{cik}", max_age_h=24)
    if not cf: print(t,'no facts'); continue
    pts=[]
    for tax,tag in [('dei','EntityCommonStockSharesOutstanding')]:
        try:
            for u in cf['facts'][tax][tag]['units']['shares']:
                pts.append((u['end'],u['val'],u.get('form'),u.get('filed')))
        except KeyError: pass
    # sum classes on same end date+filed
    agg={}
    for e,v,f,fd in pts:
        agg.setdefault((e,fd),0); agg[(e,fd)]+=v
    s=sorted(agg.items())
    if not s: print(t,'no shares'); continue
    last=s[-1]; lend=dt.date.fromisoformat(last[0][0])
    tgt=lend-dt.timedelta(days=3*365)
    old=min(s,key=lambda x: abs((dt.date.fromisoformat(x[0][0])-tgt).days))
    yrs=(lend-dt.date.fromisoformat(old[0][0])).days/365.25
    cagr=(last[1]/old[1])**(1/yrs)-1 if yrs>0.5 else None
    res[t]=dict(cik=cik,name=r[1],last_end=last[0][0],last_sh=last[1],old_end=old[0][0],old_sh=old[1],yrs=round(yrs,2),cagr=cagr)
    print(f"{t:5s} CIK={cik} {r[1][:30]:30s} last {last[0][0]} {last[1]/1e6:.2f}M | {old[0][0]} {old[1]/1e6:.2f}M | {yrs:.2f}y cagr={cagr if cagr is None else round(cagr,3)}")
json.dump(res,open(sys.argv[2],'w'))
