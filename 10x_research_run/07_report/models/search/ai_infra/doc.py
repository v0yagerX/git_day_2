import sys, re, html
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_text
def get(cik, acc, fn=None):
    a=acc.replace('-','')
    if fn is None:
        idx=sec_text(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/{acc}-index.htm")
        return idx
    t=sec_text(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{a}/{fn}")
    return t
def clean(t):
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t
if __name__=='__main__':
    cik,acc=sys.argv[1],sys.argv[2]
    if len(sys.argv)>3:
        print(clean(get(cik,acc,sys.argv[3])))
    else:
        idx=get(cik,acc)
        for m in re.finditer(r'href="(/Archives/edgar/data/[^"]+)"[^>]*>([^<]+)<',idx): print(m.group(1), m.group(2))
