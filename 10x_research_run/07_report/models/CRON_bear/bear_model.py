import math, yfinance as yf
from statistics import NormalDist
N=NormalDist().cdf
P0=3.06; USDCAD=1.4342; EURUSD=1.0837
# FD shares
basic=366_471_299; rsu=5_085_838; opts=588_317; opt_k_cad=5.68
p0_cad=P0*USDCAD
fd=basic+rsu+(opts if p0_cad>opt_k_cad else 0)
print('P0 CAD',round(p0_cad,3),'FD shares',fd, 'mcap basic',basic*P0/1e6,'FD',fd*P0/1e6)
print('5x price',5*P0,'10x',10*P0,'5x FD mcap $B',5*P0*fd/1e9,'10x',10*P0*fd/1e9)
# cash
cash=411.191+3.826+329.983+95.629; canad_close=42.5*1.1195
pf=cash-canad_close
print('cash',cash,'pf cash',pf)
ev_pf=fd*P0/1e6-pf+1.211+52.673
print('EV pf (FD, incl NCI book, leases)',ev_pf)
ev_5x=5*P0*fd/1e6-pf+1.211+52.673
print('EV at 5x', ev_5x, 'ratio', ev_5x/ev_pf)
# Israel duty
for kg in [19000]:
    for px in [800,1300]:
        d=kg*px*1.403/USDCAD/1e6
        print('duty $M/yr',kg,px,round(d,1))
# attributable op income
print('Q3 op inc 9.026 - NCI NI 4.022 =',9.026-4.022,' 9M 14.597-9.559=',14.597-9.559)
# TTM adj EBITDA
ttm=35.243+(10.110-9.654); rev_ttm=206.198
print('TTM adjEBITDA',ttm,'margin',ttm/rev_ttm)
ca_eb=20.1*EURUSD; ca_rev=41.6*EURUSD
print('CanAdelaar EBITDA $',ca_eb,'rev',ca_rev,'PF margin',(ttm+ca_eb)/(rev_ttm+ca_rev))
print('earnout est EUR', 0.5*20.1*2, 'total consid/EBITDA', (57.5+20.1)/20.1)
# OCF quality 9M-26
ocf=69.244; int_rec=26.835; taxref=12.127; capex=13.563; ncidiv=3.698
core=ocf-int_rec-taxref
print('core OCF 9M',core,'core FCF after capex & NCI div',core-capex-ncidiv)
# corrected base FY31
rev31=330; m=0.18; eb=rev31*m
for mult in [7,9]:
    nci=0.25*eb*mult
    netcash=pf-22+5*(20+17-45-4)
    eq=eb*mult+netcash+23-nci-1.2
    sh=320
    print('mult',mult,'EBITDA',eb,'EV',eb*mult,'netcash',netcash,'NCI',round(nci,1),'equity',round(eq,1),'px',round(eq/sh,2),'x',round(eq/sh/P0,2))
# bull base rebased at P0 3.06
print('bull base y5 at P0=3.06:', 4.29/3.06)
# GBM
s=0.4016; T=5
for M in [5,10]:
    b=math.log(M)
    for mu in [0,-s*s/2]:
        mt=mu*T; sd=s*math.sqrt(T)
        if mu==0: pt=2*N(-b/sd)
        else: pt=N((-b+mt)/sd)+math.exp(2*mu*b/(s*s))*N((-b-mt)/sd)
        pterm=N((-b+mt)/sd)
        print(f'GBM {M}x mu={mu:.3f} touch={pt:.4f} terminal={pterm:.4f}')
# chain
def chain(start,fs):
    v=start
    for f in fs: v*=f
    return v
f_touch=[0.85,0.45,1.3,0.7,0.8,1.15]
print('P5 touch', chain(0.0583,f_touch))
print('P5 terminal', chain(0.026,[0.85,0.45,1.3,0.7,0.8]))
print('P10 touch', chain(0.0103,f_touch))
i=yf.Ticker('CRON').info
print('avgVol', i.get('averageVolume'), 'avgVol10d', i.get('averageDailyVolume10Day'))
alt=156_573_537
print('Altria %', alt/basic, 'days of ADV', alt/i.get('averageVolume'))
# buybacks to 316M -> Altria share
print('Altria % at 316M', alt/316e6)
