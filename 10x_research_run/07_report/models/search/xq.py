import sys, json, datetime as dt
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
m=sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=72)
idx={r[2]:r for r in m['data']}
TAGS={'rev':['Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','RevenueFromContractWithCustomerIncludingAssessedTax','SalesRevenueNet'],
'gp':['GrossProfit'],'cogs':['CostOfRevenue','CostOfGoodsAndServicesSold'],'oi':['OperatingIncomeLoss'],'ni':['NetIncomeLoss'],
'cash':['CashAndCashEquivalentsAtCarryingValue','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents'],
'sti':['ShortTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesCurrent','MarketableSecuritiesCurrent'],
'ltd':['LongTermDebt','LongTermDebtNoncurrent','ConvertibleNotesPayable','LongTermDebtAndCapitalLeaseObligations','ConvertibleDebtNoncurrent'],
'ltdc':['LongTermDebtCurrent','DebtCurrent'],
'ocf':['NetCashProvidedByUsedInOperatingActivities'],'capex':['PaymentsToAcquirePropertyPlantAndEquipment'],
'dil':['WeightedAverageNumberOfDilutedSharesOutstanding'],'so':['CommonStockSharesOutstanding']}
def facts(cf,tag):
    for tax in ['us-gaap','dei']:
        f=cf['facts'].get(tax,{}).get(tag)
        if f:
            for unit,arr in f['units'].items(): return arr
    return []
t=sys.argv[1]; cik=idx[t][0]
cf=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"cf_{cik}", max_age_h=24)
print(t,cik,idx[t][1])
for k,tags in TAGS.items():
    best={}
    for tag in tags:
        for u in facts(cf,tag):
            s=u.get('start'); e=u['end']
            if s:
                d=(dt.date.fromisoformat(e)-dt.date.fromisoformat(s)).days
                per='Q' if 80<d<100 else ('Y' if 350<d<380 else ('9M' if 260<d<285 else ('6M' if 170<d<190 else None)))
                if per is None: continue
            else: per='I'
            key=(per,e)
            if key not in best or u['filed']>best[key][1]: best[key]=(u['val'],u['filed'],tag,u.get('form'))
        if best and k in('rev','cash','ltd'): pass
    if not best: continue
    items=sorted(best.items(), key=lambda x:x[0][1])
    sel=[i for i in items if i[0][0] in ('Q','I','Y','9M')][-9:]
    print(f" {k:5s}: "+" | ".join(f"{p}{e[:7]} {v/1e6:.1f}" if abs(v)>1e4 else f"{p}{e[:7]} {v}" for (p,e),(v,fd,tg,fm) in sel))
