import sys, json
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
cik=int(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 25
s=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
r=s['filings']['recent']
print(s['name'], s.get('stateOfIncorporation'), s.get('addresses',{}).get('business',{}).get('stateOrCountry'))
for i in range(min(n,len(r['form']))):
    print(r['filingDate'][i], r['form'][i], r['accessionNumber'][i], r['primaryDocument'][i], r.get('items',[''])[i] if 'items' in r else '')
