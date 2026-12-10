import pandas as pd
df=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/uni.pkl')
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
cols=['shortName','exchange','mc','regularMarketPrice','hi3','dd3','ftd','industry','adv','g25']
B=df[(df.dd3<=-0.65)&(df.ftd<'2023-01-01')]
print(len(B)); print(B.sort_values('dd3')[cols].to_string())
