import json, sys, time
import yfinance as yf
from concurrent.futures import ThreadPoolExecutor
syms = sys.argv[1].split(',')
out_path = sys.argv[2]
keys = ['shortName','country','sector','industry','marketCap','currentPrice','totalRevenue','revenueGrowth','grossMargins','operatingMargins','ebitdaMargins','profitMargins','totalCash','totalDebt','sharesOutstanding','freeCashflow','operatingCashflow','fullTimeEmployees','averageDailyVolume10Day','averageVolume','heldPercentInsiders','quoteType','exchange','longBusinessSummary']
def get(s):
    for a in range(3):
        try:
            i = yf.Ticker(s).info
            return s, {k: i.get(k) for k in keys}
        except Exception as e:
            time.sleep(3*(a+1))
    return s, None
with ThreadPoolExecutor(6) as ex:
    res = dict(ex.map(get, syms))
json.dump(res, open(out_path,'w'), default=str)
for s,i in res.items():
    if not i: print(s,'NONE'); continue
    f=lambda x: 'na' if x is None else ('%.2f'%x)
    print('%-6s %-28s %-12s %-28s rev=%s g=%s gm=%s om=%s cash=%s debt=%s' % (s,(i['shortName'] or '')[:28],(i['country'] or '')[:12],(i['industry'] or '')[:28], f((i['totalRevenue'] or 0)/1e6), f(i['revenueGrowth']), f(i['grossMargins']), f(i['operatingMargins']), f((i['totalCash'] or 0)/1e6), f((i['totalDebt'] or 0)/1e6)))
