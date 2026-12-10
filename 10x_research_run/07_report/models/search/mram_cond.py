import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mc=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
lr=np.log(px).diff()
vol=lr.rolling(12).std()*np.sqrt(12)
hi12=px.rolling(12).max(); lo12=px.rolling(12).min()
rows=[]
starts=[d for d in px.index if pd.Timestamp('2011-12-01')<=d<=pd.Timestamp('2021-11-30')]
for d in starts[::3]:  # quarterly starts
    i=px.index.get_loc(d)
    win=px.iloc[i+1:i+61]
    if len(win)<55: continue
    p0=px.iloc[i]
    for t in px.columns:
        a=p0[t]
        if not (a>0) or t not in mc or not (last[t]>0): continue
        mc0=mc[t]*a/last[t]
        if not (150e6<=mc0<=1e9): continue
        w=win[t].dropna()
        if len(w)<55: continue
        rows.append((d,t,mc0,vol.iloc[i][t],a/hi12.iloc[i][t],hi12.iloc[i][t]/lo12.iloc[i][t],w.max()/a))
df=pd.DataFrame(rows,columns=['d','t','mc0','vol','dd','runup','touch'])
df.to_pickle('mram_cond.pkl')
def r(x,lab):
    print(f'{lab:60s} n={len(x):6d} names={x.t.nunique():5d} P5={ (x.touch>=5).mean():.3f} P10={(x.touch>=10).mean():.3f} P3={(x.touch>=3).mean():.3f}')
r(df,'all 150M-1B quarterly starts')
r(df[(df.vol>=0.8)&(df.vol<1.4)],'vol 80-140%')
r(df[(df.vol>=0.8)&(df.dd<0.4)],'vol>=80% & px<40% of 12m hi')
r(df[(df.runup>=4)],'12m hi/lo >=4x')
r(df[(df.runup>=4)&(df.dd<0.4)],'12m hi/lo >=4x & px<40% of 12m hi (round-trip)')
r(df[(df.runup>=4)&(df.dd<0.35)&(df.vol>=0.8)],'round-trip & vol>=80% & dd<35%')
r(df[(df.mc0<400e6)&(df.vol>=0.8)&(df.dd<0.4)],'cap<400M & vol>=80% & dd<40%')
# within round-trip, how many re-exceeded prior 12m high?
