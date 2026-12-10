import math
from statistics import NormalDist
N=NormalDist().cdf
P0=4.42
# ---- FD share count ----
basic=196_506_402  # 10-Q cover 2026-11-06 (140,162,784 A + 56,343,618 B)
opts_total=29_439_343; rsu=4_002_208; warr_v=1_040_931; warr_unv=585_073; conv=1_007_828
buckets=[(2355749,.06),(180095,.16),(1292437,.64),(2046810,1.62),(891766,1.67),(1244200,2.24),(11571858,2.66),
         (64286,5.18),(5474401,5.66),(4774639,6.13),(1620708,7.29),(440842,8.23)]
tot10k=sum(n for n,_ in buckets); sc=opts_total/tot10k
def tsm(px, extra=0):
    itm=[(n*sc,k) for n,k in buckets if k<px]
    n=sum(a for a,_ in itm); proceeds=sum(a*k for a,k in itm)
    sh=basic+rsu+n-proceeds/px
    w=[(163322,6.13),(877609,7.29)]
    for a,k in w:
        if k<px: sh+=a-a*k/px
    if px>6.13: sh+=conv
    return sh+extra, n, proceeds
for px in [P0, 5*P0, 10*P0]:
    s,n,p=tsm(px); print(f'TSM @ {px:.2f}: {s/1e6:.2f}M (ITM opts {n/1e6:.2f}M, proceeds ${p/1e6:.1f}M)')
homestead=28.2e6/6.13; hb=6.3e6/P0
allin=basic+opts_total+rsu+warr_v+warr_unv+conv+homestead+hb
print('Homestead shares',homestead/1e6,'HB @P0',hb/1e6,'all-in',allin/1e6)
print('10K WAEP check', sum(n*k for n,k in buckets)/tot10k, 'scale',sc)
print('TSM@5x incl pending',(tsm(5*P0)[0]+homestead+hb+warr_unv*(1-7.29/(5*P0)))/1e6)
# ATM capacity
print('ATM remaining shares at P0', 149e6/P0/1e6, 'pct of basic', 149e6/P0/basic)
# share CAGR
print('share CAGR 12/31/24->9/30/26', (196_323_468/144_396_852)**(1/1.75)-1)
print('diluted WASO FY23->Q3-26', (189_346_763/139_873_156)**(1/2.75)-1)
# ---- OCF decomposition 9M-26 (10-Q cash flow statement) ----
wc={'AR':12583147,'royalty_adv':-10605802,'prepaid':-1387311,'lic_rec':-3996263,'other_LT':-2179772,'AP_accrued':-12295830,
    'accrued_royalties':29408452,'lease':-942518,'other_LT_liab':-303698,'deferred_rev':31963565}
wcs=sum(wc.values()); ocf=29116725; capsw=8728148; ppe=650025
print('WC total',wcs/1e6,'OCF ex-WC',(ocf-wcs)/1e6,'FCF',(ocf-capsw-ppe)/1e6,'FCF ex-WC',(ocf-wcs-capsw-ppe)/1e6)
print('cap SW share of dev spend', capsw/(capsw+12767131))
# Guild unit economics Q3-26
g_rev=115.642094; g_cogs=20.070687; g_sm=63.835715; roy=33.880092; tot=159.015551
print('Q3 Guild contrib pre-royalty',g_rev-g_cogs-g_sm,(g_rev-g_cogs-g_sm)/g_rev,'after pro-rata royalty',g_rev-g_cogs-g_sm-roy*g_rev/tot)
print('9M S&M % rev',209.843261/385.826547,'9M royalties % rev',92.895321/385.826547,'9M guild S&M % guild rev',148.249470/289.705287)
print('Q3 theatrical contrib before royalties', 28.964577-1.571526-24.474717-5.8)
# ARPU per avg member
print('Q3 ARPU',115.642/3/((2.61+2.94)/2),'Q2 ARPU',90.7/3/((2.22+2.61)/2))
# DSO
for q,ar,rev in [('Q3-25',24.67685,76.542),('Q4-25',51.122866,109.934),('Q1-26',30.792585,115.105),('Q2-26',30.400912,111.706),('Q3-26',38.475784,159.016)]:
    print(q,'DSO',round(ar/rev*91.25,1))
# BTC
print('BTC value', 304.1*49658.79/1e6)
# ---- bull base audit ----
bull_ev31=1111*1.5; print('bull base check', (bull_ev31+514)/250.0, (bull_ev31+514)/250.0/P0)
def price(rev,evs,netcash,sh): return (rev*evs+netcash)/sh
print('fix net cash only ->', price(1111,1.5,119,250.0)/P0)
print('fix dilution only (5%/yr) ->', price(1111,1.5,514,210.49*1.05**5)/P0)
print('fix exit only (1.1x) ->', price(1111,1.1,514,250.0)/P0)
# ---- corrected base ----
r=545.6; path=[.22,.12,.08,.06,.05]; revs=[]
for g in path: r*=1+g; revs.append(r)
fcfm=[-.01,.02,.04,.05,.06]; cum=sum(a*b for a,b in zip(revs,fcfm))
netdebt0=78.6-45.56-15.1
nc31=cum-netdebt0
sh31=210.49*1.05**5
evs=1.1
eq=revs[-1]*evs+nc31
print('revs',[round(x,1) for x in revs],'cumFCF',round(cum,1),'netcash31',round(nc31,1),'sh31',round(sh31,1))
print('corrected base FY31 price',eq/sh31,'multiple',eq/sh31/P0, 'EV/EBIT at 7%',evs/0.07)
# Y3 FY29
sh29=210.49*1.05**3; cum29=sum(a*b for a,b in zip(revs[:3],fcfm[:3])); 
print('corrected base FY29', (revs[2]*1.0+cum29-netdebt0)/sh29/P0)
# sensitivity: corrected base w/ consensus FY27 + bull revenue but my margin/multiple
for rev31,e,dil,nc in [(896,1.1,.05,119),(1111,1.1,.05,119),(1111,1.5,.05,119),(896,1.5,.035,250),(1111,1.5,.035,300)]:
    print(rev31,e,dil,nc, round((rev31*e+nc)/(210.49*(1+dil)**5)/P0,2))
# bear
print('bear 0.5x EV/S on 700 rev, 320M sh, -50 net debt', (700*0.5-50)/320/P0)
# ---- vol model cross-check (risk-neutral GBM, IBKR IV) ----
def touch(m,sig,T=5,r=0.04):
    a=math.log(m); mu=r-sig**2/2
    return N((-a+mu*T)/(sig*math.sqrt(T)))+math.exp(2*mu*a/sig**2)*N((-a-mu*T)/(sig*math.sqrt(T)))
def term(m,sig,T=5,r=0.04):
    a=math.log(m); mu=r-sig**2/2; return N((-a+mu*T)/(sig*math.sqrt(T)))
for s in [0.5,0.705]:
    print('sig',s,'touch5',round(touch(5,s),3),'touch10',round(touch(10,s),3),'term5',round(term(5,s),3))
# ---- probability chains ----
p5=6.0*0.8*1.3*1.3*1.1*0.7*0.75*0.85
p5t=2.6*0.8*1.0*1.3*1.1*0.7*0.75*0.85
p10=1.03*0.8*1.3*1.3*1.1*0.7*0.75*0.85
print('P5_touch',p5,'P5_term',p5t,'P10',p10)
