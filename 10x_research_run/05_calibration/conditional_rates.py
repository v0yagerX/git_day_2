"""Is a >50% P(touch >=5x within 60 months) achievable for ANY ex-ante observable group of US small/mid caps?

Uses the same cached Yahoo monthly adjusted closes as base_rates.py (px_monthly.pkl; 3,285 tickers listed today at
$150M-$10B, 3,282 with prices). Rolling start dates every 3 months are requested from 2011-12 to 2021-09, but a start
needs 36 months of trailing history and the price panel begins 2010-11, so the effective starts are 2013-12 to 2021-09
(32 starts; forward window 60 months, >=55 obs required).
For each (ticker, start) we compute features known AT the start date, then search over single features and
pairwise/triple combinations of feature buckets for the highest forward 5x-touch rate. Every non-empty cell is
searched (n_cells_nonempty); cells with n >= MIN_N are reported (n_cells_tested). Vol and momentum quintile
breakpoints are pooled across all start dates (a minor look-ahead).

Biases:
  * UP - survivorship: only names still listed today at $150M-$10B are in the sample (failures and acquired-cheap names absent);
  * UP - data snooping: the best of ~1,000 cells is reported in-sample;
  * (n) overlapping windows: rolling starts are autocorrelated, so effective n is smaller than shown;
  * DOWN - "touch" is the max of month-end closes, which understates an any-time intramonth touch;
  * DOWN - names that grew past $10B are absent from today's universe.
Start market cap ~= current market cap x (start price / current price) (ignores share-count change, as in base_rates.py).
"""
import itertools, json, pathlib
import numpy as np, pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent
MIN_N = 100
px = pd.read_pickle(ROOT / "px_monthly.pkl")
raw = pd.read_csv(ROOT.parent / "01_screen/data/universe_raw.csv")
mcap_now = raw.set_index("symbol")["marketCap"]
px = px.loc[:, [c for c in px.columns if c in mcap_now.index]]
last = px.ffill().iloc[-1]
lr = np.log(px.where(px > 0)).diff()

rows = []
starts = pd.period_range("2011-12", "2021-09", freq="M")[::3]
idx = px.index.to_period("M")
for sp in starts:
    if sp not in idx: continue
    i0 = idx.get_loc(sp)
    if i0 < 36 or i0 + 60 > len(idx) - 1: continue
    p0 = px.iloc[i0]
    win = px.iloc[i0:i0 + 61]
    trail12 = px.iloc[i0 - 12:i0 + 1]
    trail36 = px.iloc[i0 - 36:i0 + 1]
    vol12 = lr.iloc[i0 - 11:i0 + 1].std() * np.sqrt(12)
    ret12 = p0 / px.iloc[i0 - 12] - 1
    dd36 = p0 / trail36.max() - 1
    nobs = win.notna().sum()
    for t in px.columns:
        a = p0.get(t)
        if not (a > 0) or nobs[t] < 55 or pd.isna(vol12[t]) or pd.isna(ret12[t]) or not (last[t] > 0): continue
        mc0 = mcap_now[t] * a / last[t]
        if not (150e6 <= mc0 <= 5e9): continue
        w = win[t].dropna()
        rows.append((t, str(sp), mc0, a, vol12[t], ret12[t], dd36[t], w.max() / a, w.iloc[-1] / a))

df = pd.DataFrame(rows, columns=["t", "start", "mc0", "p0", "vol12", "ret12", "dd36", "touch", "term"])
df["hit5"] = df.touch >= 5
df["hit10"] = df.touch >= 10
B = {
    "cap": pd.cut(df.mc0, [150e6, 300e6, 1e9, 2e9, 5e9], labels=["150-300M", "300M-1B", "1-2B", "2-5B"]),
    "vol": pd.qcut(df.vol12, 5, labels=[f"volQ{i}" for i in range(1, 6)]),
    "mom": pd.qcut(df.ret12, 5, labels=[f"momQ{i}" for i in range(1, 6)]),
    "dd": pd.cut(df.dd36, [-1.01, -0.8, -0.6, -0.3, 0.001], labels=["dd>80%", "dd60-80%", "dd30-60%", "dd<30%"]),
    "px": pd.cut(df.p0, [0, 5, 15, 50, 1e9], labels=["<$5", "$5-15", "$15-50", ">$50"]),
}
for k, v in B.items(): df[k] = v.astype(str)
overall = {"n_obs": int(len(df)), "n_tickers": int(df.t.nunique()), "n_starts": int(df.start.nunique()),
           "p_touch5": round(df.hit5.mean(), 4), "p_touch10": round(df.hit10.mean(), 4), "p_term5": round((df.term >= 5).mean(), 4)}
cells = []
n_nonempty = 0
keys = list(B)
for r in (1, 2, 3):
    for combo in itertools.combinations(keys, r):
        g = df.groupby(list(combo)).agg(n=("hit5", "size"), p5=("hit5", "mean"), p10=("hit10", "mean"),
                                        pterm5=("term", lambda x: (x >= 5).mean()), uniq=("t", "nunique"))
        n_nonempty += int((g.n > 0).sum())
        for ix, s in g[g.n >= MIN_N].iterrows():
            ix = ix if isinstance(ix, tuple) else (ix,)
            cells.append({"cell": " & ".join(f"{c}={v}" for c, v in zip(combo, ix)), "n": int(s.n), "unique_tickers": int(s.uniq),
                          "p_touch5": round(s.p5, 4), "p_touch10": round(s.p10, 4), "p_term5": round(s.pterm5, 4)})
cells.sort(key=lambda c: -c["p_touch5"])
out = {"method": __doc__.strip(), "min_cell_n": MIN_N, "overall": overall, "n_cells_tested": len(cells), "n_cells_nonempty": n_nonempty,
       "effective_start_range": [df.start.min(), df.start.max()],
       "max_cell_p_touch5": cells[0] if cells else None, "top_20_cells": cells[:20],
       "cells_above_50pct": [c for c in cells if c["p_touch5"] > 0.5],
       "cells_above_25pct": len([c for c in cells if c["p_touch5"] > 0.25])}
(ROOT / "conditional_rates.json").write_text(json.dumps(out, indent=1))
df.to_pickle(ROOT / "cond_obs.pkl")  # per-observation table for survivorship_check.py
print(json.dumps({k: out[k] for k in ["overall", "n_cells_tested", "max_cell_p_touch5", "cells_above_25pct"]}, indent=1))
for c in cells[:12]: print(c)
