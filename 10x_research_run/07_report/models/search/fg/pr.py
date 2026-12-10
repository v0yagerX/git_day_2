import sys, re, html
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json, sec_text
tick=sec_json("https://www.sec.gov/files/company_tickers_exchange.json")
cmap={r[2].upper():r[0] for r in tick['data']}
t=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'list'
cik=cmap[t]
sub=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
r=sub['filings']['recent']
rows=list(zip(r['form'],r['filingDate'],r['items'],r['accessionNumber'],r['primaryDocument'],r.get('primaryDocDescription',['']*len(r['form']))))
if mode=='list':
    n=int(sys.argv[3]) if len(sys.argv)>3 else 40
    for x in rows[:n]: print(x)
elif mode=='doc':
    # print text of a filing index's documents matching pattern
    acc=sys.argv[3]; pat=sys.argv[4] if len(sys.argv)>4 else 'ex99'
    a=acc.replace('-','')
    idx=sec_json(f"https://www.sec.gov/Archives/edgar/data/{cik}/{a}/index.json")
    for it in idx['directory']['item']:
        print('  file:',it['name'])
    for it in idx['directory']['item']:
        if re.search(pat,it['name'],re.I):
            url=f"https://www.sec.gov/Archives/edgar/data/{cik}/{a}/{it['name']}"
            tx=sec_text(url)
            tx=re.sub(r'<[^>]+>',' ',tx); tx=html.unescape(tx); tx=re.sub(r'[ \t\xa0]+',' ',tx); tx=re.sub(r'\n\s*\n+','\n',tx)
            print('URL',url); s0=int(sys.argv[6]) if len(sys.argv)>6 else 0; print(tx[s0:s0+(int(sys.argv[5]) if len(sys.argv)>5 else 12000)]); break
