import requests, pandas as pd, io, time
rows=[]
for page in range(1,15):
    url=("http://openinsider.com/screener?s=&o=&pl=&ph=&ll=&lh=&fd=-1&fdr=10{S}01{S}2026+-+12{S}09{S}2026&td=0&tdr=&fdlyl=&fdlyh=&daysago=&xp=1"
         "&vl=10&vh=&ocl=&och=&sic1=-1&sicl=100&sich=9999&grp=0&nfl=&nfh=&nil=&nih=&nol=&noh=&v2l=&v2h=&oc2l=&oc2h=&sortcol=0&cnt=1000&page=".format(S="%2F")+"%d"%page)
    r=requests.get(url,headers={"User-Agent":"Mozilla/5.0"},timeout=90)
    try:
        t=[x for x in pd.read_html(io.StringIO(r.text)) if 'Ticker' in ''.join(map(str,x.columns))]
    except Exception as e:
        print('err',e); break
    if not t: break
    d=t[0]; print(page,len(d)); rows.append(d)
    if len(d)<1000: break
    time.sleep(2)
df=pd.concat(rows); df.columns=[str(c).replace('\xa0',' ') for c in df.columns]
df.to_pickle('oi_q4.pkl'); print(df.columns.tolist()); print(df.head())
