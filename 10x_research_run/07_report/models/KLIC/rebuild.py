import yfinance as yf, numpy as np, math
from statistics import NormalDist
N=NormalDist().cdf
t=yf.Ticker('KLIC')
d=t.history(start='2011-12-01',end='2026-12-10',auto_adjust=False)['Close']
r=np.log(d).diff().dropna()
for yrs in [1,3,5,10,15]:
    rr=r[-252*yrs:]
    print(f'{yrs}y realized vol', round(rr.std()*math.sqrt(252)*100,1))
# GBM touch (zero price drift)
def touch(mult,sig,T=5,mu=0.0):
    b=math.log(mult); nu=mu-sig**2/2
    return N((-b+nu*T)/(sig*math.sqrt(T)))+math.exp(2*nu*b/sig**2)*N((-b-nu*T)/(sig*math.sqrt(T)))
for s in [0.45,0.5,0.55]:
    print('GBM sigma',s,'P5touch',round(touch(5,s)*100,2),'P10touch',round(touch(10,s)*100,2))

# Resolved base case rebuild
P0=60.16
rev=[1690,1350,1250,1500,1750]
opm=[0.24,0.16,0.13,0.19,0.22]
nc=517.0; shares=54.0; tax=0.21; yld=0.03; div=0.82; buyback=30.0; conv=0.90
rows=[]
for i,(R,m) in enumerate(zip(rev,opm)):
    ebit=R*m; ii=yld*nc; ni=(ebit+ii)*(1-tax); fcf=conv*ni
    nc=nc+fcf-div*shares-buyback
    rows.append((2027+i,R,m,ebit,ni,fcf,nc))
    print(2027+i,R,m,round(ebit),round(ni),round(fcf),round(nc))
ebit31=rows[-1][3]; ni31=rows[-1][4]; nc31=rows[-1][6]
for mult in [7,10,12]:
    ev=mult*ebit31; eq=ev+nc31; px=eq/shares
    print(f'exit {mult}x EV/EBIT: EV {ev:.0f} equity {eq:.0f} price {px:.2f} xP0 {px/P0:.2f}  P/E {eq/ni31:.1f}')
print('5x P0',5*P0,'10x P0',10*P0, 'mcap5x', 5*P0*shares)
# what 5x requires at Y5 with nc31
for mult in [12,15,20]:
    need=(5*P0*shares-nc31)/mult
    print('5x needs EBIT',round(need),'at',mult,'x -> revenue at 30% OPM',round(need/0.30))
# current multiples
mc=P0*54.37; ev=mc-517.0
print('mcap FD',round(mc),'EV',round(ev),'EV/S TTM',round(ev/1182.9,2),'EV/EBIT TTM',round(ev/211.8,1),'P/E FY27',round(P0/7.11,2))
print('FY21-26 avg EBIT', round(np.mean([412.45,470.07,39.44,-92.5,-3.22,211.8]),1),'EV/avgEBIT',round(ev/np.mean([412.45,470.07,39.44,-92.5,-3.22,211.8]),1))
