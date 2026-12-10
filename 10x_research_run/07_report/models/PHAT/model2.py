import json, importlib.util, math
spec = importlib.util.spec_from_file_location('m', '/tmp/claude-0/s/834364320345/scratchpad/PHAT/model.py')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
# Bear with $75M raise at $2.50 in 2028
rows, y3, y5 = m.run('bear', rev=[430,490,505,320,110], gm=[0.79,0.79,0.79,0.74,0.62], opex=[250,255,255,200,120], sbc=[24,22,20,15,10],
                miles=[0,20,0,0,0], dil=0.04, ev_mult_y3=1.2, metric_y3='ebitda', ev_mult_y5=0.5, metric_y5='rev', raise_2028=75, raise_px=2.50)
for r in rows: print(r)
# bear equity using PV of RIF remaining (paid by 12/31/2037 minimum; 10% discount)
for idx, yr, evmult, metric in [(2, 2029, 1.2, 'ebitda'), (4, 2031, 0.5, 'rev')]:
    r = rows[idx]; yrs = 2037 - yr
    pv_rif = r['rif_rem'] / (1.10**yrs)
    ev = evmult * (r['ebitda'] if metric=='ebitda' else r['rev'])
    eq = ev + r['cash'] - r['tl'] - (3.5 if r['tl']>0 else 0) - pv_rif
    print(yr, 'EV', round(ev,1), 'cash', r['cash'], 'PV RIF', round(pv_rif,1), 'equity', round(eq,1), 'per sh', round(eq/r['shares'],2), 'x', round(eq/r['shares']/5.25,2), 'shares', r['shares'])
# ---- supporting metrics ----
rev_q = {'Q4-24':29.664,'Q1-25':28.519,'Q2-25':39.503,'Q3-25':49.504,'Q4-25':57.584,'Q1-26':58.301,'Q2-26':74.274,'Q3-26':84.722}
op_q  = {'Q4-24':-59.417,'Q1-25':-78.863,'Q2-25':-59.924,'Q3-25':-15.271,'Q4-25':-5.928,'Q1-26':-15.477,'Q2-26':-3.965,'Q3-26':-0.085}
ttm_r = sum(rev_q[k] for k in ['Q4-25','Q1-26','Q2-26','Q3-26']); pr_r = sum(rev_q[k] for k in ['Q4-24','Q1-25','Q2-25','Q3-25'])
ttm_o = sum(op_q[k] for k in ['Q4-25','Q1-26','Q2-26','Q3-26']); pr_o = sum(op_q[k] for k in ['Q4-24','Q1-25','Q2-25','Q3-25'])
print('TTM rev', round(ttm_r,3), 'prior', round(pr_r,3), 'TTM opinc', round(ttm_o,3), 'prior', round(pr_o,3), 'incr margin', round((ttm_o-pr_o)/(ttm_r-pr_r),3))
print('Q3 YoY incremental', round((op_q['Q3-26']-op_q['Q3-25'])/(rev_q['Q3-26']-rev_q['Q3-25']),3))
print('DSO Q3-26', round(107.602/84.722*92,1), 'Q3-25', round(55.789/49.504*92,1), 'Q4-25', round(78.129/57.584*92,1))
print('GM Q3-26', round(66.355/84.722,4), 'Q3-25', round(43.314/49.504,4), 'non-royalty COGS % Q3-26', round((18.367-8.5)/84.722,4), 'Q3-25', round((6.19-5.0)/49.504,4))
print('Takeda royalty % rev Q3-26', round(8.5/84.722,4), 'Q3-25', round(5.0/49.504,4))
print('RIF effective royalty 9M26', round(19.016/217.297,4))
print('Net rev per Rx Q3', round(84.722e6/380000,0), 'Q2', round(74.274e6/325000,0))
print('Q4-26 implied rev', round(310-217.297,1), round(325-217.297,1), 'YoY', round((310-217.297)/57.584-1,3), round((325-217.297)/57.584-1,3))
# share CAGR
print('3y WASO CAGR', round((84.892631/56.782379)**(1/3)-1,4))
# FD and EV at P0
P0=5.25; basic=81.291520; pfw=3.859; rsu=2.819774; psu=0.393636
opt_hi = 8.158/P0  # upper bound on TSM net option shares (intrinsic at 9/30/26 price $7.30 / P0)
print('opt TSM upper bound', round(opt_hi,2))
for opt in [0, 0.8, opt_hi]:
    fd = basic+pfw+rsu+psu+opt; mc = fd*P0
    print('FD', round(fd,2), 'mcap', round(mc,1), 'EV(principal)', round(mc+175+387.493-184.558,1), 'EV(carrying TL)', round(mc+165.540+387.493-184.558,1))
mc_basic = (basic+pfw)*P0
print('mcap basic+PFW', round(mc_basic,1))
ev = (basic+pfw+rsu+psu+0.8)*P0 + 175 + 387.493 - 184.558
print('EV/TTM sales', round(ev/274.881,2), 'EV/FY27 consensus 487.98', round(ev/487.979,2))
# Dec-2025 own-history valuation at ~$17.5 (weekly closes 12/21 & 12/28/2025) and 52w high 18.31
for px in [17.5, 18.31]:
    sh = 71.419025 + (3.859-1.250078)
    mc = sh*px; evd = mc + 216.495 + 377.371 - 129.972
    print('Dec-25 px', px, 'mcap', round(mc,1), 'EV', round(evd,1), 'EV/FY25 rev', round(evd/175.110,2), 'EV/FY26 guide-mid 317.5', round(evd/317.5,2))
# options-implied touch probabilities (lognormal, sigma=IBKR annual IV 0.789, T=5)
from math import log, sqrt, exp
from statistics import NormalDist
N = NormalDist().cdf
s=0.7887; T=5
for mult in [5,10]:
    b=log(mult)
    for mu in [0.0, -s*s/2]:
        p = N((-b+mu*T)/(s*sqrt(T))) + exp(2*mu*b/(s*s))*N((-b-mu*T)/(s*sqrt(T)))
        pterm = 1-N((b-mu*T)/(s*sqrt(T)))
        print('mult',mult,'logdrift',round(mu,3),'P_touch',round(p,3),'P_terminal',round(pterm,3))
