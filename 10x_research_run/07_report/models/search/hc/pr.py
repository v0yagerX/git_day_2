import sys, re, json, html
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json, sec_text
tk = sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=48)
f = tk['fields']; m = {r[f.index('ticker')]: r[f.index('cik')] for r in tk['data']}
def strip(h):
    h=re.sub(r'(?is)<(script|style).*?</\1>',' ',h); h=re.sub(r'(?s)<[^>]+>',' ',h); h=html.unescape(h)
    return re.sub(r'\s+',' ',h)
def latest_8k(sym, n=1, since='2026-07-01', items=None, kw=None):
    cik=m[sym]; sub=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
    r=sub['filings']['recent']; out=[]
    for i,form in enumerate(r['form']):
        if form not in ('8-K','6-K') or r['filingDate'][i]<since: continue
        if items and not any(it in (r['items'][i] or '') for it in items): continue
        out.append((r['filingDate'][i], r['accessionNumber'][i], r['items'][i], r['primaryDocument'][i]))
    return cik, out
def exhibits(cik, acc):
    a=acc.replace('-','')
    idx=sec_json(f"https://www.sec.gov/Archives/edgar/data/{cik}/{a}/index.json")
    return [it['name'] for it in idx['directory']['item']]
if __name__=='__main__':
    sym=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'list'
    cik,fl=latest_8k(sym, since=sys.argv[3] if len(sys.argv)>3 else '2026-06-01')
    if mode=='list':
        for x in fl: print(x)
    else:
        acc=mode
        names=exhibits(cik,acc)
        ex=[n for n in names if re.search(r'(ex99|ex-99|exhibit99|d.*ex99|991)',n.lower()) and n.endswith(('.htm','.html'))] or [n for n in names if n.endswith('.htm')]
        for n in ex[:1]:
            t=strip(sec_text(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-','')}/{n}"))
            lim=int(sys.argv[4]) if len(sys.argv)>4 else 6000
            print(n, len(t)); print(t[:lim])
