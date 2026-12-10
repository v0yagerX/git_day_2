import json, math
LB=2204.62
P0=21.99
SH0=105.824   # FD shares (M) at P0, TSM
ND0=300.0     # est. net debt 31-Dec-2026 ($M): Sep-30 net debt 353.5 less est. Q4 FCF (assumption)
LEASE=20.7
years=[2027,2028,2029,2030,2031]
S={
 'bear':dict(prob=0.35,
   cu_car=[38,42,44,44,44], cu_tuc=[15,30,30,27,25], cu_px=[4.50,4.25,4.25,4.25,4.25],
   au_oz=[55,45,45,45,45], au_px=[3000]*5, cash_cost=[2.90,2.80,2.80,2.85,2.90], da_lb=0.90,
   capex=[220,200,200,200,200], furnas=[35,35,35,35,35], extra=[50,0,0,0,0],
   exit=4.0, furnas_val={2029:0.6*2040*0.20, 2031:0.6*2040*0.25}, dil=0.007, raise_={}),
 'base':dict(prob=0.50,
   cu_car=[42,47,48,48,48], cu_tuc=[28,35,35,32,28], cu_px=[5.25]*5,
   au_oz=[70,55,55,55,55], au_px=[3500]*5, cash_cost=[2.80,2.75,2.75,2.80,2.85], da_lb=0.90,
   capex=[250,210,210,210,210], furnas=[40,45,250,350,300], extra=[25,0,0,0,0],
   exit=5.5, furnas_val={2029:0.6*3000*0.35, 2031:0.6*3000*0.55}, dil=0.007, raise_={2030:(300,40.0)}),
 'bull':dict(prob=0.15,
   cu_car=[45,50,52,52,52], cu_tuc=[36,40,40,38,35], cu_px=[6.50,7.00,7.00,7.50,7.50],
   au_oz=[75,60,60,60,60], au_px=[4500]*5, cash_cost=[2.85,2.85,2.90,2.95,3.00], da_lb=0.90,
   capex=[260,230,230,230,230], furnas=[45,250,350,300,150], extra=[0,0,0,0,0],
   exit=7.5, furnas_val={2029:0.6*5000*0.50, 2031:0.6*5000*0.80}, dil=0.007, raise_={}),
}
GA=55; SBC=18; AU_CASH=1900; AU_DA=22; TAX=0.17
out={}
for k,s in S.items():
    nd=ND0; sh=SH0; rows=[]
    for i,y in enumerate(years):
        cu=s['cu_car'][i]+s['cu_tuc'][i]; lbs=cu*LB/1000  # M lb
        cu_rev=lbs*s['cu_px'][i]
        au_rev=s['au_oz'][i]*s['au_px'][i]*0.85/1000
        rev=cu_rev+au_rev
        cash_cogs=lbs*s['cash_cost'][i]+s['au_oz'][i]*AU_CASH/1000*(0.75 if i>0 else 0.6)
        da=lbs*s['da_lb']+AU_DA
        opinc=rev-cash_cogs-da-GA-SBC-s['extra'][i]
        ebitda=opinc+da+SBC   # adj EBITDA ex-SBC
        interest=max(12,0.07*max(nd,0)+6)
        pretax=opinc-interest
        tax=max(0,pretax*TAX)
        ni=pretax-tax
        fcf=ebitda-tax-interest-s['capex'][i]-s['furnas'][i]-LEASE-SBC*0  # SBC non-cash
        eq_raise=0
        if y in s['raise_']:
            amt,px=s['raise_'][y]; eq_raise=amt; sh+=amt/px
        nd=nd-fcf-eq_raise
        sh=sh*(1+s['dil'])
        rows.append(dict(year=y,cu_kt=cu,cu_px=s['cu_px'][i],rev=round(rev),opinc=round(opinc),opm=round(opinc/rev,3),ebitda=round(ebitda),
            interest=round(interest),tax=round(tax),ni=round(ni),capex=s['capex'][i],furnas_capex=s['furnas'][i],fcf=round(fcf),fcf_m=round(fcf/rev,3),
            net_debt_end=round(nd),shares=round(sh,2),eq_raise=eq_raise))
    val={}
    for y in (2029,2031):
        r=[x for x in rows if x['year']==y][0]
        ev=s['exit']*r['ebitda']
        fv=s['furnas_val'][y]
        eq=ev+fv-r['net_debt_end']-95  # less Royal Gold stream liability (~$95M carrying, treated debt-like)
        px=eq/r['shares']
        val[y]=dict(ev_ops=round(ev),furnas=round(fv),net_debt=r['net_debt_end'],equity=round(eq),shares=r['shares'],price=round(px,2),mult=round(px/P0,2),
                    pe=round(eq/r['ni'],1) if r['ni']>0 else None, p_fcf=round(eq/r['fcf'],1) if r['fcf']>0 else None)
    out[k]=dict(rows=rows,val=val)
    print('=====',k)
    for r in rows: print(r)
    for y,v in val.items(): print(y,v)
json.dump(out,open('/tmp/claude-0/s/834364320345/scratchpad/ERO/model_out.json','w'),indent=1)
# required price targets
for m in (5,10):
    tgt=P0*m; print(f'{m}x target ${tgt:.2f}; equity at ~110M sh = ${tgt*110/1000:.1f}B')
