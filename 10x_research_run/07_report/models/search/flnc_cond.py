import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mc=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
allrows=[]
for start in ["2011-12","2013-12","2015-12","2017-12","2019-12","2020-12","2021-12"]:
    i0=px.index.get_loc(pd.Timestamp(start+"-01"))
    for t in px.columns:
        p0=px.iloc[i0][t]
        if not(p0>0) or t not in mc or not(last[t]>0): continue
        mc0=mc[t]*p0/last[t]
        if not(150e6<=mc0<=5e9): continue
        hist=px.iloc[max(0,i0-12):i0+1][t].dropna()
        if len(hist)<10: continue
        fut=px.iloc[i0+1:i0+61][t].dropna()
        if len(fut)<12: continue
        r=np.log(hist).diff().dropna(); vol=r.std()*np.sqrt(12)
        allrows.append(dict(start=start,t=t,dd=p0/hist.max(),vol=vol,touch=fut.max()/p0,mc0=mc0))
d=pd.DataFrame(allrows)
print("all n",len(d),"P5",round((d.touch>=5).mean(),3),"P10",round((d.touch>=10).mean(),3))
for lo,hi in [(0,0.2),(0,0.3),(0.3,0.5),(0.5,1.01)]:
    s=d[(d.dd>=lo)&(d.dd<hi)]; print(f"dd[{lo},{hi}) n={len(s)} P5={(s.touch>=5).mean():.3f} P10={(s.touch>=10).mean():.3f}")
s=d[(d.dd<0.3)&(d.mc0>=5e8)]; print(f"dd<0.3 & mc0>=500M n={len(s)} P5={(s.touch>=5).mean():.3f}")
s=d[(d.dd<0.3)&(d.mc0>=5e8)&(d.mc0<2e9)]; print(f"dd<0.3 & 500M-2B n={len(s)} P5={(s.touch>=5).mean():.3f}")
print(d[d.dd<0.2].groupby('start').apply(lambda g: pd.Series(dict(n=len(g),p5=(g.touch>=5).mean()))).round(3).to_string())
# GBM driftless touch prob
from math import log, sqrt
from scipy.stats import norm
for sig in [0.6,0.7,0.8,1.0,1.2]:
    T=5; b=log(5); mu=-0.5*sig**2
    p=norm.cdf((-b+mu*T)/(sig*sqrt(T)))+np.exp(2*mu*b/sig**2)*norm.cdf((-b-mu*T)/(sig*sqrt(T)))
    print("GBM martingale sigma",sig,"P(touch 5x, 5y)=",round(p,3))
