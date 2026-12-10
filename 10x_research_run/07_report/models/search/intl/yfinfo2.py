import yfinance as yf, pickle, pathlib, time
D = pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/search/intl")
syms = "TGLS TROX LAC NG PPTA CRTO TBLA LILA VFF CVEO LIVN DBVT AMRN GNK PANL IBEX CWCO INSW LPG XPRO BITF EU INVZ GAUZ ARBE WPRT OGI PSFE NNOX MREO CNTA EVTL DAVA INDV SQNS EDAP WBX ATAI GLPG EMX ODV ELBM TEO EDN BIOX GRO ATLX VIST BVN SSL SGHC BB OEC VGNT DPC URG UUUU KNOP SNOW SKIL CLLS GNFT IVA WKEY MOLN NTZ MGIC ESLT ARQQ RZLV HUT CIFR WULF IREN AUPH MIST ZYME OCUL BCAB GRRR SPRB PROK HYMC NVA NAK HBM IE CNQ ERO TMC ABAT LTH NEXT SVRE".split()
out = {}
p = D/"yfinfo2.pkl"
keys = ["country","longName","marketCap","currentPrice","regularMarketPrice","totalRevenue","revenueGrowth","grossMargins","operatingMargins","ebitdaMargins","profitMargins","totalCash","totalDebt","freeCashflow","operatingCashflow","enterpriseValue","sharesOutstanding","fiftyTwoWeekHigh","fiftyTwoWeekLow","trailingPE","forwardPE","enterpriseToRevenue","enterpriseToEbitda","earningsGrowth","financialCurrency","quoteType","industry","sector","longBusinessSummary","beta","heldPercentInsiders","numberOfAnalystOpinions","targetMeanPrice","exchange"]
for s in syms:
    for a in range(3):
        try:
            inf = yf.Ticker(s).info; out[s] = {k: inf.get(k) for k in keys}; break
        except Exception: time.sleep(5*(a+1))
    time.sleep(0.25)
p.write_bytes(pickle.dumps(out)); print("done", len(out))
