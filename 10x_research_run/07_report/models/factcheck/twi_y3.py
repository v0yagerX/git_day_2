P0=4.54; sh0=65.97
def run(rev=[1450,1520,1580,1620,1650], mg=[.045,.055,.060,.065,.065], nd0=185, mult=6.0, dil=0.015,
        netint=26, tax=[13,13,14,15,15], capex_pct=0.028, wc=0.12, restr=5, rodaros=15, nci=7.2):
    nd=nd0; prev=1400; out=[]
    for i,(r,m) in enumerate(zip(rev,mg)):
        e=r*m
        f=e-netint-tax[i]-capex_pct*r-wc*(r-prev)-restr-(rodaros if i==2 else 0)
        nd-=f; prev=r
        sh=sh0*(1+dil)**(i+1)
        ni=e-54-netint-tax[i]
        ev=e*mult; eq=ev-nd-nci; px=eq/sh
        out.append(dict(fy=2027+i,rev=r,e=round(e,1),ni=round(ni,1),f=round(f,1),nd=round(nd,1),sh=round(sh,2),ev=round(ev,1),px=round(px,2),m=round(px/P0,2),need5=round((22.70*sh+nd+nci)/e,2),need10=round((45.40*sh+nd+nci)/e,2),need2=round((9.08*sh+nd+nci)/e,2)))
    return out
sc={'base':{},
 'bull':dict(rev=[1550,1750,1950,2050,2000],mg=[.06,.085,.105,.115,.105],netint=22,tax=[13,18,30,38,35],dil=0.005),
 'bear':dict(rev=[1400,1420,1450,1460,1460],mg=[.04,.045,.05,.05,.05],netint=30,tax=[12]*5,dil=0.02)}
for k,v in sc.items():
    for r in run(**v): print(k,r)
