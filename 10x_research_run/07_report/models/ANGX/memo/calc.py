import math, datetime
from statistics import NormalDist
N=NormalDist().cdf
P0=4.63
print('ts', datetime.datetime.utcfromtimestamp(1796849999))
# restate bull-file prices
for k,v in {'bullfile bear Y3':1.68,'bullfile bear Y5':1.72,'bullfile base Y3':6.42,'bullfile base Y5':8.72,'bullfile bull Y3':32.49,'bullfile bull Y5':51.79,'redteam base Y5':4.11,'target mean':8.2,'target median':9.0}.items():
    print(k, v, round(v/P0,3))
# reconciled base Y3 both valuations
sh3=240.5; nc3=31; rev3=886; ebit3=35
p_evs=(1.0*rev3+nc3)/sh3; p_ebit=(14*ebit3+nc3)/sh3
print('base Y3 1.0x EV/S', round(p_evs,2), round(p_evs/P0,3), '14x EBIT', round(p_ebit,2), round(p_ebit/P0,3))
# base Y5
ev=14*0.08*1033; print('base Y5 EV', ev, (ev+220)/262.6, (ev+220)/262.6/P0)
# reconciled bear Y5
r=545.6
path=[]
for g in [.15,.07,.04,.02,.01]:
    r*=1+g; path.append(round(r,1))
print('bear path', path)
sh=210.7*1.06**5; print('bear sh Y5', sh, 'Y3', 210.7*1.06**3)
pb=(0.6*719-50)/282; print('bear Y5 price', pb, pb/P0, 'EBIT 2%', 0.02*719)
# reconciled dilution shares path
print('base shares Y3', 210.7*1.045**3, 'Y5', 210.7*1.045**5)
# 5x / 10x
print('5x', 5*P0, '10x', 10*P0, 'eq5 @255', 5*P0*255, 'eq10 @253.9', 10*P0*253.9, 'eq10@255', 10*P0*255)
print('bull 5x threshold EV', 1800*0.15*20, 'implied net cash for 5.9B', 5900-5400)
print('rev CAGR 1.8B', (1800/545.6)**(1/5)-1, '2.6B', (2600/545.6)**(1/5)-1, '2.8B', (2799/545.6)**(1/5)-1)
print('2x price', 2*P0, ' vs 52w high 5.75 ->', 2*P0/5.75)
print('5x vs 52w high', 5*P0/5.75)
# GBM touch probabilities: replicate bear (13.9% at 70.5%, 8.3% at 50%) 
def touch(m,s,T,mu):
    b=math.log(m); nu=mu
    # P(max_{t<=T} X_t >= b), X=nu t + s W
    return 1-N((b-nu*T)/(s*math.sqrt(T))) + math.exp(2*nu*b/s**2)*N((-b-nu*T)/(s*math.sqrt(T)))
def term(m,s,T,mu):
    b=math.log(m); return 1-N((b-mu*T)/(s*math.sqrt(T)))
for r_ in [0.0,0.04]:
    for s in [0.705,0.50]:
        mu=r_-s*s/2
        print('r',r_,'s',s,'touch5',round(touch(5,s,5,mu),4),'touch10',round(touch(10,s,5,mu),4),'term5',round(term(5,s,5,mu),4),'touch2',round(touch(2,s,5,mu),4),'term2',round(term(2,s,5,mu),4))
