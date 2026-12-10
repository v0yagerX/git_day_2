import pandas as pd
g=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/g25.pkl').set_index('symbol')
U=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/uni.pkl')
X=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/X.pkl')
g['ftd']=pd.to_datetime(g.firstTradeDateMilliseconds,unit='ms')
G=g[(g.ftd>='2023-01-01')]
G=G.assign(mc=(G.marketCap/1e6).round(0), adv=(G.averageDailyVolume3Month*G.regularMarketPrice/1e6).round(1), dd52=G.regularMarketPrice/G.fiftyTwoWeekHigh-1)
G=G.join(U[['firstpx','vs_first','industry']],how='left')
G=G[~G.index.isin(X.index)]
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
print(len(G)); print(G.sort_values('dd52')[['shortName','exchange','mc','regularMarketPrice','fiftyTwoWeekHigh','dd52','ftd','firstpx','vs_first','industry','adv']].round(2).to_string())
