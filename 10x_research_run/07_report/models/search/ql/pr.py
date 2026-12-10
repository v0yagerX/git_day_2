import sys, re, json
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json, sec_text
from html import unescape
def latest_ex99(cik, n=1, after='2026-06-01', items='2.02'):
    s=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
    r=s['filings']['recent']
    out=[]
    for i,f in enumerate(r['form']):
        if f=='8-K' and r['filingDate'][i]>=after and items in (r['items'][i] or ''):
            acc=r['accessionNumber'][i].replace('-','')
            idx=sec_json(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/index.json")
            docs=[x['name'] for x in idx['directory']['item']]
            ex=[d for d in docs if re.search(r'ex.?99',d,re.I) and d.endswith(('.htm','.html'))]
            out.append((r['filingDate'][i],acc,ex))
            if len(out)>=n: break
    return out
def text_of(cik,acc,doc):
    h=sec_text(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{doc}")
    t=re.sub(r'<[^>]+>',' ',h); t=unescape(t); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t
if __name__=='__main__':
    cik=int(sys.argv[1]); tag=sys.argv[2]
    L=latest_ex99(cik, n=int(sys.argv[3]) if len(sys.argv)>3 else 1)
    print(L)
    for d,acc,ex in L:
        for e in ex[:1]:
            t=text_of(cik,acc,e)
            p=f'/tmp/claude-0/s/834364320345/scratchpad/search/ql/{tag}_{d}_{e}.txt'
            open(p,'w').write(t); print(p, len(t))
