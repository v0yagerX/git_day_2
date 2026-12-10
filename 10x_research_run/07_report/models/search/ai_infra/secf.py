import sys, json, datetime as dt
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
m=sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=72)
idx={r[2]:r for r in m['data']}
REV=['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','RevenueFromContractWithCustomerIncludingAssessedTax','SalesRevenueNet']
def units(cf,tag,ns='us-gaap'):
    try: u=cf['facts'][ns][tag]['units']; return u.get('USD') or u.get('shares') or list(u.values())[0]
    except KeyError: return []
def dur(rows, q=True):
    out={}
    for r in rows:
        if 'start' not in r: continue
        d=(dt.date.fromisoformat(r['end'])-dt.date.fromisoformat(r['start'])).days
        out.setdefault((r['start'],r['end'],d), r)
        if r.get('filed','')>out[(r['start'],r['end'],d)].get('filed',''): out[(r['start'],r['end'],d)]=r
    return out
def quarterly(cf, tags):
    best=None
    for t in tags:
        rows=units(cf,t)
        if not rows: continue
        dd=dur(rows)
        if not dd: continue
        lastend=max(k[1] for k in dd)
        if best is None or lastend>best[0]: best=(lastend,t,dd)
    if not best: return None,[]
    _,t,dd=best
    qs={k[1]:(k[0],v['val']) for k,v in dd.items() if 80<=k[2]<=100}
    ann={k[1]:(k[0],v['val']) for k,v in dd.items() if 350<=k[2]<=380}
    nine={k[1]:(k[0],v['val']) for k,v in dd.items() if 260<=k[2]<=285}
    # derive Q4 = annual - 9M with same start
    for e,(s,v) in ann.items():
        if e in qs: continue
        for e9,(s9,v9) in nine.items():
            if s9==s and e9<e:
                qs[e]=(e9,v-v9)
    return t, sorted(qs.items())[-9:]
def inst(cf, tags):
    for t in tags:
        rows=[r for r in units(cf,t) if 'start' not in r]
        if rows:
            r=max(rows,key=lambda r:(r['end'],r.get('filed','')))
            return t,r['end'],r['val']
    return None
def run(t):
    r=idx.get(t)
    if not r: return {'t':t,'err':'no CIK'}
    cik=r[0]
    cf=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"cf_{cik}", max_age_h=24)
    if not cf: return {'t':t,'err':'no facts','cik':cik}
    out={'t':t,'cik':cik,'name':r[1],'exch':r[3]}
    # shares
    pts={}
    for x in units(cf,'EntityCommonStockSharesOutstanding','dei'):
        k=(x['end'],x.get('filed'))
        pts[k]=pts.get(k,0)+x['val']
    s=sorted(pts.items())
    if s:
        last=s[-1]; lend=dt.date.fromisoformat(last[0][0]); tgt=lend-dt.timedelta(days=3*365)
        old=min(s,key=lambda x: abs((dt.date.fromisoformat(x[0][0])-tgt).days))
        yrs=(lend-dt.date.fromisoformat(old[0][0])).days/365.25
        out['sh_last']=(last[0][0],last[1]); out['sh_old']=(old[0][0],old[1])
        out['sh_cagr3']=round((last[1]/old[1])**(1/yrs)-1,4) if yrs>1 else None
    tg,q=quarterly(cf,REV); out['rev_tag']=tg; out['rev_q']=[(e,round(v/1e6,2)) for e,(s,v) in q]
    tg,q=quarterly(cf,['GrossProfit']); out['gp_q']=[(e,round(v/1e6,2)) for e,(s,v) in q]
    tg,q=quarterly(cf,['CostOfRevenue','CostOfGoodsAndServicesSold','CostOfGoodsSold']); out['cogs_q']=[(e,round(v/1e6,2)) for e,(s,v) in q]
    tg,q=quarterly(cf,['OperatingIncomeLoss']); out['oi_q']=[(e,round(v/1e6,2)) for e,(s,v) in q]
    tg,q=quarterly(cf,['NetIncomeLoss']); out['ni_q']=[(e,round(v/1e6,2)) for e,(s,v) in q]
    out['cash']=inst(cf,['CashAndCashEquivalentsAtCarryingValue','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents'])
    out['sti']=inst(cf,['ShortTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesCurrent','MarketableSecuritiesCurrent'])
    out['lti']=inst(cf,['LongTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesNoncurrent','MarketableSecuritiesNoncurrent'])
    out['debt_lt']=inst(cf,['LongTermDebtNoncurrent','LongTermDebt','ConvertibleNotesPayable','ConvertibleDebtNoncurrent','LongTermDebtAndCapitalLeaseObligations'])
    out['debt_cur']=inst(cf,['LongTermDebtCurrent','DebtCurrent','ShortTermBorrowings','LineOfCredit'])
    return out
if __name__=='__main__':
    res=[run(t) for t in sys.argv[1].split(',')]
    for o in res:
        print(json.dumps(o))
    json.dump(res, open(sys.argv[2],'w'))
