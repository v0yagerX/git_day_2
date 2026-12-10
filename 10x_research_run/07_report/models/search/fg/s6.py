import pandas as pd
X=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/X.pkl')
pd.set_option('display.width',260); pd.set_option('display.max_rows',500)
bad={'China','Hong Kong','Macau'}
Y=X[~X.country.isin(bad)]
Z=Y[~((Y.rev>20)&(Y.revenueGrowth>0.15))]
Z=Z[(Z.rev>30)]
Z=Z.assign(ipo=Z.ftd>='2023-01-01')
cols=['shortName','country','mc','regularMarketPrice','dd3','ipo','rev','revenueGrowth','grossMargins','operatingMargins','netcash','nc_mc','industry']
print(Z[(Z.ipo)|(Z.nc_mc>0.25)].sort_values('nc_mc',ascending=False)[cols].round(2).to_string())
