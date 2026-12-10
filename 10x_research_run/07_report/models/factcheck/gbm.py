import math, datetime
from statistics import NormalDist
N=NormalDist().cdf
def touch(mult, mu_log, sigma, T):
    b=math.log(mult)
    s=sigma*math.sqrt(T)
    return N((-b+mu_log*T)/s)+math.exp(2*mu_log*b/sigma**2)*N((-b-mu_log*T)/s)
def term(mult, mu_log, sigma, T):
    b=math.log(mult); return 1-N((b-mu_log*T)/(sigma*math.sqrt(T)))
for ts in [1796849999,1796849996,1796849991,1796849994,1796842169,1796843909]:
    print(ts, datetime.datetime.utcfromtimestamp(ts))
print("ANGX risk-neutral r=4%")
for sig in [0.705,0.5]:
    mu=0.04-sig**2/2
    print(sig, "touch5",round(touch(5,mu,sig,5),4),"touch2",round(touch(2,mu,sig,5),4),"term2",round(term(2,mu,sig,5),4),"touch10",round(touch(10,mu,sig,5),4),"term5",round(term(5,mu,sig,5),4))
print("LEGN sigma58 mu8 (arith)")
for mu_a in [0.08]:
    sig=0.58; mu=mu_a-sig**2/2
    print("arith drift: touch5",touch(5,mu,sig,5),"touch2",touch(2,mu,sig,5),"term5",term(5,mu,sig,5),"touch10",touch(10,mu,sig,5))
    mu=mu_a
    print("log drift: touch5",touch(5,mu,sig,5),"touch2",touch(2,mu,sig,5))
print("PHAT driftless IV 75.7")
sig=0.757
for mu in [0.0, -sig**2/2]:
    print(mu,"touch5",touch(5,mu,sig,5),"touch2",touch(2,mu,sig,5))
# risk-neutral PHAT
for r in [0.04,0.0478]:
    mu=r-sig**2/2
    print("rn",r,"touch5",touch(5,mu,sig,5),"touch2",touch(2,mu,sig,5))
