import math, json
from math import log, exp, sqrt
from statistics import NormalDist
N = NormalDist().cdf
r = 0.04778; T = 5
print("Doob5", exp(r*T)/5, "Doob10", exp(r*T)/10)
rc = 2*log(1+r/2)
print("Doob5 with cont-comp conversion", exp(rc*T)/5)
def p_touch(mu, s, T=5, m=5):
    b = log(m); nu = mu - s*s/2
    return N((-b+nu*T)/(s*sqrt(T))) + exp(2*nu*b/s**2)*N((-b-nu*T)/(s*sqrt(T)))
for s in (0.3,0.5,0.7,1.0,1.5):
    row=[round(p_touch(mu,s),4) for mu in (0.08,0.15,0.30)]
    lo,hi=-1,5
    for _ in range(200):
        mid=(lo+hi)/2
        if p_touch(mid,s)<0.5: lo=mid
        else: hi=mid
    print(s,row,"mu*",round(lo,4))
for s in (0.01,0.1,0.2,0.25):
    lo,hi=-1,5
    for _ in range(200):
        mid=(lo+hi)/2
        if p_touch(mid,s)<0.5: lo=mid
        else: hi=mid
    print("low vol",s,"mu*",round(lo,4))
print("ln5/5",log(5)/5, "terminal CAGR", 5**0.2-1)
# Doob under real-world drift: e^{mu T}/5 >= 0.5
print("min const expected return for Doob-P bound to allow 50%:", log(2.5)/5)
# basket
p=[0.047,0.035,0.034,0.033,0.031,0.03,0.025,0.024,0.023,0.023,0.02,0.018]
pm=sum(p)/len(p); print("mean",pm, "n", log(0.5)/log(1-pm), math.ceil(log(0.5)/log(1-pm)))
# feasibility
f=lambda p10: 1+9*log(max(p10,1e-3)/1e-3)/log(500)
for t,v in [('ANGX',.008),('LEGN',.005),('MBUU',.002),('PHAT',.002),('TWI',.002),('CAL',.001),('GCO',.0025),('OMDA',.005),('KLIC',.003),('ERO',.001),('CRON',.003),('EVER',.003)]:
    print(t, v, round(f(v),2))
print("score5 ->p10", 1e-3*500**(4/9))
# bull prob-weighted
