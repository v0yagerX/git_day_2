P0=29.57
def run(rev, opm, mult, cash0=245.0, sh0=39.24, sh_g=-0.003, buyback=35.0, mna=10.0, wc=None, tax=0.24, ir=0.025, label=''):
    cash=cash0; sh=sh0; out=[]
    wc = wc or [0]*len(rev)
    for i,(r,m) in enumerate(zip(rev,opm)):
        ebit=r*m; da=0.005*r; sbc=0.028*r; capex=0.008*r
        intinc=ir*cash
        ni=(ebit+intinc)*(1-tax)
        fcf=ni+sbc+da-capex+wc[i]
        cash=cash+fcf-buyback-mna
        sh=sh*(1+sh_g)
        out.append(dict(rev=r,opm=m,ebit=ebit,ni=ni,fcf=fcf,cash=cash,sh=sh,ebitda=ebit+da))
    y=out[-1]
    ev=mult*y['ebitda']; eq=ev+y['cash']; px=eq/y['sh']
    y3=out[2]; ev3=mult*y3['ebitda']; px3=(ev3+y3['cash'])/y3['sh']
    print(f"{label:38s} FY31 rev {y['rev']:.0f} opm {y['opm']*100:.1f}% EBIT {y['ebit']:.0f} NI {y['ni']:.0f} FCF {y['fcf']:.0f} EBITDA {y['ebitda']:.0f} x{mult} EV {ev:.0f} cash {y['cash']:.0f} sh {y['sh']:.2f} eq {eq:.0f} px ${px:.2f} = {px/P0:.2f}x | Y3 px ${px3:.2f} {px3/P0:.2f}x  PE(incl cash) {eq/y['ni']:.1f}")
    return out,px
rev_res=[913,840,905,990,1070]; opm_res=[0.105,0.08,0.105,0.115,0.12]
wc_res=[0,-5,0,0,0]
o,px=run(rev_res,opm_res,10,wc=wc_res,label='RESOLVED BASE 10x')
for m in (8,9,12): run(rev_res,opm_res,m,wc=wc_res,label=f'resolved base {m}x')
run([910,960,1040,1110,1190],[0.11,0.12,0.125,0.13,0.135],10,cash0=254,sh0=39.38,sh_g=-0.005,buyback=40,mna=0,label='bull base approx replica')
run([913,985,1065,1150,1240],[0.105,0.115,0.12,0.125,0.13],10,wc=None,label='upside (no cycle, ~8.6% CAGR)')
run([900,690,740,800,860],[0.09,-0.01,0.05,0.07,0.08],7,wc=[0,-15,0,0,0],label='bear (2023-style -23% FY28, 7x)')
for r in o: print({k:round(v,1) for k,v in r.items()})
# what 5x needs
need_eq=5*P0*38.66
print('5x equity needed', need_eq)
