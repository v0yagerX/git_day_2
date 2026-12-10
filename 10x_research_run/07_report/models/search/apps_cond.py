import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mc=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
lr=np.log(px).diff()
vol=lr.rolling(12).std()*np.sqrt(12)
hi60=px.rolling(60,min_periods=36).max(); lo24=px.rolling(24,min_periods=18).min(); hi12=px.rolling(12).max()
rows=[]
starts=[d for d in px.index if pd.Timestamp('2011-12-01')<=d<=pd.Timestamp('2021-11-30')]
for d in starts[::3]:
    i=px.index.get_loc(d)
    win=px.iloc[i+1:i+61]
    if len(win)<55: continue
    p0=px.iloc[i]
    for t in px.columns:
        a=p0[t]
        if not (a>0) or t not in mc or not (last[t]>0): continue
        mc0=mc[t]*a/last[t]
        if not (150e6<=mc0<=5e9): continue
        w=win[t].dropna()
        if len(w)<55: continue
        rows.append((d,t,mc0,vol.iloc[i][t],a/hi60.iloc[i][t],a/lo24.iloc[i][t],a/hi12.iloc[i][t],w.max()/a))
df=pd.DataFrame(rows,columns=['d','t','mc0','vol','px5h','px24l','px12h','touch'])
def r(x,lab):
    print(f'{lab:70s} n={len(x):6d} names={x.t.nunique():5d} P5={(x.touch>=5).mean():.3f} P10={(x.touch>=10).mean():.3f} P3={(x.touch>=3).mean():.3f}')
r(df,'all 150M-5B')
r(df[df.vol>=0.8],'vol>=0.8')
r(df[(df.px5h<=0.2)],'px/5yhigh<=0.2')
r(df[(df.px5h<=0.2)&(df.vol>=0.8)],'px/5yhigh<=0.2 & vol>=0.8')
m=(df.px5h<=0.2)&(df.vol>=0.8)&(df.px24l>=3)
r(df[m],'px/5yh<=0.2 & vol>=0.8 & px/24mlow>=3')
r(df[m&(df.d.dt.year!=2020)],'  same excl 2020 starts')
r(df[m&(df.mc0>=500e6)&(df.mc0<=2e9)],'  same & cap 0.5-2B')
m2=(df.px5h<=0.25)&(df.vol>=0.7)&(df.px24l>=2.5)&(df.px12h<=0.6)
r(df[m2],'px/5yh<=0.25 & vol>=0.7 & px/24mlow>=2.5 & px/12mhigh<=0.6')
r(df[m2&(df.d.dt.year!=2020)],'  same excl 2020')
x=df[m].sort_values('d').groupby('t').first(); print('first-qualifying per ticker n=',len(x),'P5=',round((x.touch>=5).mean(),3))
x=df[m2].sort_values('d').groupby('t').first(); print('m2 first-qualifying per ticker n=',len(x),'P5=',round((x.touch>=5).mean(),3))
# APPS current metrics in monthly data
a=px['APPS'].dropna(); i=len(px)-1
print('APPS monthly last',a.index[-1],a.iloc[-1],'hi60',hi60['APPS'].iloc[-1],'lo24',lo24['APPS'].iloc[-1],'hi12',hi12['APPS'].iloc[-1],'vol',vol['APPS'].iloc[-1])
print('---- extra')
b=(df.px5h<=0.2)&(df.vol>=0.8)
r(df[b&(df.d.dt.year!=2020)],'px/5yh<=0.2 & vol>=0.8 excl 2020')
r(df[b&(df.d.dt.year!=2020)&(df.mc0>=500e6)],'px/5yh<=0.2 & vol>=0.8 excl 2020 cap>=500M')
r(df[b&(df.d.dt.year!=2020)&(df.px24l>=2)],'px/5yh<=0.2 & vol>=0.8 excl 2020 px24l>=2')
r(df[b&(df.d.dt.year!=2020)&(df.px24l>=2)&(df.mc0>=500e6)],'  + cap>=500M')
for y in range(2012,2022):
    s=df[b&(df.d.dt.year==y)]; 
    if len(s): r(s,f'  base cohort start {y}')
