import pandas as pd, numpy as np, json
d=pd.read_pickle('px10y.pkl'); info=json.load(open('yf_info.json'))
df=pd.read_pickle('cond_df2.pkl'); df['hit']=df.touch>=5
def B(x,e):
    for i in range(len(e)-1):
        if e[i]<x<=e[i+1]: return e[i],e[i+1]
    return e[-2],e[-1]
VB=[0,.45,.6,.8,10]; DB=[0,.2,.35,.6,1.01]; RB=[0,1.3,2,3,100]; CB=[150e6,1e9,2e9,1e13]
rows=[]
for t in d.columns:
    c=d[t].dropna(); m=c.resample('MS').last(); m.iloc[-1]=c.iloc[-1]
    vol=np.log(m.iloc[-13:]).diff().dropna().std()*np.sqrt(12)
    dd=c.iloc[-1]/m.iloc[-61:].max(); reb=c.iloc[-1]/m.iloc[-25:].min()
    mc=info[t]['marketCap']
    v,dd_,r=B(vol,VB),B(dd,DB),B(reb,RB)
    s=df[(df.vol>v[0])&(df.vol<=v[1])&(df.dd>dd_[0])&(df.dd<=dd_[1])&(df.reb>r[0])&(df.reb<=r[1])]
    cb=B(mc,CB); s2=s[(s.mc0>cb[0])&(s.mc0<=cb[1])]
    rows.append(dict(t=t,vol=round(vol,2),dd=round(dd,2),reb=round(reb,2),mcap_b=round(mc/1e9,2),p_vdr=round(s.hit.mean(),3),n=len(s),p_vdrc=round(s2.hit.mean(),3) if len(s2) else None,n_c=len(s2)))
o=pd.DataFrame(rows).sort_values('p_vdr',ascending=False); print(o.to_string()); o.to_csv('anchors2.csv',index=False)
