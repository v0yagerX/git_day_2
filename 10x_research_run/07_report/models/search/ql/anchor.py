import pandas as pd, numpy as np, json
d=pd.read_pickle('px10y.pkl')
info=json.load(open('yf_info.json'))
df=pd.read_pickle('cond_df.pkl'); df['hit']=df.touch>=5
def anchor(vol,dd,mc):
    # neighbors: same vol bucket and dd bucket
    vb=[0,.3,.45,.6,.8,10]; db=[0,.2,.35,.5,.75,1.01]; cb=[150e6,1e9,2e9,5e9,1e13]
    def b(x,edges):
        for i in range(len(edges)-1):
            if edges[i]<x<=edges[i+1]: return (edges[i],edges[i+1])
        return (edges[-2],edges[-1])
    v=b(vol,vb); dd_=b(dd,db); c=b(min(mc,4.99e9),cb)
    s=df[(df.vol>v[0])&(df.vol<=v[1])&(df.dd>dd_[0])&(df.dd<=dd_[1])]
    s2=s[(s.mc0>c[0])&(s.mc0<=c[1])]
    return round(s.hit.mean(),3),len(s),round(s2.hit.mean(),3),len(s2)
rows=[]
for t in d.columns:
    c=d[t].dropna()
    m=c.resample('MS').last()
    m.iloc[-1]=c.iloc[-1]
    r=np.log(m.iloc[-13:]).diff().dropna()
    vol=r.std()*np.sqrt(12)
    dvol=np.log(c.iloc[-252:]).diff().std()*np.sqrt(252)
    dd=c.iloc[-1]/m.iloc[-61:].max()
    mc=info[t]['marketCap']
    a=anchor(vol,dd,mc)
    rows.append(dict(t=t,mvol=round(vol,2),dvol=round(dvol,2),dd5y=round(dd,2),mcap_b=round(mc/1e9,2),anchor_vd=a[0],n_vd=a[1],anchor_vdc=a[2],n_vdc=a[3]))
out=pd.DataFrame(rows).sort_values('anchor_vdc',ascending=False)
print(out.to_string()); out.to_csv('anchors.csv',index=False)
