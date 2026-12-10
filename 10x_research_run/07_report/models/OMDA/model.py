P0=12.24
basic=62.037725; opts=7.631; waep=8.20; rsu=3.595
tsm_opt=opts*(1-waep/P0); fd=basic+tsm_opt+rsu; gross=basic+opts+rsu
cash0=243.151; opt_cash=opts*waep
print(f"TSM options {tsm_opt:.3f}M, FD(TSM) {fd:.3f}M, gross {gross:.3f}M, option proceeds {opt_cash:.1f}M")
print(f"Mkt cap basic {basic*P0:.1f} FD {fd*P0:.1f}; EV FD {fd*P0-cash0:.1f} basic {basic*P0-cash0:.1f}")
print(f"EV/TTM rev FD {(fd*P0-cash0)/333.035:.2f}x ; EV/FY27 cons {(fd*P0-cash0)/412.45:.2f}x")
rev26=345.0
sc={
 'Bear':dict(g=[0.07,0.05,0.04,0.04,0.03],opm=[0.02,0.03,0.04,0.05,0.06],fcf=[0.04,0.04,0.05,0.05,0.06],tax=[0,0,0.05,0.10,0.15],dil=0.04,evs3=1.0,evs5=1.0),
 'Base':dict(g=[0.19,0.16,0.14,0.12,0.11],opm=[0.05,0.08,0.10,0.13,0.15],fcf=[0.08,0.10,0.13,0.14,0.16],tax=[0,0.02,0.05,0.15,0.21],dil=0.03,evs3=2.0,evs5=2.2),
 'Bull':dict(g=[0.28,0.30,0.30,0.28,0.25],opm=[0.05,0.10,0.16,0.21,0.26],fcf=[0.10,0.13,0.16,0.19,0.22],tax=[0,0.03,0.10,0.18,0.23],dil=0.02,evs3=6.5,evs5=6.5),
}
yrs=[2027,2028,2029,2030,2031]
for name,s in sc.items():
    rev=rev26; cash=cash0+opt_cash; sh=gross; rows=[]
    for i,y in enumerate(yrs):
        rev*=1+s['g'][i]; ebit=rev*s['opm'][i]; intinc=0.035*cash; pbt=ebit+intinc; ni=pbt*(1-s['tax'][i]); fcf=rev*s['fcf'][i]
        cash+=fcf; sh*=1+s['dil']
        rows.append((y,rev,s['opm'][i],ebit,intinc,s['tax'][i],ni,s['fcf'][i],fcf,cash,sh))
    print(f"\n== {name}")
    for r in rows: print("FY%d rev %.0f opm %.0f%% EBIT %.1f int %.1f tax %.0f%% NI %.1f fcfm %.0f%% FCF %.1f netcash %.0f sh %.1f EPS %.2f"%(r[0],r[1],r[2]*100,r[3],r[4],r[5]*100,r[6],r[7]*100,r[8],r[9],r[10],r[6]/r[10]))
    for (lab,idx,m) in [('Y3 FY2029',2,s['evs3']),('Y5 FY2031',4,s['evs5'])]:
        r=rows[idx]; ev=m*r[1]; eq=ev+r[9]; px=eq/r[10]
        print(f"{lab}: EV/S {m}x -> EV {ev:.0f} (EV/EBIT {ev/r[3]:.1f}x, P/E {eq/r[6]:.1f}x, P/FCF {eq/r[8]:.1f}x) + net cash {r[9]:.0f} = equity {eq:.0f} / {r[10]:.1f}M sh = ${px:.2f} = {px/P0:.2f}x P0")
# reverse: what's needed for 5x and 10x at Y5 with ~80M shares and ~$700M-1B net cash
for mult in (5,10):
    tgt=P0*mult
    for sh,nc in ((80.9,700),(82.5,600)):
        eq=tgt*sh; ev=eq-nc
        print(f"{mult}x: price {tgt:.2f}, equity {eq:.0f} (sh {sh}), EV {ev:.0f} => rev needed at 4x {ev/4:.0f}, 5x {ev/5:.0f}, 6.5x {ev/6.5:.0f}, 8x {ev/8:.0f}")
import math
for r in (720,890,1000,1194):
    print(r, "CAGR from 345 over 5y", round((r/345)**(1/5)-1,3))
