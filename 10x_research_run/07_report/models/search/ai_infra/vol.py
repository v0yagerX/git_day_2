import yfinance as yf, numpy as np, json, pandas as pd
syms = "AAOI AXTI MXL SKYT AOSL COHU ICHR UCTT ASYS INTT AEHR NVTS POET BW AMSC PENG MEI LMB SILC QUIK AIP CLFD OPTX VECO CAMT ACLS PSIX POWI DIOD WOLF BELFB ALNT CECO AGX TSSI APLD WULF CIFR IREN PLAB LPTH VSH CEVA GSIT SODI OSS LWLG ALMU".split()
df = yf.download(syms, period="3y", interval="1d", auto_adjust=True, progress=False, threads=True)["Close"]
rows=[]
for s in syms:
    p = df[s].dropna()
    if len(p)<60: rows.append((s,None)); continue
    r = np.log(p).diff().dropna()
    vol1y = r[-252:].std()*np.sqrt(252)
    last = p.iloc[-1]; hi = p[-252:].max(); lo = p[-252:].min()
    ret1y = last/p.iloc[-252] if len(p)>=252 else None
    rows.append((s, dict(last=round(float(last),3), date=str(p.index[-1].date()), vol1y=round(float(vol1y),2), hi52=round(float(hi),2), lo52=round(float(lo),2), pct_of_hi=round(float(last/hi),2), ret1y=None if ret1y is None else round(float(ret1y),2), hi3y=round(float(p.max()),2))))
for s,v in rows: print(s, v)
json.dump(dict(rows), open("vol.json","w"))
