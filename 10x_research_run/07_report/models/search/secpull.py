import sys, json, datetime as dt
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
m = sec_json("https://www.sec.gov/files/company_tickers_exchange.json", cache_name="tickers_exchange", max_age_h=48)
f = m['fields']; idx={r[f.index('ticker')]:r for r in m['data']}
tks=sys.argv[1].split(",")
res={}
def series(facts, tags, unit='USD', forms=('10-Q','10-K','10-K/A','10-Q/A','20-F','40-F','6-K','8-K')):
    for ns in ('us-gaap','ifrs-full','dei'):
        for t in tags:
            try: u=facts['facts'][ns][t]['units']
            except KeyError: continue
            for uu in ([unit] if unit in u else list(u)):
                return t, u[uu]
    return None, []
for t in tks:
    r=idx.get(t)
    if not r: res[t]='no CIK'; print(t,'no CIK'); continue
    cik=r[f.index('cik')]; name=r[f.index('name')]; ex=r[f.index('exchange')]
    sub=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", cache_name=f"sub_{cik}", max_age_h=12)
    fac=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", cache_name=f"facts_{cik}", max_age_h=12)
    info=dict(cik=cik,name=name,exch=ex, state=sub.get('stateOfIncorporation') if sub else None, addr=(sub or {}).get('addresses',{}).get('business',{}).get('stateOrCountry'), sic=(sub or {}).get('sicDescription'))
    if sub:
        rec=sub['filings']['recent']
        info['recent']=[(rec['form'][i],rec['filingDate'][i],rec['accessionNumber'][i],rec['primaryDocument'][i]) for i in range(min(40,len(rec['form'])))]
    if fac:
        tag,rv=series(fac,['Revenues','RevenueFromContractWithCustomerExcludingAssessedTax','RevenueFromContractWithCustomerIncludingAssessedTax','SalesRevenueNet','Revenue'])
        # quarterly (3-month) values
        q=[x for x in rv if x.get('start') and x.get('end') and 80<(dt.date.fromisoformat(x['end'])-dt.date.fromisoformat(x['start'])).days<100]
        qd={}
        for x in q: qd[(x['start'],x['end'])]=x['val']
        info['rev_tag']=tag
        info['rev_q']=sorted([(k[1],v) for k,v in qd.items()])[-9:]
        ann=[x for x in rv if x.get('start') and 350<(dt.date.fromisoformat(x['end'])-dt.date.fromisoformat(x['start'])).days<380]
        ad={}
        for x in ann: ad[x['end']]=x['val']
        info['rev_a']=sorted(ad.items())[-4:]
        sh=fac['facts'].get('dei',{}).get('EntityCommonStockSharesOutstanding',{}).get('units',{}).get('shares',[])
        shd={}
        for x in sh: shd.setdefault(x['end'],0); shd[x['end']]=max(shd[x['end']],0)+0  # placeholder
        # sum classes per (accn)
        byacc={}
        for x in sh: byacc.setdefault((x['accn'],x['end']),0); byacc[(x['accn'],x['end'])]+=x['val']
        info['shares']=sorted([(k[1],v) for k,v in byacc.items()])[-14:]
        for lab,tags in [('cash',['CashAndCashEquivalentsAtCarryingValue','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents']),('ltd',['LongTermDebt','LongTermDebtNoncurrent','ConvertibleNotesPayable','LongTermDebtAndCapitalLeaseObligations','ConvertibleDebtNoncurrent']),('gp',['GrossProfit']),('oi',['OperatingIncomeLoss']),('sti',['ShortTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesCurrent','MarketableSecuritiesCurrent'])]:
            tg,vv=series(fac,tags)
            if lab in ('gp','oi'):
                qq={}
                for x in vv:
                    if x.get('start') and 80<(dt.date.fromisoformat(x['end'])-dt.date.fromisoformat(x['start'])).days<100: qq[x['end']]=x['val']
                info[lab]=sorted(qq.items())[-5:]
            else:
                pp={}
                for x in vv:
                    if not x.get('start'): pp[x['end']]=x['val']
                info[lab]=(tg,sorted(pp.items())[-3:])
    res[t]=info
    print(t, name, ex, info.get('addr'), info.get('sic'))
    print('  revq', info.get('rev_q'))
    print('  reva', info.get('rev_a'))
    print('  gp', info.get('gp')); print('  oi', info.get('oi'))
    print('  cash', info.get('cash'), 'sti', info.get('sti'), 'ltd', info.get('ltd'))
    print('  shares', info.get('shares')[-8:] if info.get('shares') else None)
json.dump(res, open('/tmp/claude-0/s/834364320345/scratchpad/search/sec_'+sys.argv[2]+'.json','w'), default=str, indent=1)
