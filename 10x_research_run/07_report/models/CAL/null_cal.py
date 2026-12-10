import numpy as np, pandas as pd, json
R='/home/user/git_day_2/10x_research_run/05_calibration/'
df=pd.read_pickle(R+'cond_obs.pkl'); px=pd.read_pickle(R+'px_monthly.pkl')
last_period=px.index.to_period('M')[-1]
rng=np.random.default_rng(20261209)
def null_rate(sub,nsim=600,mu=0.0):
    hits=sel=hu=0.0
    for _,r in sub.iterrows():
        sig=float(np.clip(r.vol12,0.05,3.0))/np.sqrt(12)
        m=(last_period-pd.Period(r.start,'M')).n
        z=rng.standard_normal((nsim,m)); path=np.cumsum(mu/12-0.5*sig**2+sig*z,axis=1)
        touch=path[:,:60].max(axis=1)>=np.log(5); fin=np.exp(path[:,-1])
        ok=(fin*r.mc0>=150e6)&(fin*r.mc0<=10e9)
        hits+=(touch&ok).sum(); sel+=ok.sum(); hu+=touch.sum()
    return dict(sel=round(hits/max(sel,1),4), unsel=round(hu/(len(sub)*nsim),4), surv=round(sel/(len(sub)*nsim),4))
out={}
cells={'A_cap300M1B_dd60_80_px5_15':df[(df.cap=='300M-1B')&(df.dd=='dd60-80%')&(df.px=='$5-15')],
       'B_A_and_vol27_53':df[(df.cap=='300M-1B')&(df.dd=='dd60-80%')&(df.px=='$5-15')&(df.vol12>=0.27)&(df.vol12<0.534)]}
for k,c in cells.items():
    obs=c.hit5.mean(); n0=null_rate(c,mu=0.0); n10=null_rate(c,mu=0.10)
    infl=[n0['sel']/n0['unsel'], n10['sel']/n10['unsel']]
    out[k]=dict(n=len(c),uniq=int(c.t.nunique()),obs_p5=round(obs,4),obs_p10=round(c.hit10.mean(),4),obs_term5=round((c.term>=5).mean(),4),
                med_vol=round(c.vol12.median(),3),null_mu0=n0,null_mu10=n10,
                adj_p5_range=[round(obs/max(infl),4),round(obs/min(infl),4)])
print(json.dumps(out,indent=1))
json.dump(out,open('null_cal_out.json','w'),indent=1)
