import sys, re, html
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_text, sec_json
def get(cik, acc, doc=None):
    a=acc.replace('-','')
    if doc is None:
        idx=sec_json(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/index.json")
        return [i['name'] for i in idx['directory']['item']]
    t=sec_text(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/{doc}")
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t or '')
    t=re.sub(r'(?s)<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t
if __name__=='__main__':
    cik,acc=sys.argv[1],sys.argv[2]
    if len(sys.argv)>3:
        t=get(cik,acc,sys.argv[3]); fn=f"d_{cik}_{acc}_{sys.argv[3]}.txt"; open(fn,'w').write(t); print(fn,len(t))
    else:
        print(get(cik,acc))
