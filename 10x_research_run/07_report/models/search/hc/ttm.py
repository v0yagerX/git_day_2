import sys, datetime as dt, json
sys.path.insert(0,'.')
from common import sec_json
tk = sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=48)
f = tk['fields']; m = {r[f.index('ticker')]: r[f.index('cik')] for r in tk['data']}
def series(facts, tags):
    for t in tags:
        d=facts['facts']['us-gaap'].get(t)
        if not d: continue
        q={}; fy={}
        for u,vals in d['units'].items():
            for v in vals:
                if 'start' not in v: continue
                days=(dt.date.fromisoformat(v['end'])-dt.date.fromisoformat(v['start'])).days
                if 80<=days<=100: q[v['end']]=v['val']
                elif 350<=days<=380: fy[v['end']]=v['val']
        if '2026-09-30' in q: return t,q,fy
    return None,{},{}
def ttm(q,fy):
    q=dict(q)
    if '2025-12-31' not in q and '2025-12-31' in fy and all(k in q for k in ['2025-03-31','2025-06-30','2025-09-30']):
        q['2025-12-31']=fy['2025-12-31']-q['2025-03-31']-q['2025-06-30']-q['2025-09-30']
    if '2024-12-31' not in q and '2024-12-31' in fy and all(k in q for k in ['2024-03-31','2024-06-30','2024-09-30']):
        q['2024-12-31']=fy['2024-12-31']-q['2024-03-31']-q['2024-06-30']-q['2024-09-30']
    cur=['2025-12-31','2026-03-31','2026-06-30','2026-09-30']; prev=['2024-12-31','2025-03-31','2025-06-30','2025-09-30']
    t1=sum(q[k] for k in cur) if all(k in q for k in cur) else None
    t0=sum(q[k] for k in prev) if all(k in q for k in prev) else None
    return t1,t0,q
res={}
for s in sys.argv[1:]:
    cik=m[s]; facts=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"cf_{cik}", max_age_h=24)
    _,rq,rfy=series(facts,["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","RevenueFromContractWithCustomerIncludingAssessedTax"])
    _,oq,ofy=series(facts,["OperatingIncomeLoss"])
    _,cq,cfy=series(facts,["CostOfGoodsAndServicesSold","CostOfRevenue","CostOfGoodsSold","CostOfGoodsAndServiceExcludingDepreciationDepletionAndAmortization"])
    rt,r0,rqq=ttm(rq,rfy); ot,_,_=ttm(oq,ofy); ct,_,cqq=ttm(cq,cfy)
    q3=rqq.get('2026-09-30'); q3p=rqq.get('2025-09-30')
    out=dict(ttm_rev=rt and rt/1e6, prior_ttm=r0 and r0/1e6, ttm_growth=(rt/r0-1) if rt and r0 else None,
             q3=q3/1e6, q3_yoy=(q3/q3p-1) if q3p else None, ttm_opinc=ot and ot/1e6, ttm_opm=(ot/rt) if ot is not None and rt else None,
             q3_opm=oq.get('2026-09-30',0)/q3, ttm_gm=(1-ct/rt) if ct and rt else None, q3_gm=(1-cqq.get('2026-09-30')/q3) if cqq.get('2026-09-30') else None)
    res[s]=out
    print(s, {k:(round(v,3) if isinstance(v,float) else v) for k,v in out.items()})
json.dump(res,open('/tmp/claude-0/s/834364320345/scratchpad/search/hc/ttm.json','w'),indent=1)
