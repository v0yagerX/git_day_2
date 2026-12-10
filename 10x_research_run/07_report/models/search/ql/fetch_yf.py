import yfinance as yf, json, datetime, sys
T='ATLC EZPW ENVA NX OLN WHR ALK SLVM APPS ASTH RH WU DXC DNOW RES ADV WGO LOVE JILL HLIT UCTT SEDG ABG IESC CLMT COLL LEGH MXL'.split()
out={}
keys=['longName','currentPrice','regularMarketPrice','regularMarketTime','marketCap','sharesOutstanding','enterpriseValue','totalRevenue','revenueGrowth','grossMargins','operatingMargins','ebitdaMargins','profitMargins','totalCash','totalDebt','trailingPE','forwardPE','priceToBook','bookValue','returnOnEquity','fiftyTwoWeekHigh','fiftyTwoWeekLow','country','industry','targetMeanPrice','numberOfAnalystOpinions','trailingEps','forwardEps','freeCashflow','heldPercentInsiders','shortPercentOfFloat','exchange']
for t in T:
    try:
        i=yf.Ticker(t).info
        out[t]={k:i.get(k) for k in keys}
    except Exception as e:
        out[t]={'err':str(e)}
json.dump(out,open('yf_info.json','w'),indent=1,default=str)
import pandas as pd
df=pd.DataFrame(out).T
df['ts']=pd.to_datetime(df.regularMarketTime,unit='s',errors='coerce')
pd.set_option('display.width',300); pd.set_option('display.max_columns',40)
print(df[['regularMarketPrice','ts','marketCap','totalRevenue','revenueGrowth','grossMargins','operatingMargins','totalCash','totalDebt','trailingPE','forwardPE','priceToBook','returnOnEquity','fiftyTwoWeekHigh','fiftyTwoWeekLow','country']].to_string())
