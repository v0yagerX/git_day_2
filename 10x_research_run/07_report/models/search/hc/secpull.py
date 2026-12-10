import sys, json, datetime as dt
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
tk = sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=48)
f = tk['fields']; m = {r[f.index('ticker')]: (r[f.index('cik')], r[f.index('exchange')], r[f.index('name')]) for r in tk['data']}
REV = ["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","RevenueFromContractWithCustomerIncludingAssessedTax","ProductSalesNet" ,"SalesRevenueNet"]
def q_series(facts, tags, unit="USD"):
    best=None
    for ns in ("us-gaap","ifrs-full"):
        for t in tags:
            d = facts.get('facts',{}).get(ns,{}).get(t)
            if not d: continue
            for u,vals in d['units'].items():
                if u!=unit and not (unit=="USD" and u.startswith("USD")): continue
                qs={}
                for v in vals:
                    if 'start' in v:
                        days=(dt.date.fromisoformat(v['end'])-dt.date.fromisoformat(v['start'])).days
                        if 80<=days<=100: qs[v['end']]=(v['val'],v['form'],v['filed'],v['start'])
                        elif 350<=days<=380: qs['FY'+v['end']]=(v['val'],v['form'],v['filed'],v['start'])
                if qs and (best is None or max(k.lstrip('FY') for k in qs) > max(k.lstrip('FY') for k in best[1])):
                    best=(t,qs)
    return best
def inst(facts, tags, ns="us-gaap", unit="USD"):
    for t in tags:
        d = facts.get('facts',{}).get(ns,{}).get(t)
        if not d: continue
        for u,vals in d['units'].items():
            pts=sorted({(v['end'],v['val'],v.get('form'),v.get('filed')) for v in vals if 'start' not in v})
            if pts: return t, pts[-6:]
    return None
def run(sym):
    cik, exch, name = m[sym]
    facts = sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"cf_{cik}", max_age_h=24)
    print("=====", sym, name, exch, "CIK", cik)
    if not facts: print("no facts"); return
    r = q_series(facts, REV)
    if r:
        t,qs=r
        ks=sorted(qs, key=lambda k:k.lstrip('FY'))[-12:]
        print(" rev tag",t)
        for k in ks: print("   ",k, round(qs[k][0]/1e6,2), qs[k][1], qs[k][2], 'start',qs[k][3])
    for lab,tags in [("gp",["GrossProfit"]),("opinc",["OperatingIncomeLoss"]),("ni",["NetIncomeLoss"]),("cogs",["CostOfGoodsAndServicesSold","CostOfRevenue","CostOfGoodsSold"])]:
        r=q_series(facts,tags)
        if r:
            t,qs=r; ks=sorted([k for k in qs if not k.startswith('FY')])[-5:]
            print(" ",lab,t,[(k,round(qs[k][0]/1e6,2)) for k in ks])
    for lab,tags in [("cash",["CashAndCashEquivalentsAtCarryingValue","CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"]),("stinv",["ShortTermInvestments","AvailableForSaleSecuritiesDebtSecuritiesCurrent","MarketableSecuritiesCurrent"]),("ltinv",["LongTermInvestments","AvailableForSaleSecuritiesDebtSecuritiesNoncurrent","MarketableSecuritiesNoncurrent"]),("debt",["LongTermDebt","LongTermDebtNoncurrent","ConvertibleNotesPayable","LongTermDebtCurrent","ConvertibleDebtNoncurrent","NotesPayable"])]:
        r=inst(facts,tags)
        if r: print(" ",lab,r[0],[(p[0],round(p[1]/1e6,2)) for p in r[1][-3:]])
    r=inst(facts,["EntityCommonStockSharesOutstanding"],ns="dei",unit="shares")
    d=facts['facts'].get('dei',{}).get('EntityCommonStockSharesOutstanding')
    if d:
        pts=sorted({(v['end'],v['val'],v['form'],v['filed']) for u in d['units'].values() for v in u})
        sel=[p for p in pts if p[0]>='2022-09-01']
        print("  dei shares:",[(p[0],round(p[1]/1e6,2),p[2]) for p in sel][-14:])
    r=q_series(facts,["WeightedAverageNumberOfDilutedSharesOutstanding","WeightedAverageNumberOfSharesOutstandingBasic"],unit="shares")
    if r:
        t,qs=r; ks=sorted([k for k in qs if not k.startswith('FY')])
        print("  wtd shares:",[(k,round(qs[k][0]/1e6,2)) for k in ks][-14:])
for s in sys.argv[1:]:
    try: run(s)
    except Exception as e: print(s,"ERR",e)
