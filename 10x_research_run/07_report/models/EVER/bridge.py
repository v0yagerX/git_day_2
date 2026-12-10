# EVER Stage-2 bridge (computed 2026-12-09). All inputs cited in dossier.
P0=29.49
FD0=39.381   # M shares, TSM at P0 (see section 1)
cash_dec26=229.07+25.0   # Sep-30-26 cash + est. Q4-26 FCF (UNVERIFIED estimate, ~ Q4 adj EBITDA guide less taxes)
TAX=0.24; INT=0.025; DA=0.005; SBC=0.028; CAPEX=0.008
scen={
 'Bear': dict(rev=[900,720,760,840,900], opm=[0.105,0.02,0.06,0.08,0.09], dil=0.01, bb=[30,0,10,20,20], mult=7.0),
 'Base': dict(rev=[910,960,1040,1110,1190], opm=[0.105,0.115,0.125,0.13,0.135], dil=-0.005, bb=[40,40,40,40,40], mult=10.0),
 'Bull': dict(rev=[960,1200,1500,1900,2400], opm=[0.11,0.14,0.17,0.19,0.21], dil=0.0, bb=[40,40,40,40,40], mult=20.0),
}
years=[2027,2028,2029,2030,2031]
out={}
for k,s in scen.items():
    cash=cash_dec26; sh=FD0; rows=[]
    for i,y in enumerate(years):
        R=s['rev'][i]; EBIT=R*s['opm'][i]; ii=cash*INT
        pt=EBIT+ii; tax=max(pt,0)*TAX; NI=pt-tax
        FCF=NI+R*(SBC+DA-CAPEX)
        cash=cash+FCF-s['bb'][i]
        sh=sh*(1+s['dil'])
        EBITDA=EBIT+R*DA
        rows.append(dict(y=y,R=R,opm=s['opm'][i],EBIT=EBIT,ii=ii,tax=tax,NI=NI,FCF=FCF,fcfm=FCF/R,cash=cash,sh=sh,EBITDA=EBITDA))
    for i in (2,4):
        r=rows[i]; EV=r['EBITDA']*s['mult']; eq=EV+r['cash']; px=eq/r['sh']
        r.update(EV=EV,eq=eq,px=px,mx=px/P0,pe=eq/r['NI'],evs=EV/r['R'],pfcf=eq/r['FCF'])
    out[k]=rows
for k,rows in out.items():
    print('=== ',k)
    for r in rows:
        print({a:(round(b,3) if isinstance(b,float) else b) for a,b in r.items()})
# Reverse engineering
for mult_target in (5,10):
    px=P0*mult_target
    for sh in (39.4,):
        eq=px*sh
        print(f'{mult_target}x: price {px:.2f} equity {eq:,.0f}M')
        for cash in (500,800):
            EV=eq-cash
            for m in (10,12,15,20):
                E=EV/m
                print(f'   cash {cash} EV {EV:,.0f} @{m}x EBITDA needs EBITDA {E:,.0f}; rev @18% EBITDA {E/0.18:,.0f}; @22% {E/0.22:,.0f}')
