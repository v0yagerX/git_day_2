P0=4.54
sh0=65.97
def run(rev=[1450,1520,1580,1620,1650], mg=[.045,.055,.060,.065,.065], nd0=185, mult=6.0, dil=0.015,
        netint=26, tax=[13,13,14,15,15], capex_pct=0.028, wc=0.12, restr=5, rodaros=15, nci=7.2, verbose=False):
    nd=nd0; prev=1400; cum=0; rows=[]
    for i,(r,m) in enumerate(zip(rev,mg)):
        e=r*m
        f=e-netint-tax[i]-capex_pct*r-wc*(r-prev)-restr-(rodaros if i==2 else 0)
        cum+=f; nd-=f; prev=r
        rows.append((2027+i,r,m,round(e,1),round(f,1),round(nd,1)))
    sh=sh0*(1+dil)**5
    e31=rev[-1]*mg[-1]
    ni=e31-54-netint-tax[-1]
    ev=e31*mult; eq=ev-nd-nci; px=eq/sh
    if verbose:
        for x in rows: print(x)
    return dict(ebitda=round(e31,1),ni=round(ni,1),fcf31=rows[-1][4],cumfcf=round(cum,1),nd31=round(nd,1),sh=round(sh,2),ev=round(ev,1),eq=round(eq,1),px=round(px,2),mult_p0=round(px/P0,2))
if __name__=='__main__':
    print('RESOLVED BASE',run(verbose=True))
    print('base @7.0x',run(mult=7.0))
    print('base @5.0x',run(mult=5.0))
    print('base rev 1.60',run(rev=[1440,1500,1550,1580,1600]))
    print('base rev 1.70 / 8% (bull inputs, resolved ND & dil)',run(rev=[1470,1550,1600,1650,1700],mg=[.05,.065,.075,.08,.08]))
    print('base nd0 154',run(nd0=154))
    print('base margin 7.0%',run(mg=[.045,.055,.062,.068,.070]))
    print('base dil 1.0%',run(dil=0.010))
    # bull-ish resolved: 2.0B, 11% peak in FY30, mult 6.2 peak
    print('bull FY31',run(rev=[1550,1750,1950,2050,2000],mg=[.06,.085,.105,.115,.105],netint=22,tax=[13,18,30,38,35],dil=0.005,mult=6.0))
    print('bear',run(rev=[1400,1420,1450,1460,1460],mg=[.04,.045,.05,.05,.05],netint=30,tax=[12]*5,dil=0.02,mult=6.0))
