import json, pathlib, pandas as pd
D=pathlib.Path('/tmp/claude-0/s/834364320345/scratchpad/search/fg/info')
rows=[json.loads(p.read_text()) for p in D.glob('*.json')]
I=pd.DataFrame(rows).set_index('symbol')
df=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/uni.pkl')
X=df.join(I.drop(columns=['industry','marketCap']),how='inner')
X['netcash']=(X.totalCash.fillna(0)-X.totalDebt.fillna(0))/1e6
X['rev']=X.totalRevenue/1e6
X['nc_mc']=X.netcash/X.mc
X.to_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/X.pkl')
pd.set_option('display.width',260); pd.set_option('display.max_rows',500)
bad={'China','Hong Kong','Macau'}
Y=X[~X.country.isin(bad)]
print('China/HK dropped:',(X.country.isin(bad)).sum())
Y=Y[(Y.rev>20)&(Y.revenueGrowth>0.15)]
Y=Y.assign(ipo=Y.ftd>='2023-01-01')
cols=['shortName','country','mc','regularMarketPrice','dd3','ipo','rev','revenueGrowth','grossMargins','operatingMargins','netcash','nc_mc','industry']
print(Y.sort_values('revenueGrowth',ascending=False)[cols].round(2).to_string())
