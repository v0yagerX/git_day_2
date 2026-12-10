import sys, json, datetime as dt
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
def facts(cik):
    return sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{int(cik):010d}.json",cache_name=f"cf_{int(cik)}",max_age_h=12)
def series(js,tags,unit='USD',ns=('us-gaap','ifrs-full','dei')):
    for tag in tags:
        for n in ns:
            try: u=js['facts'][n][tag]['units']
            except KeyError: continue
            k=unit if unit in u else list(u)[0]
            return tag,u[k]
    return None,[]
def quarterly(vals):
    # pick 3-month-duration entries
    out={}
    for v in vals:
        if 'start' in v:
            d=(dt.date.fromisoformat(v['end'])-dt.date.fromisoformat(v['start'])).days
            if 80<=d<=100: out[v['end']]=(v['val'],v.get('form'),v.get('filed'))
    return dict(sorted(out.items()))
def instant(vals):
    out={}
    for v in vals:
        if 'start' not in v: out[v['end']]=(v['val'],v.get('form'),v.get('filed'))
    return dict(sorted(out.items()))
def ytd(vals):
    out={}
    for v in vals:
        if 'start' in v:
            out[(v['start'],v['end'])]=(v['val'],v.get('form'),v.get('filed'))
    return dict(sorted(out.items(),key=lambda x:x[0][1]))
def show(cik,n=8):
    js=facts(cik)
    print('##',js.get('entityName'),cik)
    for lab,tags,kind,unit in [
        ('Revenue',['Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','RevenueFromContractWithCustomerIncludingAssessedTax','SalesRevenueNet','Revenue'],'q','USD'),
        ('GrossProfit',['GrossProfit'],'q','USD'),
        ('CostOfRev',['CostOfRevenue','CostOfGoodsAndServicesSold'],'q','USD'),
        ('OpInc',['OperatingIncomeLoss'],'q','USD'),
        ('NetInc',['NetIncomeLoss','ProfitLoss'],'q','USD'),
        ('Cash',['CashAndCashEquivalentsAtCarryingValue','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents','Cash'],'i','USD'),
        ('LTDebt',['LongTermDebt','LongTermDebtNoncurrent','LongTermDebtAndCapitalLeaseObligations','DebtInstrumentCarryingAmount'],'i','USD'),
        ('LTDebtCur',['LongTermDebtCurrent','DebtCurrent'],'i','USD'),
        ('SharesDEI',['EntityCommonStockSharesOutstanding'],'i','shares'),
        ('SharesBS',['CommonStockSharesOutstanding'],'i','shares'),
        ('DilShares',['WeightedAverageNumberOfDilutedSharesOutstanding'],'q','shares'),
        ]:
        tag,vals=series(js,tags,unit)
        if not vals: print(lab,'NA'); continue
        d=quarterly(vals) if kind=='q' else instant(vals)
        items=list(d.items())[-n:]
        print(f"{lab} [{tag}]: "+'; '.join(f"{k}:{v[0]/1e6 if unit=='USD' else v[0]/1e6:.2f}M({v[1]},{v[2]})" for k,v in items))
if __name__=='__main__':
    for c in sys.argv[1:]: show(c)
