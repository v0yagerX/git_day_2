import json, sys
sys.path.insert(0, '.')
from common import sec_json
sub = sec_json("https://data.sec.gov/submissions/CIK0001275014.json")
print(sub['name'], sub.get('tickers'), sub.get('exchanges'), sub.get('stateOfIncorporation'), sub.get('addresses',{}).get('business'))
r = sub['filings']['recent']
for i in range(60):
    print(r['filingDate'][i], r['form'][i], r['accessionNumber'][i], r['primaryDocument'][i], r.get('items',[''])[i] if 'items' in r else '')
