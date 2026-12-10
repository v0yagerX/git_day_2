import sys, json
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
tags = ['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','RevenueFromContractWithCustomerIncludingAssessedTax','SalesRevenueNet']
res = {}
for per in ['CY2026Q3','CY2025Q3','CY2026Q2','CY2025Q2']:
    res[per] = {}
    for t in tags:
        js = sec_json(f'https://data.sec.gov/api/xbrl/frames/us-gaap/{t}/USD/{per}.json', cache_name=f'mcframe_{t}_{per}')
        if not js: print('none', t, per); continue
        for r in js['data']:
            c = r['cik']
            if c not in res[per] or r['val'] > res[per][c]['val']:
                res[per][c] = {'val': r['val'], 'name': r['entityName'], 'tag': t, 'end': r['end']}
    print(per, len(res[per]))
json.dump(res, open('/tmp/claude-0/s/834364320345/scratchpad/search/mc/frames.json','w'))
