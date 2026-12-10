import sys
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
tick=sec_json("https://www.sec.gov/files/company_tickers_exchange.json")
cmap={r[2].upper():r[0] for r in tick['data']}
for t in sys.argv[1:]:
    cf=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cmap[t]:010d}.json")
    arr=cf['facts'].get('dei',{}).get('EntityCommonStockSharesOutstanding',{}).get('units',{}).get('shares',[])
    # sum classes by (end, accn)
    from collections import defaultdict
    agg=defaultdict(float)
    for e in arr: agg[(e['end'],e['form'],e['accn'])]+=e['val']
    pts=sorted(set((k[0],v,k[1]) for k,v in agg.items()))
    sel=[p for p in pts if p[0]>='2023-06-01']
    print(t, [(p[0],round(p[1]/1e6,2),p[2]) for p in sel])
