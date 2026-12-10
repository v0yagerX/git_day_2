import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mc=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
rows=[]
for start in ["2011-12","2013-12","2015-12","2017-12","2019-12","2020-12","2021-06"]:
    i0=px.index.get_loc(pd.Timestamp(start+"-01"))
    for t in px.columns:
        p0=px.iloc[i0][t]
        if not(p0>0) or t not in mc or not(last[t]>0): continue
        mc0=mc[t]*p0/last[t]
        if not(150e6<=mc0<=5e9): continue
        hist=px.iloc[max(0,i0-12):i0+1][t].dropna()
        if len(hist)<10: continue
        dd=p0/hist.max()
        fut=px.iloc[i0+1:i0+61][t].dropna()
        if len(fut)<12: continue
        touch=fut.max()/p0
        r=np.log(hist).diff().dropna(); vol=r.std()*np.sqrt(12)
        rows.append(dict(start=start,t=t,dd=dd,touch5=touch>=5,touch10=touch>=10,vol=vol))
d=pd.DataFrame(rows)
print("all", len(d), d.touch5.mean().round(3), d.touch10.mean().round(3))
for lo,hi in [(0,0.15),(0.15,0.3),(0.3,0.5),(0.5,0.7),(0.7,1.01)]:
    s=d[(d.dd>=lo)&(d.dd<hi)]
    print(f"price/12mHigh in [{lo},{hi}) n={len(s)} P5={s.touch5.mean():.3f} P10={s.touch10.mean():.3f}", s.groupby('start').touch5.mean().round(2).to_dict())
s=d[(d.dd<0.3)&(d.vol>0.8)]; print("dd<0.3 & vol>80%", len(s), round(s.touch5.mean(),3))
