import json, sys
sys.path.insert(0, '.')
from common import sec_json
cf = sec_json("https://data.sec.gov/api/xbrl/companyfacts/CIK0001275014.json")
json.dump(cf, open('/tmp/claude-0/s/834364320345/scratchpad/search/uctt_cf.json','w'))
g = cf['facts'].get('us-gaap',{})
dei = cf['facts'].get('dei',{})
def show(tag, ns=g, unit=None, n=14, forms=None):
    if tag not in ns: print('MISSING', tag); return
    u = ns[tag]['units']
    for k,v in u.items():
        rows = [x for x in v if (forms is None or x['form'] in forms)]
        rows = sorted(rows, key=lambda x:(x['end'], x.get('start','')))
        print('==', tag, k)
        seen=set()
        for x in rows[-n:]:
            key=(x.get('start'),x['end'])
            print(x.get('start'), x['end'], x['val'], x['form'], x['fy'], x['fp'], x['filed'])
show('EntityCommonStockSharesOutstanding', dei, n=16)
for t in ['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','GrossProfit','OperatingIncomeLoss','NetIncomeLoss','ShareBasedCompensation','NetCashProvidedByUsedInOperatingActivities','PaymentsToAcquirePropertyPlantAndEquipment','CashAndCashEquivalentsAtCarryingValue','LongTermDebt','LongTermDebtNoncurrent','ConvertibleNotesPayable','ConvertibleDebtNoncurrent','LongTermDebtCurrent','InventoryNet','WeightedAverageNumberOfDilutedSharesOutstanding','WeightedAverageNumberOfSharesOutstandingBasic','StockholdersEquity','Goodwill','InterestExpense','InterestExpenseNonoperating','LineOfCredit','IncomeTaxExpenseBenefit']:
    show(t, n=10)
