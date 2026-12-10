import pandas as pd
X=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/X.pkl')
bad={'China','Hong Kong','Macau'}
Y=X[~X.country.isin(bad)].copy()
Y['peakx']=1/(1+Y.dd3)
Y=Y[(Y.peakx>=3)&(Y.rev>30)&(Y.revenueGrowth>0.1)&(Y.operatingMargins>-0.25)]
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(Y.sort_values('peakx',ascending=False)[['shortName','country','mc','regularMarketPrice','peakx','rev','revenueGrowth','grossMargins','operatingMargins','netcash','nc_mc','industry']].round(2).to_string())
