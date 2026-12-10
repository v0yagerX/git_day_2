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
    hist=px.iloc[max(0,i-60):i+1]
    r=np.log(px.iloc[i-12:i+1]).diff().iloc[1:]
    vol=r.std()*np.sqrt(12)
    p0=px.iloc[i]
    hi=hist.max()
    for t in px.columns:
        a=p0[t]
        if not(a>0) or t not in mcap_now or not(last[t]>0): continue
        mc0=mcap_now[t]*a/last[t]
        if mc0<150e6 or mc0>5e9: continue
        w=win[t].dropna()
        if len(w)<55: continue
        rows.append((s,t,mc0,vol[t],a/hi[t],w.max()/a))
df=pd.DataFrame(rows,columns=['s','t','mc0','vol','dd','touch'])
df.to_pickle('cond_df.pkl')
df['hit']=df.touch>=5
print('overall',len(df),df.hit.mean().round(4))
df['vb']=pd.cut(df.vol,[0,.3,.45,.6,.8,10])
df['db']=pd.cut(df.dd,[0,.2,.35,.5,.75,1.01])
print(df.groupby('vb').hit.agg(['mean','count']).round(3))
print(df.groupby('db').hit.agg(['mean','count']).round(3))
print(df.pivot_table(index='vb',columns='db',values='hit',aggfunc='mean').round(3))
print(df.pivot_table(index='vb',columns='db',values='hit',aggfunc='count'))
df['cb']=pd.cut(df.mc0,[150e6,500e6,1e9,2e9,5e9])
print(df.pivot_table(index='vb',columns='cb',values='hit',aggfunc='mean').round(3))
