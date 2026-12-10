import yfinance as yf, pandas as pd, numpy as np, json, sys, time
tks=sys.argv[1].split(',')
out={}
for t in tks:
    try:
        T=yf.Ticker(t); i=T.info
        h=T.history(period='2y',auto_adjust=False)
        c=h['Close']; r=np.log(c).diff().dropna()
        vol1y=float(r[-252:].std()*np.sqrt(252)) if len(r)>50 else None
        out[t]=dict(name=i.get('shortName'),px=i.get('regularMarketPrice') or i.get('currentPrice'),mcap=i.get('marketCap'),
            rev=i.get('totalRevenue'),revg=i.get('revenueGrowth'),gm=i.get('grossMargins'),om=i.get('operatingMargins'),
            ebitda=i.get('ebitda'),cash=i.get('totalCash'),debt=i.get('totalDebt'),fcf=i.get('freeCashflow'),
            hi52=i.get('fiftyTwoWeekHigh'),lo52=i.get('fiftyTwoWeekLow'),max2y=float(c.max()) if len(c) else None,
            vol1y=vol1y,ins_pct=i.get('heldPercentInsiders'),sector=i.get('sector'),ind=i.get('industry'),country=i.get('country'),
            ev=i.get('enterpriseValue'),fpe=i.get('forwardPE'),last=str(c.index[-1].date()) if len(c) else None)
    except Exception as e:
        out[t]={'err':str(e)}
    time.sleep(0.3)
fn=sys.argv[2]
json.dump(out,open(fn,'w'),indent=1,default=str)
df=pd.DataFrame(out).T
pd.set_option('display.width',300); pd.set_option('display.max_columns',30)
for col in ['mcap','rev','ebitda','cash','debt','fcf','ev']:
    df[col]=pd.to_numeric(df[col],errors='coerce')/1e6
print(df[['px','mcap','rev','revg','gm','om','ebitda','cash','debt','fcf','hi52','lo52','max2y','vol1y','ins_pct','ind','country']].round(3).to_string())
