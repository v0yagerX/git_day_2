import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mc=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
lr=np.log(px).diff()
rows=[]
dates=px.index
for i,d in enumerate(dates):
    if d < pd.Timestamp('2012-12-01') or d > pd.Timestamp('2021-11-01'): continue
    if d.month not in (3,6,9,12): continue
    hist=px.iloc[max(0,i-24):i+1]
    fut=px.iloc[i+1:i+61]
    p0=px.iloc[i]
    hi=hist.max()
    vol=lr.iloc[max(0,i-12):i+1].std()*np.sqrt(12)
    for t in px.columns:
        a=p0[t]
        if not (a>0) or t not in mc or not (last[t]>0): continue
        f=fut[t].dropna()
        if len(f)<55: continue
        mc0=mc[t]*a/last[t]
        if mc0<150e6 or mc0>5e9: continue
        rows.append((d,t,a/hi[t],vol[t],f.max()/a, mc0))
df=pd.DataFrame(rows,columns=['d','t','dd','vol','touch','mc0'])
def r(x,lab): print(lab,'n=',len(x),'tickers',x.t.nunique(),'p5=',round((x.touch>=5).mean(),3),'p10=',round((x.touch>=10).mean(),3))
r(df,'all')
r(df[(df.dd<=0.3)],'dd<=0.30')
r(df[(df.dd<=0.3)&(df.vol>=0.6)],'dd<=0.30 & vol>=0.6')
r(df[(df.dd<=0.2)&(df.vol>=0.6)],'dd<=0.20 & vol>=0.6')
r(df[(df.dd<=0.2)&(df.vol>=0.5)&(df.mc0>=1e9)],'dd<=0.20 & vol>=0.5 & mc>=1B')
r(df[(df.dd<=0.3)&(df.vol>=0.6)&(df.mc0>=1e9)],'dd<=0.30 & vol>=0.6 & mc>=1B')
r(df[(df.dd<=0.3)&(df.vol>=0.6)&(df.mc0>=1e9)&(df.mc0<=3e9)],'dd<=0.30 & vol>=0.6 & 1-3B')
# dedupe one per ticker (first qualifying)
x=df[(df.dd<=0.3)&(df.vol>=0.6)].sort_values('d').groupby('t').first()
print('first-qualifying per ticker n=',len(x),'p5=',round((x.touch>=5).mean(),3))
m=(df.dd<=0.3)&(df.vol>=0.6)
for y0,y1 in [(2012,2015),(2016,2019),(2020,2020),(2021,2021)]:
    s=df[m&(df.d.dt.year>=y0)&(df.d.dt.year<=y1)]
    r(s,f'{y0}-{y1}')
r(df[m&(df.d.dt.year!=2020)],'excl 2020 starts')
r(df[m&(df.d.dt.year!=2020)&(df.mc0>=1e9)],'excl 2020 starts, mc>=1B')
