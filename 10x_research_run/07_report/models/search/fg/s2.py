import pandas as pd, numpy as np
px=pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/px_monthly.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv')
g=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/g25.pkl')
raw=raw.set_index('symbol')
win=px.loc['2023-11-01':]
hi3=win.max()
first=px.apply(lambda s: s.first_valid_index())
firstpx=px.apply(lambda s: s.dropna().iloc[0] if s.notna().any() else np.nan)
df=pd.DataFrame({'hi3':hi3,'first':first,'firstpx':firstpx})
df=df.join(raw[['shortName','exchange','marketCap','regularMarketPrice','fiftyTwoWeekHigh','industry','sector','averageDailyVolume3Month','firstTradeDateMilliseconds']],how='inner')
df['ftd']=pd.to_datetime(df.firstTradeDateMilliseconds,unit='ms')
df['dd3']=df.regularMarketPrice/df[['hi3','fiftyTwoWeekHigh']].max(axis=1)-1
df['vs_first']=df.regularMarketPrice/df.firstpx-1
df['mc']=(df.marketCap/1e6).round(0); df['adv']=(df.averageDailyVolume3Month*df.regularMarketPrice/1e6).round(1)
df['g25']=df.index.isin(g.symbol)
EX={'Biotechnology','Banks—Regional','Banks—Diversified','REIT—Diversified','REIT—Healthcare Facilities','REIT—Hotel & Motel','REIT—Industrial','REIT—Mortgage','REIT—Office','REIT—Residential','REIT—Retail','REIT—Specialty','Shell Companies','Insurance—Property & Casualty','Insurance—Life','Insurance—Specialty','Insurance—Diversified','Insurance—Reinsurance','Mortgage Finance','Asset Management','Capital Markets','Oil & Gas E&P'}
df=df[~df.industry.isin(EX)&(df.marketCap.between(1.4e8,5.2e9))]
df.to_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/uni.pkl')
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
cols=['shortName','exchange','mc','regularMarketPrice','hi3','dd3','ftd','vs_first','industry','adv','g25']
A=df[(df.ftd>='2023-01-01')&(df.vs_first<-0.2)]
print('A IPO since 2023, below first month close by >20%:',len(A))
print(A.sort_values('dd3')[cols].to_string())
