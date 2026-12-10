P0=4.50
FD0=210.49   # M shares, TSM at P0
ALLIN=229.95 # basic+all options+RSUs (used when price >> strikes)
OPT_CASH=29.44*3.61  # ~$106M exercise proceeds if all options exercised (10-K WAEP $3.61 proxy)
ND0=78.6-45.6-15.5   # debt principal - cash - BTC marked at 2026-12-09 (304 x $50,838)
REV26=545.6
sc={
 'Bear':dict(g=[0.10,0.05,0.032,0.023,0.023],opm=[-0.06,-0.03,0.0,0.01,0.02],dil=0.06,sh0=FD0,int_=[10,11,12,12,12],tax=[0,0,0,0,0],evs3=0.7,evs5=0.7,optcash=0),
 'Base':dict(g=[0.251,0.18,0.14,0.11,0.09],opm=[0.02,0.05,0.08,0.10,0.12],dil=0.035,sh0=FD0,int_=[10,9,7,5,3],tax=[0,0,0,0.05,0.10],evs3=1.4,evs5=1.5,optcash=0),
 'Bull':dict(g=[0.466,0.4375,0.391,0.344,0.302],opm=[0.05,0.10,0.15,0.19,0.22],dil=0.02,sh0=ALLIN,int_=[8,6,3,0,-5],tax=[0,0,0,0.10,0.15],evs3=4.5,evs5=4.0,optcash=OPT_CASH),
}
out={}
for name,s in sc.items():
    rev=REV26; nd=ND0 - s['optcash']; sh=s['sh0']; rows=[]
    for i,yr in enumerate(range(2027,2032)):
        prev=rev; rev=rev*(1+s['g'][i]); ebit=rev*s['opm'][i]
        intr=s['int_'][i]; pbt=ebit-intr; tax=max(0,pbt)*s['tax'][i]; ni=pbt-tax
        # FCF = NI + D&A 2.5% + SBC 2.5% - capex/software 2.0% + deferred rev build 18% of delta rev
        fcf=ni+rev*0.025+rev*0.025-rev*0.02+0.15*(rev-prev)
        nd=nd-fcf
        sh=sh*(1+s['dil'])
        rows.append(dict(yr=yr,rev=rev,g=s['g'][i],opm=s['opm'][i],ebit=ebit,intr=intr,tax=tax,ni=ni,fcf=fcf,fcfm=fcf/rev,nd=nd,sh=sh))
    out[name]=rows
    for r in rows:
        print(name,r['yr'],*(f"{k}={r[k]:.1f}" if isinstance(r[k],float) else f"{k}={r[k]}" for k in ['rev','ebit','intr','tax','ni','fcf','nd','sh']),f"g={r['g']:.1%} opm={r['opm']:.0%} fcfm={r['fcfm']:.1%}")
    for yi,mult in [(2,s['evs3']),(4,s['evs5'])]:
        r=rows[yi]; ev=mult*r['rev']; eq=ev-r['nd']; px=eq/r['sh']
        print(f"  {name} FY{r['yr']}: EV/S {mult}x EV={ev:.0f} netdebt={r['nd']:.0f} equity={eq:.0f} sh={r['sh']:.1f} px=${px:.2f} mult={px/P0:.2f}x EV/EBIT={ev/r['ebit'] if r['ebit']>0 else float('nan'):.1f}")
# minimum 5x conditions grid at FY31
print('--- 5x/10x grid FY2031 (shares 245M, net cash +300M)')
for rev in [1200,1500,1800,2100,2500,2800]:
    for m in [2.0,3.0,4.0,5.0]:
        px=(rev*m+300)/245
        print(rev,m,round(px,2),round(px/P0,2))
