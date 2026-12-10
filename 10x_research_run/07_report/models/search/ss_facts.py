import sys, json
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
def facts(cik):
    return sec_json(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json')
def series(f, tag, ns='us-gaap', unit=None):
    try: u=f['facts'][ns][tag]['units']
    except KeyError: return []
    unit=unit or list(u.keys())[0]
    return u.get(unit,[])
if __name__=='__main__':
    cik=sys.argv[1]; f=facts(cik); print(f['entityName'])
    sh=series(f,'EntityCommonStockSharesOutstanding','dei')
    seen=set()
    for x in sorted(sh,key=lambda x:x['end']):
        k=(x['end'],x['val'])
        if k in seen: continue
        seen.add(k); print('SH',x['end'],f"{x['val']:,}",x['form'],x['filed'])
    for tag in sys.argv[2:]:
        rows=series(f,tag)
        rows=[r for r in rows if r.get('form') in ('10-K','10-Q','10-K/A')]
        dd={}
        for r in rows:
            dd[(r.get('start'),r['end'])]=r
        for k in sorted(dd, key=lambda k:k[1])[-10:]:
            r=dd[k]; print(tag, k[0], k[1], f"{r['val']/1e6:,.1f}M", r['form'], r['filed'])
