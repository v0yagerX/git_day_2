import sys, time, json, pickle, pathlib
import pandas as pd, yfinance as yf
from concurrent.futures import ThreadPoolExecutor
D=pathlib.Path('/tmp/claude-0/s/834364320345/scratchpad/search/fg/info'); D.mkdir(exist_ok=True)
df=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/uni.pkl')
sel=df[((df.dd3<=-0.6)|((df.ftd>='2023-01-01')&(df.vs_first<-0.15)))&(df.adv>=0.8)]
syms=list(sel.index)
print(len(syms),flush=True)
F=['country','longBusinessSummary','revenueGrowth','grossMargins','operatingMargins','ebitdaMargins','profitMargins','totalCash','totalDebt','totalRevenue','sharesOutstanding','marketCap','enterpriseValue','freeCashflow','operatingCashflow','earningsGrowth','fullTimeEmployees','heldPercentInsiders','heldPercentInstitutions','shortPercentOfFloat','currentPrice','industry','website']
def get(s):
    p=D/(s+'.json')
    if p.exists(): return
    for a in range(4):
        try:
            i=yf.Ticker(s).info
            d={k:i.get(k) for k in F}; d['symbol']=s
            p.write_text(json.dumps(d)); return
        except Exception as e:
            time.sleep(5*(a+1))
with ThreadPoolExecutor(4) as ex: list(ex.map(get,syms))
print('done')
