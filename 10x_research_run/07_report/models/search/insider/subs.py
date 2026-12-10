import sys
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
cik=int(sys.argv[1]); forms=sys.argv[2].split(',') if len(sys.argv)>2 else None; n=int(sys.argv[3]) if len(sys.argv)>3 else 25
js=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
r=js['filings']['recent']
print(js['name'], js.get('tickers'), js.get('stateOfIncorporation'), js.get('addresses',{}).get('business',{}).get('stateOrCountryDescription'))
c=0
for i in range(len(r['form'])):
    if forms and r['form'][i] not in forms: continue
    print(r['filingDate'][i], r['form'][i], r['accessionNumber'][i], r['primaryDocument'][i], r.get('items',[''])[i] if 'items' in r else '', r['primaryDocDescription'][i])
    c+=1
    if c>=n: break
