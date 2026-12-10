import json, sys
from math import log, sqrt, exp, erf
sys.path.insert(0,'/tmp/claude-0/s/834364320345/scratchpad/PHAT/judge')
P0=5.23
print('ts', __import__('datetime').datetime.utcfromtimestamp(1796849994))
# restate file prices to P0
for k,v in {'bull bear Y3':1.12,'bull bear Y5':0.20,'bull base Y3':9.13,'bull base Y5':7.41,'bull bull Y3':20.21,'bull bull Y5':16.24,
            'rt bull Y3':8.26,'rt bull Y5':10.63,'rt base Y3':3.96,'rt base Y5':5.22,'resolve base Y3':4.63,'resolve base Y5':5.59,'resolve bull Y5':11.93}.items():
    print(k, v, round(v/P0,2))
# reuse judge model run() without its side effects: exec only the function
src=open('/tmp/claude-0/s/834364320345/scratchpad/PHAT/judge/judge_model.py').read()
fn=src.split("res={}")[0]
ns={}; exec(fn, ns)
run=ns['run']
def y3dcf(res):
    b=res['rows']; c29=b[2]['cash']; sh29=b[2]['shares']
    flows=[b[3]['fcf_eq'], b[4]['fcf_eq']]
    f32=5/12*b[4]['ebitda']*0.95+0.1*b[4]['ebitda']
    pv=sum(f/(1.12)**(i+1) for i,f in enumerate(flows))+f32/(1.12)**2.5
    pv-=res['rif_left']/(1.12)**3
    eq=c29+pv
    return round(pv,1), round(eq,1), round(eq/sh29,2), round(eq/sh29/P0,2)
base=run([470,565,640,690,735],label='base')
bull=run([500,640,800,920,1000],opex=(265,290,315,335,350),miles=(0,0,25,25,50),dil=0.035,resid_mult=1.2,label='bull')
print('base Y3 DCF (pv, equity, px, mult)', y3dcf(base), 'Y5', base['price'], base['mult'])
print('bull Y3 DCF (pv, equity, px, mult)', y3dcf(bull), 'Y5', bull['price'], bull['mult'])
for nm,r in (('base',base),('bull',bull)):
    for row in (r['rows'][2], r['rows'][4]):
        print(nm, row['year'], 'rev',row['rev'],'ebitda',row['ebitda'],'margin',round(row['ebitda']/row['rev']*100,1),'fcf_eq',row['fcf_eq'],'pre-debt',row['fcf_pre_debt'],'cash',row['cash'],'shares',row['shares'])
    print(nm,'rif_left',r['rif_left'],'resid',r['resid'],'equity',r['equity'])
# 2x line
px2=2*P0; fd=89.2; netclaims=175+387.5-184.6
opt=7.178*(1-8.58/px2)
eq2=px2*(fd-0.8+opt)
print('2x px',px2,'extra option TSM',round(opt-0.8,2),'equity',round(eq2,0),'EV',round(eq2+netclaims,0),'EV/FY27',round((eq2+netclaims)/488,2))
eq2b=px2*fd; print('2x equity@89.2M',round(eq2b,0),'EV',round(eq2b+netclaims,0),'x',round((eq2b+netclaims)/488,2))
# driftless lognormal touch probability (same formula as judge model)
N=lambda x:0.5*(1+erf(x/sqrt(2)))
def touch(m,s,T=5.0,mu=None):
    mu=-s*s/2 if mu is None else mu
    b=log(m)
    return N((-b+mu*T)/(s*sqrt(T)))+exp(2*mu*b/(s*s))*N((-b-mu*T)/(s*sqrt(T)))
def term(m,s,T=5.0):
    mu=-s*s/2; return N((mu*T-log(m))/(s*sqrt(T)))
for s in (0.757,0.60):
    print('vol',s,'touch2',round(touch(2,s),3),'touch5',round(touch(5,s),3),'term2',round(term(2,s),3))
# scenario-weighted 2x check
print('P(terminal>=2x) <= P(win-bull)=0.077; prob-weighted Y5', round(0.45*0.1+0.473*1.07+0.077*2.28,3))
print('price-weighted at 2x: needs EV/FY27 vs 10/22 2.0x and peak 5.37x')
