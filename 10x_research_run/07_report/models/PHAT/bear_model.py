"""Red-team corrected bridge for PHAT. All starting figures from 10-Q Q3-26 (accn 0001193125-26-436961) unless noted."""
import json, math
P0=5.18
def run(rev, gm, opex, milestones, dil, rif_rate=0.085, exit_y5_ebitda=1.0, y3_mult=None, label='', ncash_haircut=0.0, disc=0.12, sbc=25.0):
    cash=184.558; paid=36.4; tl=175.0; shares=89.16
    # Q4-26 stub (guidance midpoint): rev 100.2, GM 78.5%, non-GAAP opex implied 66.8 (FY guide mid 240 - 9M 173.2)
    q4=100.2; cash += q4*0.785 - 66.8 - tl*0.0985/4 - rif_rate*q4 - 5 + 1.5; paid += rif_rate*q4
    out={}; prev=317.5
    for i,y in enumerate(range(2027,2032)):
        r=rev[i]; e=r*gm[i]-opex[i]-milestones[i]   # cash EBITDA (SBC excluded, paid in shares)
        ebitda_gaap=e-sbc
        tl_int=tl*0.0985 if y<2029 else (126*0.0985*1/12 if y==2029 else 0)
        amort = 52.5 if y==2028 else (126.0 if y==2029 else 0)  # 126 incl 3.5 final fee
        rif=min(rif_rate*r, 550-paid); paid+=rif
        trueup=0
        if y==2028 and paid<275: trueup=275-paid; paid=275
        tax=0.05*max(0,e-tl_int)
        nwc=0.05*(r-prev); prev=r
        intinc=0.035*cash
        fcf=e-tl_int-rif-tax-nwc+intinc
        cash += fcf - amort - trueup
        if y==2028: tl=0
        shares*= (1+dil)
        out[y]=dict(rev=r,ebitda_cash=round(e,1),ebitda_gaap=round(ebitda_gaap,1),rif=round(rif,1),trueup=round(trueup,1),fcf_eq=round(fcf,1),cash_end=round(cash,1),rif_paid_cum=round(paid,1),shares=round(shares,2))
    # Y5 value (Dec-2031): brand ~5 months to LOE -> exit_y5_ebitda x 2031 cash EBITDA; RIF remaining to cap at face
    e31=out[2031]['ebitda_cash']; rem31=550-out[2031]['rif_paid_cum']
    eq5=exit_y5_ebitda*e31 + out[2031]['cash_end']*(1-ncash_haircut) - rem31
    px5=eq5/out[2031]['shares']
    # Y3 value (Dec-2029): DCF of remaining brand cash flows 2030, 2031, Jan-May 2032 (+10% tail) after tax, less PV of remaining RIF
    e30=out[2030]['ebitda_cash']; e32=e31*5/12*1.0 + 0.10*e31
    pv_brand=e30*0.95/(1+disc)**0.5 + e31*0.95/(1+disc)**1.5 + e32*0.95/(1+disc)**2.5
    rem29=550-out[2029]['rif_paid_cum']; pv_rif=rem29*0.85
    eq3=pv_brand + out[2029]['cash_end'] - pv_rif
    if y3_mult: eq3_mult = y3_mult*out[2029]['ebitda_gaap'] + out[2029]['cash_end'] - rem29
    else: eq3_mult=None
    px3=eq3/out[2029]['shares']
    res=dict(label=label, years=out, y3_equity=round(eq3,0), y3_price=round(px3,2), y3_mult_P0=round(px3/P0,2),
             y5_equity=round(eq5,0), y5_price=round(px5,2), y5_mult_P0=round(px5/P0,2),
             y3_equity_at_peer_multiple=None if eq3_mult is None else round(eq3_mult,0),
             min_cash_2028_end=out[2028]['cash_end'])
    return res
# Bull base replica (approx): 470/575/660/715/770; GM 79%; opex to 300; milestones assumed 0 (bull "as modeled", UNVERIFIED); dil 3%; RIF 8%
bullbase=run([470,575,660,715,770],[0.79]*5,[255,275,290,300,300],[0,0,0,0,0],0.03,rif_rate=0.08,label='bull-base replica (approx)', y3_mult=4.5)
# Red-team corrected base: exclusivity upheld, but slower revenue, GM 78%, opex per mgmt ~260 run-rate + BD, Takeda milestones 100M (assumption), dil 4.5%, RIF 8.5%
corr=run([450,540,610,655,690],[0.78]*5,[260,280,300,315,325],[0,25,25,25,25],0.045,rif_rate=0.085,label='red-team corrected base', ncash_haircut=0.0)
corr_h=run([450,540,610,655,690],[0.78]*5,[260,280,300,315,325],[0,25,25,25,25],0.045,rif_rate=0.085,label='corrected base, 25% haircut on cash (BD spend at avg small-cap BD returns)', ncash_haircut=0.25)
# Red-team bull: 500/650/800/900/980
rbull=run([500,650,800,900,980],[0.785]*5,[260,290,320,340,350],[0,25,25,50,25],0.035,label='red-team bull (win + PRN NERD)')
for r in (bullbase,corr,corr_h,rbull):
    print(json.dumps({k:v for k,v in r.items() if k!='years'}))
    for y,v in r['years'].items(): print('  ',y,v)
json.dump(dict(bullbase=bullbase,corr=corr,corr_h=corr_h,rbull=rbull),open('/tmp/claude-0/s/834364320345/scratchpad/PHAT/bear_model_out.json','w'),indent=1)
