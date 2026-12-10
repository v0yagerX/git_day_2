import sys, json, datetime as dt
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
tk = sec_json('https://www.sec.gov/files/company_tickers_exchange.json', cache_name='tickers_exchange')
f = tk['fields']; T = {r[2]: dict(zip(f, r)) for r in tk['data']}
def dur(x):
    return (dt.date.fromisoformat(x['end']) - dt.date.fromisoformat(x['start'])).days if 'start' in x else None
def series(facts, tags, ns='us-gaap', unit='USD', q=True):
    for t in tags:
        for n in (ns, 'ifrs-full'):
            node = facts.get('facts', {}).get(n, {}).get(t)
            if not node: continue
            for u, arr in node['units'].items():
                if unit and not u.startswith(unit): continue
                out = {}
                for x in arr:
                    d = dur(x)
                    if q is True and d is not None and 80 <= d <= 100:
                        out[(x['start'], x['end'])] = (x['val'], x['form'], x['filed'])
                    elif q == 'ytd' and d is not None and d > 100:
                        out[(x['start'], x['end'])] = (x['val'], x['form'], x['filed'])
                    elif q is None and d is None:
                        out[x['end']] = (x['val'], x['form'], x['filed'])
                if out: return t, out
    return None, {}
def show(tick, nq=8):
    info = T.get(tick)
    if not info: print(tick, 'NO CIK'); return
    cik = info['cik']
    facts = sec_json(f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json', cache_name=f'cf_{cik}', max_age_h=24)
    sub = sec_json(f'https://data.sec.gov/submissions/CIK{cik:010d}.json', cache_name=f'sub_{cik}', max_age_h=24)
    print('=====', tick, info['name'], 'CIK', cik, info['exchange'], '| state', sub.get('stateOfIncorporation'), '| addr', sub.get('addresses',{}).get('business',{}).get('stateOrCountry'), '| SIC', sub.get('sicDescription'))
    rec = sub['filings']['recent']
    fl = [(rec['form'][i], rec['filingDate'][i], rec['reportDate'][i], rec['accessionNumber'][i]) for i in range(min(len(rec['form']), 400)) if rec['form'][i] in ('10-K','10-Q','20-F','40-F','6-K','10-KT','S-1','S-3','424B5','8-K')]
    print('recent filings:', [(a,b) for a,b,c,d in fl[:14]])
    if not facts: print('no facts'); return
    for lab, tags in [('REV', ['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','RevenueFromContractWithCustomerIncludingAssessedTax','Revenue']),
                      ('COGS', ['CostOfGoodsAndServicesSold','CostOfRevenue','CostOfGoodsSold','CostOfServices','CostOfSales']),
                      ('GP', ['GrossProfit']), ('OPINC', ['OperatingIncomeLoss','ProfitLossFromOperatingActivities']),
                      ('NI', ['NetIncomeLoss','ProfitLoss'])]:
        t, s = series(facts, tags)
        ks = sorted(s, key=lambda k: k[1])[-nq:]
        print(lab, t, ' | '.join(f"{k[1]}:{s[k][0]/1e6:.2f}" for k in ks))
    for lab, tags in [('CASH', ['CashAndCashEquivalentsAtCarryingValue','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents','CashAndCashEquivalents']),
                      ('STINV', ['ShortTermInvestments','AvailableForSaleSecuritiesDebtSecuritiesCurrent','MarketableSecuritiesCurrent']),
                      ('LTDEBT', ['LongTermDebt','LongTermDebtNoncurrent','LongTermDebtCurrent','LinesOfCreditCurrent','ConvertibleNotesPayable','NotesPayable']),
                      ('OPLEASE', ['OperatingLeaseLiability'])]:
        t, s = series(facts, tags, q=None)
        ks = sorted(s)[-4:]
        print(lab, t, ' | '.join(f"{k}:{s[k][0]/1e6:.2f}" for k in ks))
    t, s = series(facts, ['EntityCommonStockSharesOutstanding'], ns='dei', unit='shares', q=None)
    ks = sorted(s)
    print('SHARES dei', ' | '.join(f"{k}:{s[k][0]/1e6:.3f}" for k in ks[-14:]))
    t, s = series(facts, ['WeightedAverageNumberOfDilutedSharesOutstanding'], unit='shares', q=True)
    ks = sorted(s, key=lambda k: k[1])[-13:]
    print('WADIL', ' | '.join(f"{k[1]}:{s[k][0]/1e6:.3f}" for k in ks))
    t, s = series(facts, ['NetCashProvidedByUsedInOperatingActivities'], q='ytd')
    ks = sorted(s, key=lambda k: k[1])[-4:]
    print('OCF ytd', ' | '.join(f"{k[0]}->{k[1]}:{s[k][0]/1e6:.2f}" for k in ks))
for t in sys.argv[1:]:
    try: show(t)
    except Exception as e: print(t, 'ERR', e)
