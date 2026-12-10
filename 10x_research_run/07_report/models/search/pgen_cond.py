import pandas as pd, numpy as np
p=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
u=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
u=u.drop_duplicates('symbol').set_index('symbol')
hc=set(u.index[u['sector']=='Healthcare'])
cur=p.iloc[-1]
starts=pd.date_range('2011-12-01','2021-09-01',freq='3MS')
res=[]
for s in starts:
    i=p.index.get_loc(s)
    if i<12: continue
    win=p.iloc[i:i+61]
    if len(win)<56: continue
    p0=p.iloc[i]
    hi12=p.iloc[i-12:i+1].max()
    rets=np.log(p.iloc[i-12:i+1]).diff().iloc[1:]
    vol=rets.std()*np.sqrt(12)
    for t in p.columns:
        if t not in hc or t not in u.index: continue
        x0=p0[t]
        if not np.isfinite(x0) or x0<=0: continue
        mc=u.loc[t,'marketCap']
        if not np.isfinite(mc) or not np.isfinite(cur[t]) or cur[t]<=0: continue
        cap0=mc*x0/cur[t]
        if cap0<150e6 or cap0>5e9: continue
        fw=win[t].dropna()
        if len(fw)<55: continue
        r=x0/hi12[t]
        res.append(dict(s=s,t=t,ratio=r,vol=vol[t],touch5=(fw.max()>=5*x0),touch3=(fw.max()>=3*x0),px=x0,cap0=cap0))
df=pd.DataFrame(res)
print('HC all n',len(df),df.touch5.mean())
c=df[(df.vol>=0.6)&(df.ratio>=0.4)&(df.ratio<=0.6)]
print('HC vol>=60% ratio 40-60%: n',len(c),'touch5',round(c.touch5.mean(),3),'touch3',round(c.touch3.mean(),3))
c2=c[(c.cap0>=1e9)&(c.cap0<=3e9)]
print('  ...and cap 1-3B: n',len(c2),round(c2.touch5.mean(),3))
c3=df[(df.vol>=0.6)&(df.cap0>=1e9)&(df.cap0<=3e9)]
print('HC vol>=60% cap 1-3B: n',len(c3),round(c3.touch5.mean(),3))
c4=df[(df.cap0>=1e9)&(df.cap0<=3e9)]
print('HC cap 1-3B: n',len(c4),round(c4.touch5.mean(),3))
for y in sorted(c.s.dt.year.unique()):
    cc=c[c.s.dt.year==y]; print(y,len(cc),round(cc.touch5.mean(),3))
