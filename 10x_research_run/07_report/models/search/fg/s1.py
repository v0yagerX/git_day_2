import sys; sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import *
from yfinance import EquityQuery as Q
import pandas as pd
mc=Q("btwn",["intradaymarketcap",150e6,5e9])
G=Q("or",[Q("gt",["totalrevenues1yrgrowth.lasttwelvemonths",25]),Q("gt",["quarterlyrevenuegrowth.quarterly",25])])
qs,tot=yf_screen_all([mc,G],label="g25")
print(tot,len(qs))
df=pd.DataFrame(qs)
df.to_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/g25.pkl')
print(df.columns.tolist()[:80])
