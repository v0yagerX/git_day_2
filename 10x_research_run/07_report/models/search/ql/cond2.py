import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mcap_now=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
rows=[]
idx=px.index
starts=[d for d in idx if d>=pd.Timestamp('2012-06-01') and d<=pd.Timestamp('2021-11-01') and d.month in (6,12)]
for s in starts:
    i=idx.get_loc(s)
    win=px.iloc[i+1:i+61]
    p0=px.iloc[i]
    hi=px.iloc[max(0,i-60):i+1].max()
    lo24=px.iloc[max(0,i-24):i+1].min()
    r=np.log(px.iloc[i-12:i+1].where(px.iloc[i-12:i+1]>0)).diff().iloc[1:]
    vol=r.std()*np.sqrt(12)
    mx=win.max()
    n=win.notna().sum()
    for t in px.columns:
        a=p0[t]
        if not(a>0) or t not in mcap_now or not(last[t]>0) or n[t]<55: continue
        mc0=mcap_now[t]*a/last[t]
        if mc0<150e6 or mc0>5e9: continue
        rows.append((s,t,mc0,vol[t],a/hi[t],a/lo24[t],mx[t]/a))
df=pd.DataFrame(rows,columns=['s','t','mc0','vol','dd','reb','touch'])
df.to_pickle('cond_df2.pkl')
df['hit']=df.touch>=5
df['vb']=pd.cut(df.vol,[0,.45,.6,.8,10]); df['rb']=pd.cut(df.reb,[0,1.3,2,3,100])
print(df.pivot_table(index='vb',columns='rb',values='hit',aggfunc='mean').round(3))
print(df.pivot_table(index='vb',columns='rb',values='hit',aggfunc='count'))
hv=df[(df.vol>0.8)]
hv['db']=pd.cut(hv.dd,[0,.2,.35,.6,1.01])
print(hv.pivot_table(index='db',columns='rb',values='hit',aggfunc='mean').round(3))
print(hv.pivot_table(index='db',columns='rb',values='hit',aggfunc='count'))
