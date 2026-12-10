import yfinance as yf, pandas as pd, numpy as np, json
t=yf.Ticker('KLIC')
d=t.history(start='2021-09-20',end='2022-10-10',auto_adjust=False)
for dt in ['2021-10-01','2022-09-30']:
    row=d.loc[:dt].iloc[-1]
    print(dt, 'close', round(row['Close'],2))
# EV/EBIT at FY ends
facts={'2021':dict(px=None,dil=63.515,so=61.931,cash=739.79,ebit=412.45,rev=1517.66,ni=367.16),
       '2022':dict(px=None,dil=61.182,so=57.128,cash=775.54,ebit=470.07,rev=1503.62,ni=433.55)}
facts['2021']['px']=d.loc[:'2021-10-01'].iloc[-1]['Close']; facts['2022']['px']=d.loc[:'2022-09-30'].iloc[-1]['Close']
for y,f in facts.items():
    for lab,sh in [('dilWASO',f['dil']),('SO',f['so'])]:
        mc=f['px']*sh; ev=mc-f['cash']
        print(y,lab,'mcap',round(mc),'EV',round(ev),'EV/EBIT',round(ev/f['ebit'],2),'EV/S',round(ev/f['rev'],2),'P/E',round(mc/f['ni'],2))
# recent prices
r=t.history(period='10d',auto_adjust=False)
print(r[['Open','High','Low','Close','Volume']].tail(6))
# own-history touch
m=t.history(start='1999-12-01',end='2026-12-10',interval='1mo',auto_adjust=False)
m=m[['High','Close']].dropna()
m.index=m.index.tz_localize(None) if m.index.tz is not None else m.index
starts=m.loc['2000-01-01':'2021-12-31']
res=[]
for i,(dt,row) in enumerate(starts.iterrows()):
    p0=row['Close']
    fut=m.loc[dt:].iloc[1:61]
    th5=(fut['High']>=5*p0).any(); tc5=(fut['Close']>=5*p0).any()
    th10=(fut['High']>=10*p0).any()
    term=fut['Close'].iloc[-1]/p0 if len(fut)>=60 else np.nan
    res.append((dt.strftime('%Y-%m'),p0,th5,tc5,th10,term))
df=pd.DataFrame(res,columns=['start','p0','touch5_high','touch5_close','touch10_high','term'])
print('n starts',len(df),'touch5 high',df.touch5_high.sum(),round(df.touch5_high.mean()*100,2),'touch5 close',df.touch5_close.sum(),round(df.touch5_close.mean()*100,2),'touch10',df.touch10_high.sum(), 'term>=5', (df.term>=5).sum())
print(df[df.touch5_high][['start','p0','touch5_close','term']].to_string())
print('median terminal', df.term.median())
df.to_csv('own_hist.csv',index=False)
