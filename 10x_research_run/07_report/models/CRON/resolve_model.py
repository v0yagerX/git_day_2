from math import log, exp, sqrt
from statistics import NormalDist
N=NormalDist().cdf
P0=3.11; usdcad=1.42888; eurusd=1.089681
fd=366.471299+5.085838  # basic + RSUs; options OTM (C$5.68 > C$%.2f)
print('FD shares',round(fd,3),'P0 in CAD',round(P0*usdcad,2))
mcap=fd*P0; print('FD mcap',round(mcap,1))
cash_930=411.191+3.826+329.983+95.6
pf_cash=cash_930-42.5*1.1195
print('cash 9/30',round(cash_930,1),'pro-forma',round(pf_cash,1))
ev_now=mcap-pf_cash+52.673+1.2
print('EV now (book NCI, bear basis)',round(ev_now,1))
# Resolved FY31 base
can_rev=41.6*eurusd; print('CanAdelaar rev $M',round(can_rev,1),'EBITDA',round(20.1*eurusd,1))
rev27=265.0; rev31=rev27*1.065**4; print('FY31 rev',round(rev31,1))
org31=340-42; ebitda=org31*0.173+17.0; print('FY31 organic rev',org31,'EBITDA',round(ebitda,1),'margin',round(ebitda/340,3))
E=68.0
balance=15.0*eurusd; earnout=22.0
fcf=30.0; intr=16.5; bb=45.0
nc31=pf_cash-balance-earnout+5*(fcf+intr-bb)
print('net cash FY31',round(nc31,1))
nci=135.0; nonop=23.0; leases=1.0; sh=320.0
for m in (7,8,9):
    eq=E*m+nc31+nonop-nci-leases
    print(m,'x: EV',E*m,'equity',round(eq,1),'px',round(eq/sh,2),'mult',round(eq/sh/P0,3))
# bull case at max profitable peer multiple 13.9x on bull's FY31 EBITDA 243, net cash 668, NCI 200, shares 367
eqb=243*13.9+668+23-200-1; print('bull@13.9x px',round(eqb/367,2),round(eqb/367/P0,2))
eqb20=243*20+668+23-200-1; print('bull@20x px',round(eqb20/367,2),round(eqb20/367/P0,2))
# restate bull and bear
print('bull base 4.29 ->',round(4.29/P0,3),' bear base 3.26 ->',round(3.26/P0,3))
# 5x requirement
eq5=5*P0*fd; ev5=eq5-pf_cash+52.673+1.2; print('5x equity',round(eq5),'EV needed',round(ev5),'x EV',round(ev5/ev_now,1))
# chain
def chain(start,fs): 
    v=start; out=[v]
    for f in fs: v*=f; out.append(v)
    return [round(x*100,2) for x in out]
print('P5t',chain(0.0583,[0.85,0.45,1.3,0.7,0.85,1.15]))
print('P5term',chain(0.026,[0.85,0.45,1.3,0.7,0.85]))
print('P10t',chain(0.0103,[0.85,0.45,1.3,0.7,0.85,1.15]))
# GBM
def touch(k,s,T=5):
    nu=-s*s/2; b=log(k); st=s*sqrt(T)
    return N((-b+nu*T)/st)+exp(2*nu*b/(s*s))*N((-b-nu*T)/st)
def term(k,s,T=5):
    nu=-s*s/2; return 1-N((log(k)-nu*T)/(s*sqrt(T)))
for s in (0.401,0.445):
    print('sigma',s,'touch5',round(touch(5,s)*100,2),'term5',round(term(5,s)*100,2),'touch10',round(touch(10,s)*100,2))
pw=0.40*0.65+0.55*1.20+0.05*3.4; print('prob-weighted',round(pw,3))
