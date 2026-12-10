import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
print(raw.columns.tolist()[:30])
mc=raw.set_index('symbol')['marketCap'].to_dict()
ind=raw.set_index('symbol')['industry'].to_dict() if 'industry' in raw.columns else {}
last=px.ffill().iloc[-1]
lr=np.log(px).diff()
rows=[]
dates=px.index
for i in range(12, len(dates)-60):
    d=dates[i]
    if d.year<2011 or d>pd.Timestamp('2021-11-30'): continue
    if d.month not in (6,12): continue   # semiannual starts to limit overlap
    p0=px.iloc[i]; hist=px.iloc[i-12:i+1]; fwd=px.iloc[i+1:i+61]
    vol=lr.iloc[i-11:i+1].std()*np.sqrt(12)
    hi=hist.max()
    for t in px.columns:
        a=p0.get(t)
        if not (a>0) or t not in mc or not (last.get(t)>0): continue
        mc0=mc[t]*a/last[t]
        if mc0<150e6 or mc0>5e9: continue
        f=fwd[t].dropna()
        if len(f)<55: continue
        rows.append((d,t,mc0,vol[t],a/hi[t],f.max()/a, ind.get(t)))
df=pd.DataFrame(rows,columns=['d','t','mc0','vol','pct_hi','touch','ind'])
df.to_pickle('cond.pkl')
def r(x,lab): print(f"{lab:55s} n={len(x):5d} names={x.t.nunique():4d} P5={ (x.touch>=5).mean():.3f} P10={(x.touch>=10).mean():.3f}")
r(df,'all')
r(df[df.vol>1.0],'vol>100%')
r(df[(df.vol>0.8)&(df.pct_hi<0.4)],'vol>80% & <40% of 12m hi')
r(df[(df.vol>1.0)&(df.pct_hi<0.3)],'vol>100% & <30% of 12m hi')
r(df[(df.vol>1.0)&(df.pct_hi<0.25)],'vol>100% & <25% of 12m hi')
tech=df.ind.isin(['Semiconductors','Semiconductor Equipment & Materials','Communication Equipment','Electronic Components','Computer Hardware','Electrical Equipment & Parts','Scientific & Technical Instruments'])
r(df[tech],'tech hw')
r(df[tech&(df.vol>0.8)],'tech hw vol>80')
r(df[tech&(df.vol>0.8)&(df.pct_hi<0.4)],'tech hw vol>80 & <40% hi')
r(df[(df.mc0>1e9)&(df.vol>1.0)&(df.pct_hi<0.3)],'mc>1B vol>100 <30% hi')
for y in sorted(df.d.dt.year.unique()):
    x=df[(df.d.dt.year==y)&(df.vol>0.8)&(df.pct_hi<0.4)]; 
    if len(x): print(y, len(x), round((x.touch>=5).mean(),3))
