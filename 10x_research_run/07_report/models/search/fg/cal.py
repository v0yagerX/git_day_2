import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mcap_now=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
rows=[]
starts=pd.period_range('2011-12','2021-11',freq='M')[::3]  # quarterly start dates
for st in starts:
    s=st.strftime('%Y-%m'); end=(st+60).strftime('%Y-%m')
    p0s=px.loc[s:s]
    if p0s.empty: continue
    p0s=p0s.iloc[0]
    hist=px.loc[(st-36).strftime('%Y-%m'):s]
    win=px.loc[s:end]
    for t in px.columns:
        p0=p0s.get(t)
        if not (p0>0) or t not in mcap_now or not (last.get(t)>0): continue
        mc0=mcap_now[t]*p0/last[t]
        if mc0<150e6 or mc0>5e9: continue
        w=win[t].dropna()
        if len(w)<55: continue
        h=hist[t].dropna()
        nh=len(h)
        hi=h.max() if nh else np.nan
        r=np.log(h).diff().dropna()
        vol=r.std()*np.sqrt(12) if len(r)>=12 else np.nan
        first_obs=px[t].first_valid_index()
        age=(pd.Timestamp(s)-first_obs).days/365.25
        rows.append((s,t,mc0,p0/hi if nh>=12 else np.nan,vol,age,w.max()/p0, p0/h.iloc[0] if nh else np.nan))
df=pd.DataFrame(rows,columns=['start','t','mc0','frac_hi','vol','age','touch','vs_first36'])
df['t5']=df.touch>=5; df['t10']=df.touch>=10
def rep(name,x):
    print(f"{name:60s} n={len(x):6d} names={x.t.nunique():5d} P(touch5)={x.t5.mean():.3f} P(touch10)={x.t10.mean():.3f}")
rep('all $150M-5B',df)
rep('price <=30% of 36m high (down >=70%)',df[df.frac_hi<=0.30])
rep('down >=70% & mc0<1B',df[(df.frac_hi<=0.30)&(df.mc0<1e9)])
rep('down >=70% & mc0 1-5B',df[(df.frac_hi<=0.30)&(df.mc0>=1e9)])
rep('down >=70% & vol>80%',df[(df.frac_hi<=0.30)&(df.vol>0.8)])
rep('down 50-70%',df[(df.frac_hi>0.30)&(df.frac_hi<=0.5)])
rep('listed <3y (young) & below first price*0.6',df[(df.age<3)&(df.vs_first36<0.6)])
rep('listed <3y & down >=70% from high',df[(df.age<3)&(df.frac_hi<=0.30)])
rep('vol 80-120%',df[(df.vol>0.8)&(df.vol<=1.2)])
rep('vol >120%',df[(df.vol>1.2)])
rep('vol 60-80%',df[(df.vol>0.6)&(df.vol<=0.8)])
df.to_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/cal.pkl')
