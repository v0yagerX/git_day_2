import sys, re, html
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_text
def get(cik, acc, doc):
    url=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/{doc}"
    t=sec_text(url) or ''
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t)
    t=re.sub(r'(?s)<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t
if __name__=='__main__':
    cik,acc,doc,out=sys.argv[1:5]
    t=get(cik,acc,doc); open(out,'w').write(t); print(len(t))
