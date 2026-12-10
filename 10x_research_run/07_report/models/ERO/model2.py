import json
LB=2204.62; P0=21.99; SH0=105.824; ND0=300.0; LEASE=20.7; STREAM=95.3
years=[2027,2028,2029,2030,2031]
GA=55; SBC=18; AU_DA=22; TAX=0.17
S={
 'bear':dict(prob=0.35, cu_car=[38,42,44,44,44], cu_tuc=[15,30,30,27,25], cu_px=[4.50,4.25,4.25,4.25,4.25],
   au_oz=[55,40,40,40,40], au_px=[3000]*5, au_cash=1700, cash_cost=[2.60,2.45,2.45,2.50,2.55], da_lb=0.90,
   capex=[200,170,170,170,170], furnas=[35,30,20,20,20], extra=[50,0,0,0,0], exit=5.0,
   furnas_val={2029:100, 2031:115}, dil=0.007, raise_={}),
 'base':dict(prob=0.50, cu_car=[42,47,48,48,48], cu_tuc=[30,36,35,32,28], cu_px=[5.45,5.75,5.85,5.85,5.85],
   au_oz=[65,50,50,50,50], au_px=[3500]*5, au_cash=1900, cash_cost=[2.80,2.75,2.75,2.80,2.85], da_lb=0.90,
   capex=[250,210,210,210,210], furnas=[40,45,150,350,350], extra=[25,0,0,0,0], exit=5.5,
   furnas_val={2029:round((0.6*3200-200+150)*0.40), 2031:round((0.6*3200-200+850)*0.70)}, dil=0.007, raise_={2030:(300,32.0)}),
 'bull':dict(prob=0.15, cu_car=[45,50,52,52,52], cu_tuc=[36,40,40,38,35], cu_px=[6.50,7.00,7.00,7.50,7.50],
   au_oz=[75,60,60,60,60], au_px=[4500]*5, au_cash=2000, cash_cost=[2.85,2.85,2.90,2.95,3.00], da_lb=0.90,
   capex=[260,230,230,230,230], furnas=[45,250,350,300,150], extra=[0,0,0,0,0], exit=7.5,
   furnas_val={2029:round((0.6*5000-200+600)*0.50), 2031:round((0.6*5000-200+1095)*0.85)}, dil=0.007, raise_={}),
}
out={}
for k,s in S.items():
    nd=ND0; sh=SH0; rows=[]
    for i,y in enumerate(years):
        cu=s['cu_car'][i]+s['cu_tuc'][i]; lbs=cu*LB/1000
        cu_rev=lbs*s['cu_px'][i]; au_rev=s['au_oz'][i]*s['au_px'][i]*0.85/1000; rev=cu_rev+au_rev
        cash_cogs=lbs*s['cash_cost'][i]+s['au_oz'][i]*s['au_cash']/1000
        da=lbs*s['da_lb']+AU_DA
        opinc=rev-cash_cogs-da-GA-SBC-s['extra'][i]
        ebitda=opinc+da+SBC
        interest=max(12,0.07*max(nd,0)+6)
        pretax=opinc-interest; tax=max(0,pretax*TAX); ni=pretax-tax
        fcf=ebitda-tax-interest-s['capex'][i]-s['furnas'][i]-LEASE
        eq=0
        if y in s['raise_']:
            amt,px=s['raise_'][y]; eq=amt; sh+=amt/px
        nd=nd-fcf-eq; sh*=(1+s['dil'])
        rows.append(dict(year=y,cu_kt=cu,cu_px=s['cu_px'][i],au_koz=s['au_oz'][i],rev=round(rev),opinc=round(opinc),opm=round(opinc/rev,3),ebitda=round(ebitda),
            interest=round(interest),tax=round(tax),ni=round(ni),capex_ops=s['capex'][i],furnas_capex=s['furnas'][i],fcf=round(fcf),fcf_m=round(fcf/rev,3),
            fcf_ex_furnas=round(fcf+s['furnas'][i]),net_debt_end=round(nd),shares=round(sh,2),eq_raise=eq))
    val={}
    for y in (2029,2031):
        r=[x for x in rows if x['year']==y][0]
        ev=s['exit']*r['ebitda']; fv=s['furnas_val'][y]
        eqv=ev+fv-r['net_debt_end']-STREAM
        px=eqv/r['shares']
        val[y]=dict(exit_mult=s['exit'],ev_ops=round(ev),furnas=fv,net_debt=r['net_debt_end'],equity=round(eqv),shares=r['shares'],price=round(px,2),mult=round(px/P0,2),
                    pe=round(eqv/r['ni'],1) if r['ni']>0 else None, p_fcf_exF=round(eqv/r['fcf_ex_furnas'],1) if r['fcf_ex_furnas']>0 else None)
    out[k]=dict(prob=s['prob'],rows=rows,val=val,assump={kk:vv for kk,vv in s.items() if kk not in('raise_','furnas_val')})
    print('=====',k)
    for r in rows: print(r)
    for y,v in val.items(): print(y,v)
ev3=sum(out[k]['prob']*out[k]['val'][2029]['price'] for k in out); ev5=sum(out[k]['prob']*out[k]['val'][2031]['price'] for k in out)
print('prob-weighted Y3 price',round(ev3,2),round(ev3/P0,2),' Y5',round(ev5,2),round(ev5/P0,2))
json.dump(out,open('/tmp/claude-0/s/834364320345/scratchpad/ERO/model2_out.json','w'),indent=1)

# Reverse-engineer: copper price needed for 5x/10x at Y5 with bull volumes, 8x EBITDA, Furnas at bull value, bull net cash
def price_at(cu_px, mult=8.0, fv=3145, nd=-1239, sh=109.6, cu=87, au=60, aupx=4500, cc=3.0):
    lbs=cu*LB/1000; rev=lbs*cu_px+au*aupx*0.85/1000
    ebitda=rev-lbs*cc-au*2000/1000-GA
    return (mult*ebitda+fv-nd-STREAM)/sh, ebitda
for tgt in (5,10):
    for m in (7.5,10.0):
        lo,hi=3,30
        for _ in range(60):
            mid=(lo+hi)/2
            if price_at(mid,mult=m)[0]<tgt*P0: lo=mid
            else: hi=mid
        print(f'{tgt}x needs realized Cu ${mid:.2f}/lb at {m}x EBITDA (bull volumes, Furnas valued ${3145}M, net cash $1.24B); EBITDA ${price_at(mid,mult=m)[1]:.0f}M')
