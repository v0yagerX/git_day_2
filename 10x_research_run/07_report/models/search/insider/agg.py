import pandas as pd, sys
frames=[]
for q in ['q2','q3']:
    nt=pd.read_csv(f'{q}/NONDERIV_TRANS.tsv',sep='\t',dtype=str,on_bad_lines='skip')
    sub=pd.read_csv(f'{q}/SUBMISSION.tsv',sep='\t',dtype=str,on_bad_lines='skip')
    ro=pd.read_csv(f'{q}/REPORTINGOWNER.tsv',sep='\t',dtype=str,on_bad_lines='skip')
    nt=nt[(nt.TRANS_CODE=='P')]
    nt=nt.merge(sub[['ACCESSION_NUMBER','FILING_DATE','ISSUERCIK','ISSUERNAME','ISSUERTRADINGSYMBOL','DOCUMENT_TYPE']],on='ACCESSION_NUMBER',how='left')
    ro1=ro.groupby('ACCESSION_NUMBER').agg(owner=('RPTOWNERNAME','first'),rel=('RPTOWNER_RELATIONSHIP','first'),title=('RPTOWNER_TITLE','first'),ownercik=('RPTOWNERCIK','first')).reset_index()
    nt=nt.merge(ro1,on='ACCESSION_NUMBER',how='left')
    frames.append(nt)
df=pd.concat(frames)
df['date']=pd.to_datetime(df.TRANS_DATE,format='%d-%b-%Y',errors='coerce')
df['sh']=pd.to_numeric(df.TRANS_SHARES,errors='coerce')
df['px']=pd.to_numeric(df.TRANS_PRICEPERSHARE,errors='coerce')
df['val']=df.sh*df.px
df=df[df.date>='2026-06-01']
df.to_pickle('p_q2q3.pkl')
g=df.groupby(['ISSUERCIK','ISSUERTRADINGSYMBOL']).agg(name=('ISSUERNAME','first'),n_ins=('ownercik','nunique'),val=('val','sum'),maxval=('val','max'),first=('date','min'),last=('date','max'),avgpx=('px','mean')).reset_index()
g=g[(g.n_ins>=3)|(g.maxval>=1e6)]
print(len(g))
g.sort_values('val',ascending=False).to_csv('cands_q2q3.csv',index=False)
