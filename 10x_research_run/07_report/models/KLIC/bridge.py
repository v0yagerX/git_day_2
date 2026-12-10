import json
P0=57.98
FD0=52.882698+1.080+0.410   # cover shares (2026-11-13) + time RSUs + TSR PSUs at target (10-K FY26 Note 11)
NC0=517.026                 # cash + STI, 2026-10-03, no funded debt
TAX=0.21; RATE=0.03; DPS=0.82
S={
 'bear':dict(rev=[1550,1050,1000,1150,1250], opm=[0.23,0.11,0.09,0.14,0.16], conv=1.00, bb=[60,0,0,0,0],  dsh=0.006,
             y3=('EV/Sales',2.0), y5=('EV/EBIT',12.0)),
 'base':dict(rev=[1700,1500,1650,1900,2100], opm=[0.25,0.20,0.22,0.24,0.25], conv=0.85, bb=[60]*5, dsh=-0.005,
             y3=('EV/EBIT',12.0), y5=('EV/EBIT',12.0)),
 'bull':dict(rev=[1800,2100,2700,3300,3900], opm=[0.27,0.29,0.31,0.32,0.33], conv=0.70, bb=[50]*5, dsh=0.003,
             y3=('EV/EBIT',22.0), y5=('EV/EBIT',22.0)),
}
out={}
for k,s in S.items():
    nc=NC0; sh=FD0; rows=[]
    for i,fy in enumerate(range(2027,2032)):
        R=s['rev'][i]; m=s['opm'][i]; ebit=R*m
        intinc=nc*RATE
        ni=(ebit+intinc)*(1-TAX)
        fcf=ni*s['conv']
        sh=sh*(1+s['dsh'])
        div=DPS*sh
        nc=nc+fcf-div-s['bb'][i]
        rows.append(dict(fy=fy,rev=R,opm=m,ebit=round(ebit,1),intinc=round(intinc,1),ni=round(ni,1),fcf=round(fcf,1),fcf_m=round(fcf/R,3),sh=round(sh,2),div=round(div,1),bb=s['bb'][i],nc=round(nc,1),eps=round(ni/sh,2)))
    res={}
    for tag,idx,(mt,mult) in [('y3',2,s['y3']),('y5',4,s['y5'])]:
        r=rows[idx]
        ev = mult*(r['rev'] if mt=='EV/Sales' else r['ebit'])
        eq = ev + r['nc']
        px = eq/r['sh']
        res[tag]=dict(fy=r['fy'],metric=mt,mult=mult,ev=round(ev),eq=round(eq),sh=r['sh'],px=round(px,2),xP0=round(px/P0,2),pe=round(px/r['eps'],1) if r['eps']>0 else None, ev_s=round(ev/r['rev'],2), ev_ebit=round(ev/r['ebit'],1))
    out[k]=dict(rows=rows,res=res)
    print('==',k)
    for r in rows: print(r)
    print(res)
json.dump(out,open('/tmp/claude-0/s/834364320345/scratchpad/KLIC/bridge_out.json','w'),indent=1)
print('FD0',FD0,'5x',5*P0,'10x',10*P0,'mcap5x',5*P0*FD0,'mcap10x',10*P0*FD0)
