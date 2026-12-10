import pandas as pd
X=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/X.pkl')
U=pd.read_pickle('/tmp/claude-0/s/834364320345/scratchpad/search/fg/uni.pkl')
raw=pd.read_csv('/home/user/git_day_2/10x_research_run/01_screen/data/universe_raw.csv').set_index('symbol')
pd.set_option('display.width',260); pd.set_option('display.max_rows',500)
for t in ['NAVN','VIA','GEMI','PTRN','HNGE','CHYM','ETOR','NTSK','FIGR','KLAR','CRCL','SAIL','WAY','TEM','OS','IBTA','RDDT','ALAB','RBRK','KVYO','CART','BIRK','LOAR','VIK','CAVA','NXT','SLDE','CAI','HTFL','CARL','SI','KMTS','CBLL','KRMN','MIAX','FRMI','LGN','MNTN','BBNX','TTAN','ULS','INGM','SFD','NIQ','MDLN','AMBQ','ZBIO','ASPI','FIG','DKNG']:
    if t in U.index: r=U.loc[t]; print(t, r.shortName, int(r.mc), round(r.regularMarketPrice,2), round(r.dd3,2), str(r.ftd)[:10], round(r.vs_first,2), r.industry, 'inX' if t in X.index else '')
    elif t in raw.index: r=raw.loc[t]; print(t,'RAW-only', r.shortName, round(r.marketCap/1e6), r.industry)
    else: print(t,'-- not in universe')
