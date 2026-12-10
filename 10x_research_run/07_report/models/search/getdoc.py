import sys, re, json, html
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json, sec_text
cik, accn = sys.argv[1], sys.argv[2]; pat = sys.argv[3] if len(sys.argv)>3 else 'ex99|ex-99|exhibit99|ex991'
nd = accn.replace('-','')
idx = sec_json(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{nd}/index.json")
items=[i['name'] for i in idx['directory']['item']]
cands=[n for n in items if re.search(pat,n,re.I) and n.lower().endswith(('.htm','.html','.txt'))]
print("files:", items[:30]); print("picked:", cands)
for n in cands[:2]:
    t = sec_text(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{nd}/{n}")
    t = re.sub(r'(?is)<(script|style).*?</\1>','',t); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    fn=f"doc_{cik}_{nd}_{n}.txt"; open(fn,'w').write(t); print("saved",fn,len(t))
