# Stage-4 resolved base case for ERO. Inputs documented in resolve_ERO.md.
import sys
P0=22.41
LB_PER_T=2204.62
def run(cu_real=5.40, gold=3500, vols=None, mult=5.0, furnas=500.0, start_nd=320.0,
        capex=None, tax=0.20, stream_deduct=0.0, verbose=True, cost_infl=0.025, brl_adj=0.93):
    vols = vols or {2027:67,2028:80,2029:80,2030:77,2031:72}
    capex = capex or {2027:290,2028:250,2029:230,2030:230,2031:230}
    xav_mined={2027:40,2028:45,2029:45,2030:45,2031:35}   # koz
    xav_stock={2027:15}                                    # koz, ends mid-2027
    nd=start_nd; shares=105.8; out={}
    for i,y in enumerate(range(2027,2032)):
        kt=vols[y]; lbs=kt*1000*LB_PER_T/1e6               # M lb
        cu_rev=lbs*cu_real
        byp=25.0
        unit=2.74*brl_adj*(1+cost_infl)**(i+1)*(75.0/kt)**0.3
        cu_cost=lbs*unit
        g_oz=xav_mined[y]+xav_stock.get(y,0)
        g_rev=g_oz*gold*0.85/1000
        g_cost=(xav_mined[y]*1850+xav_stock.get(y,0)*700)/1000
        ga=55.0
        ebitda=cu_rev+byp+g_rev-cu_cost-g_cost-ga
        rev=cu_rev+byp+g_rev
        da=160 if y<2028 else 175
        sbc=18.0
        interest=0.065*460 - (0.03*max(-nd,0))
        ebt=ebitda-da-sbc-interest
        taxes=max(ebt,0)*tax
        ni=ebt-taxes
        fcf=ebitda-capex[y]-interest-taxes-20.0          # leases 20
        nd=nd-fcf
        shares*=1.007
        out[y]=dict(kt=kt,rev=rev,ebitda=ebitda,margin=ebitda/rev,ni=ni,fcf=fcf,nd=nd,shares=shares,unit=unit,eps=ni/shares)
        if verbose:
            print(f"{y} kt {kt} rev {rev:7.0f} EBITDA {ebitda:6.0f} ({ebitda/rev:5.1%}) unitcost {unit:4.2f} NI {ni:6.0f} EPS {ni/shares:5.2f} FCF {fcf:6.0f} netdebt {nd:6.0f} sh {shares:6.1f}")
    y=out[2031]
    eq=mult*y['ebitda']+furnas-y['nd']-stream_deduct-6.0
    px=eq/y['shares']
    if verbose: print(f"Y5 equity {eq:7.0f} price {px:6.2f} xP0 {px/P0:4.2f}")
    return out,eq,px
if __name__=='__main__':
    print('== Resolved base'); run()
    print('== Sens: futures deck 5.85 realized'); run(cu_real=5.85)
    print('== Sens: 5.5x'); run(mult=5.5)
    print('== Sens: bear vols + 5.35'); run(cu_real=5.35, vols={2027:64,2028:78,2029:79,2030:74,2031:69})
    print('== Sens: bull vols + futures deck + 5.5x + Furnas 1799 (no raise)'); run(cu_real=5.85, vols={2027:72,2028:83,2029:83,2030:80,2031:76}, mult=5.5, furnas=1799)
    print('== Sens: gold spot 3863'); run(gold=3863)
    print('== Reverse: realized Cu for 5x at 7.5x, bull vols, Furnas 3300')
    for cu in [7.5,8.0,8.25,8.5,9.0]:
        o,eq,px=run(cu_real=cu, vols={2027:81,2028:90,2029:92,2030:90,2031:87}, mult=7.5, furnas=3300, gold=4500, verbose=False)
        print(cu, round(px,1), round(px/P0,2))
    for cu in [6.5,7.0,7.25,7.5]:
        o,eq,px=run(cu_real=cu, vols={2027:81,2028:90,2029:92,2030:90,2031:87}, mult=10, furnas=3300, gold=4500, verbose=False)
        print('10x mult',cu, round(px,1), round(px/P0,2))
    for cu in [11,12,13]:
        o,eq,px=run(cu_real=cu, vols={2027:81,2028:90,2029:92,2030:90,2031:87}, mult=10, furnas=3300, gold=4500, verbose=False)
        print('10x mult (for 10x P0)',cu, round(px,1), round(px/P0,2))
