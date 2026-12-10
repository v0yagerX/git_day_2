# How much does measuring "touch" on month-end closes understate an any-time (daily/continuous) touch?
import math, numpy as np, pandas as pd
df = pd.read_pickle('/home/user/git_day_2/10x_research_run/05_calibration/cond_obs.pkl')
print('obs', len(df), 'median vol12 all', round(df.vol12.median(),3))
cell = df[(df.cap=='150-300M')&(df.dd=='dd>80%')&(df.px=='<$5')]
print('top cell median vol12', round(cell.vol12.median(),3))
def ncdf(x): return 0.5*math.erfc(-x/math.sqrt(2))
def p_cont(mu, s, T=5, B=math.log(5)):
    nu = mu - s*s/2; sd = s*math.sqrt(T)
    return ncdf((-B+nu*T)/sd) + math.exp(2*nu*B/s**2)*ncdf((-B-nu*T)/sd)
rng = np.random.default_rng(1)
for s in [0.45, 0.6, 0.86]:
    for mu in [0.0, 0.10]:
        n=20000; steps=252*5
        dt=1/252
        z = rng.standard_normal((n, steps))
        lp = np.cumsum((mu-0.5*s*s)*dt + s*math.sqrt(dt)*z, axis=1)
        daily = (lp.max(axis=1) >= math.log(5)).mean()
        monthly = (lp[:, 20::21].max(axis=1) >= math.log(5)).mean()
        print(f"sigma={s} mu={mu}: monthly-close {monthly:.4f}  daily-close {daily:.4f}  continuous {p_cont(mu,s):.4f}  ratio cont/monthly {p_cont(mu,s)/monthly:.2f}  daily/monthly {daily/monthly:.2f}")
