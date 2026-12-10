import json, sys
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
cik='0001158114'
sub=sec_json(f"https://data.sec.gov/submissions/CIK{cik}.json")
r=sub['filings']['recent']
print(sub['name'], sub.get('tickers'), sub.get('exchanges'), sub.get('stateOfIncorporation'), sub.get('addresses',{}).get('business',{}).get('city'))
for i in range(60):
    print(r['filingDate'][i], r['form'][i], r['accessionNumber'][i], r['primaryDocument'][i], r.get('items',[''])[i] if 'items' in r else '')
cf=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json")
json.dump(cf, open('/tmp/claude-0/s/834364320345/scratchpad/search/aaoi_cf.json','w'))
g=cf['facts']['us-gaap']
def show(tag, n=14, unit='USD'):
    if tag not in g: print('MISSING', tag); return
    u=g[tag]['units']
    k=unit if unit in u else list(u)[0]
    vals=[v for v in u[k] if v.get('form') in ('10-Q','10-K')]
    seen={}
    for v in vals:
        key=(v.get('start'),v['end'])
        seen[key]=v
    print('==',tag,k)
    for key in sorted(seen, key=lambda x:(x[1], x[0] or ''))[-n:]:
        v=seen[key]; print(' ',key, v['val'], v['form'], v['fy'], v['fp'], v['filed'])
for t in ['Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','GrossProfit','OperatingIncomeLoss','NetIncomeLoss','ShareBasedCompensation','AllocatedShareBasedCompensationExpense','CashAndCashEquivalentsAtCarryingValue','RestrictedCash','LongTermDebt','LongTermDebtNoncurrent','LongTermDebtCurrent','ConvertibleNotesPayable','ConvertibleDebtNoncurrent','NetCashProvidedByUsedInOperatingActivities','PaymentsToAcquirePropertyPlantAndEquipment','ProceedsFromIssuanceOfCommonStock','StockholdersEquity','InventoryNet','AccountsReceivableNetCurrent','WeightedAverageNumberOfDilutedSharesOutstanding']:
    show(t)
d=cf['facts']['dei']
for k in d:
    if 'Shares' in k:
        for v in d[k]['units']['shares'][-14:]: print(k, v['end'], v['val'], v['form'], v['filed'])
