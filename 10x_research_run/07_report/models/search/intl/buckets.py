import pandas as pd, numpy as np
px = pd.read_pickle("/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl")
raw = pd.read_csv("/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv").set_index("symbol")
intl = set(pd.read_csv("intl.csv").symbol) | {"TROX","LAC","NG","CRTO","TBLA","LILA","VFF","DBVT","AMRN","PSFE","OEC"}
last = px.ffill().iloc[-1]
mc_now = raw["marketCap"]
rows = []
starts = pd.period_range("2011-12", "2021-06", freq="6M")
lr = np.log(px).diff()
for st in starts:
    s = str(st)
    if s not in px.index.strftime("%Y-%m"): continue
    i0 = list(px.index.strftime("%Y-%m")).index(s)
    if i0 < 12 or i0 + 60 >= len(px): continue
    p0 = px.iloc[i0]; hi12 = px.iloc[i0-12:i0+1].max(); vol = lr.iloc[i0-11:i0+1].std() * np.sqrt(12)
    fut = px.iloc[i0+1:i0+61]
    for t in px.columns:
        a = p0.get(t)
        if not (a > 0) or t not in mc_now.index or pd.isna(last.get(t)) or not last.get(t) > 0: continue
        w = fut[t].dropna()
        if len(w) < 55: continue
        mc0 = mc_now[t] * a / last[t]
        rows.append((s, t, mc0, a / hi12[t], vol[t], w.max() / a, t in intl))
df = pd.DataFrame(rows, columns=["start","t","mc0","pct_hi","vol","touch","intl"])
df.to_pickle("bucket_rows.pkl")
def rate(x, lab):
    print(f"{lab:70s} n={len(x):5d} names={x.t.nunique():4d} touch5={ (x.touch>=5).mean():.3f} touch10={(x.touch>=10).mean():.3f}")
band = df[(df.mc0>=150e6)&(df.mc0<=5e9)]
rate(band, "all $150M-5B (rolling 6m starts 2011-2021)")
rate(band[band.intl], "intl only")
rate(band[(band.pct_hi<0.25)], "<25% of 12m high")
rate(band[(band.pct_hi<0.25)&(band.mc0<1e9)], "<25% of 12m high, cap<1B")
rate(band[(band.pct_hi<0.25)&(band.mc0<1e9)&(band.vol>0.8)], "<25% hi, cap<1B, vol>80%")
rate(band[(band.pct_hi<0.35)&(band.vol>0.6)&(band.vol<1.0)], "<35% hi, vol 60-100%")
rate(band[(band.pct_hi<0.35)&(band.vol>0.6)&(band.intl)], "<35% hi, vol>60%, intl")
rate(band[(band.pct_hi<0.35)&(band.mc0<1e9)], "<35% hi, cap<1B")
rate(band[(band.pct_hi>=0.35)&(band.pct_hi<0.6)&(band.mc0<1e9)], "35-60% hi, cap<1B")
