import sys, json, yfinance as yf, datetime as dt
tks=sys.argv[1].split(',')
out={}
for t in tks:
    try:
        tk=yf.Ticker(t); i=tk.info
        h=tk.history(period='5d')
        px=float(h['Close'].iloc[-1]) if len(h) else i.get('currentPrice')
        ts=str(h.index[-1]) if len(h) else None
        d=dict(name=i.get('shortName'),px=px,ts=ts,mcap=i.get('marketCap'),ev=i.get('enterpriseValue'),rev=i.get('totalRevenue'),revg=i.get('revenueGrowth'),gm=i.get('grossMargins'),om=i.get('operatingMargins'),cash=i.get('totalCash'),debt=i.get('totalDebt'),sh=i.get('sharesOutstanding'),exch=i.get('exchange'),country=i.get('country'),ind=i.get('industry'),hi52=i.get('fiftyTwoWeekHigh'),lo52=i.get('fiftyTwoWeekLow'),ebitda=i.get('ebitda'),fcf=i.get('freeCashflow'))
        out[t]=d
        f=lambda x: f'{x/1e6:,.0f}' if isinstance(x,(int,float)) and x is not None else str(x)
        print(f"{t:6} {str(d['name'])[:28]:28} px={px} mcap={f(d['mcap'])} ev={f(d['ev'])} rev={f(d['rev'])} g={d['revg']} gm={d['gm']} om={d['om']} cash={f(d['cash'])} debt={f(d['debt'])} {d['exch']} {d['country']} 52w {d['lo52']}-{d['hi52']}")
    except Exception as e:
        print(t,'ERR',e)
json.dump(out,open(f'yf_{dt.datetime.now().strftime("%H%M%S")}.json','w'),default=str)
