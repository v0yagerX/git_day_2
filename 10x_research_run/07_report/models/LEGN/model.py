# LEGN reverse-engineered bridge. Units: USD billions unless noted. ADS-equivalent shares (1 ADS = 2 ord).
P0 = 16.84
COLLAB_SHARE = 353.2/710.0   # Q3-26 collaboration revenue / Carvykti NTS (6-K 0001801198-26-000026; PR)
net_cash0 = (460.7 + 391.8 - 44.1)/1000   # Sep-30-2026, ex leases
sh0 = 400.3/2/1000*1000  # 200.15M ADS (Q3-26 diluted WASO 400.3M ord / 2)
years = [2027, 2028, 2029, 2030, 2031]
S = {
 'Bear': dict(nts=[3.00,3.15,3.20,3.10,2.90], other=0.02, gm=[0.57]*5, opex=[0.78,0.79,0.80,0.80,0.78], tax=0.22, conv=0.85, dil=0.025,
              exit=('EV/Sales',1.0), pipe=[0,0,0,0,0]),
 'Base': dict(nts=[3.10,3.47,3.82,4.09,4.29], other=0.03, gm=[0.59,0.60,0.60,0.61,0.61], opex=[0.79,0.81,0.83,0.85,0.86], tax=0.20, conv=0.90, dil=0.02,
              exit=('EV/EBIT',12.0), pipe=[0,0,0,0,0]),
 'Bull': dict(nts=[3.20,4.00,5.00,6.00,7.00], other=0.10, gm=[0.60,0.62,0.63,0.64,0.65], opex=[0.82,0.88,0.95,1.02,1.10], tax=0.18, conv=0.90, dil=0.015,
              exit=('EV/EBIT',20.0), pipe=[1,2,3,4,5]),
}
out = {}
for name, s in S.items():
    nc = net_cash0; sh = sh0; rows = []
    for i, y in enumerate(years):
        collab = COLLAB_SHARE*s['nts'][i]
        rev = collab + s['other']
        gp = collab*s['gm'][i] + s['other']*0.95
        ebit = gp - s['opex'][i]
        interest = 0.03*nc
        pbt = ebit + interest
        tax = max(pbt,0)*s['tax']
        ni = pbt - tax
        fcf = ni*s['conv'] if ni>0 else ni*1.1
        nc += fcf
        sh *= (1+s['dil'])
        kind, mult = s['exit']
        ev = mult*rev if kind=='EV/Sales' else mult*max(ebit,0)
        ev += s['pipe'][i]
        eq = ev + nc
        px = eq/sh*1000
        rows.append(dict(y=y, nts=s['nts'][i], rev=rev, opm=ebit/rev, fcfm=fcf/rev, ebit=ebit, interest=interest, tax=tax, ni=ni, fcf=fcf, nc=nc, sh=sh, ev=ev, eq=eq, px=px, mult=px/P0))
    out[name] = rows
    print(f'== {name} exit {s["exit"]} pipeline add {s["pipe"]}')
    print('year  NTS  LEGNrev  OPM   FCFm  EBIT  int  tax  NI   FCF  netcash  shares(M ADS)  EV   Equity  Px     xP0')
    for r in rows:
        print(f"{r['y']} {r['nts']:5.2f} {r['rev']:6.3f} {r['opm']*100:5.1f}% {r['fcfm']*100:5.1f}% {r['ebit']:6.3f} {r['interest']:5.3f} {r['tax']:5.3f} {r['ni']:6.3f} {r['fcf']:6.3f} {r['nc']:6.3f} {r['sh']:7.1f} {r['ev']:7.2f} {r['eq']:7.2f} {r['px']:7.2f} {r['mult']:5.2f}x")
# what is needed for 5x / 10x at FY2031 in bull structure
for target in [5,10]:
    px = target*P0
    sh = out['Bull'][-1]['sh']; nc = out['Bull'][-1]['nc']
    eq = px*sh/1000
    print(f'{target}x => price {px:.2f}, equity {eq:.1f}B on {sh:.0f}M ADS; EV ex net cash {eq-nc:.1f}B')
    for m in [15,20,25]:
        print(f'   at EV/EBIT {m}x (no pipeline add) EBIT needed {(eq-nc)/m:.2f}B; with $5B pipeline {(eq-nc-5)/m:.2f}B')
