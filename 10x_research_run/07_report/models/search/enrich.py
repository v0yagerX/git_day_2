import yfinance as yf, json, time, sys
ticks=sys.argv[1].split(',')
out={}
for t in ticks:
    try:
        i=yf.Ticker(t).info
        keys=['shortName','country','exchange','industry','currentPrice','marketCap','totalRevenue','revenueGrowth','grossMargins','operatingMargins','ebitdaMargins','totalCash','totalDebt','sharesOutstanding','enterpriseValue','forwardPE','trailingPE','freeCashflow','operatingCashflow','fiftyTwoWeekHigh','fiftyTwoWeekLow','regularMarketTime','longBusinessSummary']
        out[t]={k:i.get(k) for k in keys}
    except Exception as e:
        out[t]={'err':str(e)[:100]}
    time.sleep(0.3)
json.dump(out,open(sys.argv[2],'w'),default=str)
for t,v in out.items():
    if 'err' in v: print(t,v); continue
    f=lambda x: None if x is None else round(x/1e6,1)
    print(f"{t:5s} {str(v['shortName'])[:28]:28s} {v['country']} px={v['currentPrice']} mc={f(v['marketCap'])} rev={f(v['totalRevenue'])} g={v['revenueGrowth']} gm={v['grossMargins']} om={v['operatingMargins']} cash={f(v['totalCash'])} debt={f(v['totalDebt'])} EV={f(v['enterpriseValue'])} fpe={v['forwardPE']} fcf={f(v['freeCashflow'])}")
