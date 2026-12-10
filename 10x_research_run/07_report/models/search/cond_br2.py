import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
mc=raw.set_index('symbol')['marketCap'].to_dict()
last=px.ffill().iloc[-1]
for start in ["2022-06","2022-12","2023-06"]:
    i0=px.index.get_loc(pd.Timestamp(start+"-01")); rows=[]
    for t in px.columns:
        p0=px.iloc[i0][t]
        if not(p0>0) or t not in mc or not(last[t]>0): continue
        mc0=mc[t]*p0/last[t]
        if not(150e6<=mc0<=5e9): continue
        hist=px.iloc[max(0,i0-12):i0+1][t].dropna()
        if len(hist)<10: continue
        fut=px.iloc[i0+1:][t].dropna()
        rows.append(dict(t=t,dd=p0/hist.max(),touch=fut.max()/p0))
    d=pd.DataFrame(rows); n_fwd=len(px)-i0-1
    print(start, "fwd months", n_fwd, "all n",len(d), "P5", round((d.touch>=5).mean(),3))
    for lo,hi in [(0,0.3),(0.3,0.5),(0.5,1.01)]:
        s=d[(d.dd>=lo)&(d.dd<hi)]; print(f"   dd[{lo},{hi}) n={len(s)} P5={(s.touch>=5).mean():.3f}")
    sp=d[d.t.isin(['RKLB','ASTS','RDW','PL','BKSY','SPIR','SATL','LUNR','KTOS','AVAV','MNTS','SPCE','IRDM','VSAT','GSAT','MRCY','DCO','ATRO','KOPN','RCAT','ONDS','UMAC','DPRO','BBAI','LPTH','FEIM','MPTI','GILT','SIDU'])]
    print("   space/defense names:", sp.sort_values('touch',ascending=False).round(2).to_dict('records'))
