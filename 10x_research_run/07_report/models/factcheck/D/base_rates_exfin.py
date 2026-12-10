# Re-run base_rates.py logic (unchanged) with and without the Stage-1 structural-exclusion industries
import json, numpy as np, pandas as pd, statistics, sys
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
R = '/home/user/git_day_2/10x_research_run'
raw = pd.read_csv(R + '/01_screen/data/universe_raw.csv')
EXCL = {"Asset Management", "Banks—Diversified", "Banks—Regional", "Capital Markets", "Financial Conglomerates",
    "Insurance Brokers", "Insurance—Diversified", "Insurance—Life", "Insurance—Property & Casualty", "Insurance—Reinsurance",
    "Insurance—Specialty", "Mortgage Finance", "Shell Companies",
    "REIT—Diversified", "REIT—Healthcare Facilities", "REIT—Hotel & Motel", "REIT—Industrial", "REIT—Mortgage", "REIT—Office",
    "REIT—Residential", "REIT—Retail", "REIT—Specialty"}
ind = raw.set_index('symbol')['industry'].to_dict()
mcap_now = raw.set_index('symbol')['marketCap'].to_dict()
px = pd.read_pickle(R + '/05_calibration/px_monthly.pkl')
last = px.ffill().iloc[-1]
res_all, res_ex = [], []
for start in ["2011-12", "2013-12", "2015-12", "2017-12", "2019-12", "2020-12", "2021-06"]:
    s = px.loc[start:start].iloc[0]
    end = (pd.Period(start) + 60).strftime("%Y-%m"); win = px.loc[start:end]
    rows = []
    for t in px.columns:
        p0 = s.get(t)
        if not (isinstance(p0, (float, np.floating)) and p0 > 0) or t not in mcap_now or pd.isna(last.get(t)) or last.get(t) <= 0: continue
        mc0 = mcap_now[t] * p0 / last[t]; w = win[t].dropna()
        if len(w) < 55: continue
        rows.append((t, mc0, w.max() / p0))
    df = pd.DataFrame(rows, columns=['t', 'mc0', 'touch']); band = df[(df.mc0 >= 150e6) & (df.mc0 <= 5e9)]
    ex = band[~band.t.map(ind).isin(EXCL)]
    a, e = (band.touch >= 5).mean(), (ex.touch >= 5).mean()
    res_all.append(a); res_ex.append(e)
    print(start, len(band), round(a, 4), len(ex), round(e, 4))
print('median all', round(statistics.median(res_all), 4), 'median ex-structural-exclusions', round(statistics.median(res_ex), 4))
print('mean all', round(np.mean(res_all), 4), 'mean ex', round(np.mean(res_ex), 4))
co = pd.read_pickle(R + '/05_calibration/cond_obs.pkl')
co['excl'] = co.t.map(ind).isin(EXCL)
print('cond_obs all', len(co), round(co.hit5.mean(), 4), '| ex-structural', int((~co.excl).sum()), round(co[~co.excl].hit5.mean(), 4), '| structural only', int(co.excl.sum()), round(co[co.excl].hit5.mean(), 4))
print('min start', co.start.min(), 'n_starts', co.start.nunique())
