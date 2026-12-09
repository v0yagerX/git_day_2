"""Outside-view base rate: how often does a US-listed small/mid cap touch >=5x (and >=10x) its starting price
within 60 months? Empirical, from Yahoo monthly adjusted closes for the Stage-1 raw universe (3,300 names that are
listed TODAY at $150M-$10B). Caveats (logged in output): survivorship bias (delisted failures absent -> rate biased UP);
current-cap selection (names that grew past $10B absent -> rate biased DOWN); start market cap approximated as
current mcap x (start price / current price) (ignores share-count change)."""
import json, sys, time, pathlib
import numpy as np, pandas as pd, yfinance as yf
ROOT = pathlib.Path(__file__).resolve().parent
raw = pd.read_csv(ROOT.parent / "01_screen/data/universe_raw.csv")
tick = sorted(set(raw["symbol"].dropna()))
mcap_now = raw.set_index("symbol")["marketCap"].to_dict()
cache = ROOT / "px_monthly.pkl"
if cache.exists():
    px = pd.read_pickle(cache)
else:
    frames = []
    for i in range(0, len(tick), 200):
        b = tick[i:i+200]
        for a in range(4):
            try:
                d = yf.download(b, start="2010-11-01", end="2026-12-01", interval="1mo", auto_adjust=True, progress=False, threads=True)["Close"]
                frames.append(d); break
            except Exception as e:
                time.sleep(10 * (a + 1))
        print("batch", i, file=sys.stderr)
    px = pd.concat(frames, axis=1); px = px.loc[:, ~px.columns.duplicated()]
    px.to_pickle(cache)
last = px.ffill().iloc[-1]
out = {"generated_note": "see module docstring for biases", "n_tickers_with_prices": int(px.notna().any().sum()), "windows": {}}
for start in ["2011-12", "2013-12", "2015-12", "2017-12", "2019-12", "2020-12", "2021-06"]:
    s = px.loc[start:start].iloc[0] if not px.loc[start:start].empty else None
    if s is None: continue
    end = (pd.Period(start) + 60).strftime("%Y-%m")
    win = px.loc[start:end]
    res = {}
    for t in px.columns:
        p0 = s.get(t)
        if not (isinstance(p0, (float, np.floating)) and p0 > 0) or t not in mcap_now or pd.isna(last.get(t)) or last.get(t) <= 0: continue
        mc0 = mcap_now[t] * p0 / last[t]
        w = win[t].dropna()
        if len(w) < 55: continue
        res[t] = (mc0, w.max() / p0, w.iloc[-1] / p0)
    df = pd.DataFrame(res, index=["mc0", "touch", "term"]).T
    band = df[(df.mc0 >= 150e6) & (df.mc0 <= 5e9)]
    def rates(x):
        return {"n": int(len(x)), "touch_ge5x": round(float((x.touch >= 5).mean()), 4), "touch_ge10x": round(float((x.touch >= 10).mean()), 4),
                "terminal_ge5x": round(float((x.term >= 5).mean()), 4), "terminal_ge3x": round(float((x.term >= 3).mean()), 4),
                "median_terminal_multiple": round(float(x.term.median()), 3)}
    out["windows"][f"{start}->{end}"] = {"all_start_caps": rates(df), "start_cap_150M_5B": rates(band),
                                          "start_cap_150M_1B": rates(df[(df.mc0 >= 150e6) & (df.mc0 <= 1e9)])}
    print(start, out["windows"][f"{start}->{end}"]["start_cap_150M_5B"])
(ROOT / "base_rates.json").write_text(json.dumps(out, indent=1))
