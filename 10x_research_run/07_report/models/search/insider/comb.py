import pandas as pd, re
oi=pd.read_pickle('oi_q4.pkl')
def num(s):
    s=str(s).replace('$','').replace(',','').replace('+','')
    try: return float(s)
    except: return None
oi['val']=oi['Value'].map(num); oi['px']=oi['Price'].map(num)
oi['date']=pd.to_datetime(oi['Trade Date'],errors='coerce')
a=oi[['Ticker','Company Name','Insider Name','Title','date','px','val']].rename(columns={'Ticker':'tk','Company Name':'name','Insider Name':'ins','Title':'title'})
a['src']='oi'
s=pd.read_pickle('p_q2q3.pkl')
s=s[s.date>='2026-06-09']
b=pd.DataFrame({'tk':s.ISSUERTRADINGSYMBOL.str.upper().str.strip(),'name':s.ISSUERNAME,'ins':s.owner,'title':s.rel.fillna('')+' '+s.title.fillna(''),'date':s.date,'px':s.px,'val':s.val,'src':'sec'})
d=pd.concat([a,b]); d=d[d.val.notna()&(d.val>0)]
d['insn']=d.ins.str.upper().str.replace(r'[^A-Z ]','',regex=True).str.split().map(lambda x:' '.join(sorted(x)) if isinstance(x,list) else '')
d.to_pickle('allp.pkl')
g=d.groupby('tk').agg(name=('name','first'),n_ins=('insn','nunique'),val=('val','sum'),maxval=('val','max'),first=('date','min'),last=('date','max'),pxmin=('px','min'),pxmax=('px','max')).reset_index()
g=g[(g.n_ins>=3)|(g.maxval>=1e6)]
print(len(g)); g.to_csv('cands_all.csv',index=False)
