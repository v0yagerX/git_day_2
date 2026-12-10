import yfinance as yf, pandas as pd, pickle, pathlib, time
D = pathlib.Path("/tmp/claude-0/s/834364320345/scratchpad/search/intl")
x = pd.read_csv(D/"intl.csv")
out = {}
p = D/"yfinfo.pkl"
if p.exists(): out = pickle.loads(p.read_bytes())
keys = ["country","longName","marketCap","currentPrice","regularMarketPrice","totalRevenue","revenueGrowth","grossMargins","operatingMargins","ebitdaMargins","profitMargins","totalCash","totalDebt","freeCashflow","operatingCashflow","enterpriseValue","sharesOutstanding","fiftyTwoWeekHigh","fiftyTwoWeekLow","trailingPE","forwardPE","enterpriseToRevenue","enterpriseToEbitda","earningsGrowth","financialCurrency","quoteType","industry","sector","longBusinessSummary","beta","heldPercentInsiders","numberOfAnalystOpinions","targetMeanPrice"]
for i, s in enumerate(x.symbol):
    if s in out: continue
    for a in range(3):
        try:
            inf = yf.Ticker(s).info
            out[s] = {k: inf.get(k) for k in keys}
            break
        except Exception as e:
            time.sleep(5 * (a + 1))
    if i % 25 == 0:
        p.write_bytes(pickle.dumps(out)); print(i, flush=True)
    time.sleep(0.25)
p.write_bytes(pickle.dumps(out)); print("done", len(out))
