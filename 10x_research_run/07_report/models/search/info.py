import yfinance as yf, json, time, sys
tk = sys.argv[1].split(",")
out={}
for t in tk:
    try:
        i=yf.Ticker(t).info
        out[t]={k:i.get(k) for k in ['longName','country','marketCap','currentPrice','totalRevenue','revenueGrowth','grossMargins','operatingMargins','ebitdaMargins','totalCash','totalDebt','sharesOutstanding','enterpriseValue','freeCashflow','operatingCashflow','fiftyTwoWeekHigh','fiftyTwoWeekLow','industry','longBusinessSummary','forwardPE','trailingPE','priceToSalesTrailing12Months']}
    except Exception as e:
        out[t]=str(e)[:100]
    time.sleep(0.4)
fn=sys.argv[2]
json.dump(out,open(fn,'w'),indent=1,default=str)
for t,v in out.items():
    if not isinstance(v,dict): print(t,v); continue
    f=lambda x,s=1e6: None if x is None else round(x/s,1)
    print(f"{t:6s} {(v['longName'] or '')[:28]:28s} {v['country']} cap={f(v['marketCap'])} px={v['currentPrice']} rev={f(v['totalRevenue'])} g={v['revenueGrowth']} GM={v['grossMargins']} OM={v['operatingMargins']} cash={f(v['totalCash'])} debt={f(v['totalDebt'])} FCF={f(v['freeCashflow'])} EV={f(v['enterpriseValue'])}")
