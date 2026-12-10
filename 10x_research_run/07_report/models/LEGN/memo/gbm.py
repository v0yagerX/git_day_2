from math import log, sqrt, exp
from statistics import NormalDist
N=NormalDist().cdf
def touch(m,sig,mu,T=5.0):
    b=log(m); nu=mu-sig**2/2; s=sig*sqrt(T)
    return N((-b+nu*T)/s)+exp(2*nu*b/sig**2)*N((-b-nu*T)/s)
def term(m,sig,mu,T=5.0):
    nu=mu-sig**2/2; s=sig*sqrt(T)
    return 1-N((log(m)-nu*T)/s)
import datetime
print(datetime.datetime.utcfromtimestamp(1796849996))
for m in (2,5,10):
    print(m, round(touch(m,0.58,0.08),4), round(term(m,0.58,0.08),4))
P0=17.02
print('2x',2*P0,'5x',5*P0,'10x',10*P0)
# scenario weights reconciled
w={'bear':(0.38,0.68),'base':(0.55,1.21),'bull':(0.07,5.43)}
print('EV',sum(a*b for a,b in w.values()))
print('annualized EV', 1.30**(1/5)-1, 1.21**(1/5)-1)
# equity needed at Y5 for 2x terminal
eq=2*P0*226.5e6; print('2x equity',eq/1e9,'EV ex cash',(eq-1.74e9)/1e9,'EBIT@10x',(eq-1.74e9)/10/1e9)
# 2x at Y3 FY29
eq3=2*P0*215.5e6; print('2x Y3 equity',eq3/1e9,'EBIT@10x',(eq3-1.30e9)/10/1e9)
print('takeout 100% premium',2*P0, '50%',1.5*P0)
print('5x equity diluted 200.15', 5*P0*200.15e6/1e9)
print('5x Y5 equity', 5*P0*226.5e6/1e9)
print('52w high/P0', 37.50/P0, 'target/P0', 40.93/P0, 'ATH/P0',76.5/P0, 'offering ADS/P0',29.35/P0)
