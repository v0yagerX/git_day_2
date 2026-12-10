"""ERO red-team bridge. All unit costs calibrated to 9M-26 segment note (Q3-26 6-K acc 0001628280-26-068971)."""
import numpy as np
LB=2204.62
P0=21.66; SH0=105.82  # FD shares (bull TSM at P0 ~ same; options net slightly lower at 21.66)
YEARS=[2027,2028,2029,2030,2031]
# 9M-26 calibration
CAR_COST_T = (187.002+10.202)/3.307493   # $M per Mt processed incl sales exp -> $/t = 59.6
TUC_PROD_T = 95.016/2.093269               # $/t production cost = 45.4
TUC_SALES_LB = 25.872/57.254               # $/lb sold freight = 0.45
# fixed/variable split: 9M-26 annualized Tucuma production cost 126.7M on 2.79Mt -> fixed 50 + 27.5/t; Caraiba 262.9M on 4.41Mt -> fixed 90 + 39.2/t
FXADJ=0.925  # BRL 5.69 (2026-12-09) vs ~5.15 avg Apr-Oct 2026; ~80% of opex BRL-denominated
def run(sc):
    cu=sc['cu']; au=sc['au']
    nd=sc['nd0']; sh=SH0; out={}
    for k,y in enumerate(YEARS):
        infl=FXADJ*1.025**(k+1)
        car_kt=sc['car'][k]; tuc_kt=sc['tuc'][k]; tuc_mt=sc['tuc_mt'][k]; car_mt=sc['car_mt'][k]
        sold_lb=(car_kt+tuc_kt)*0.97*LB/1e3   # Mlb sold (payability ~97%)
        cu_rev=sold_lb*cu[k]
        car_byp=25*au[k]/3500
        xav_oz=sc['xav'][k]; stock_oz=sc['stock'][k]
        au_rev=(xav_oz+stock_oz)*au[k]*0.85/1e3 + car_byp
        rev=cu_rev+au_rev
        car_cost=(90+39.2*car_mt)*infl
        tuc_cost=(50+27.5*tuc_mt)*infl + tuc_kt*0.97*LB/1e3*TUC_SALES_LB
        xav_cost=(xav_oz*2150+stock_oz*700)/1e3*infl   # mined C1 ~$1,900 + royalties/sales; stockpile C1 $621-700
        royalty=0.02*cu_rev   # CFEM-type royalties partly in cost already; keep small extra
        ga=55*infl
        ebitda=rev-car_cost-tuc_cost-xav_cost-ga-royalty*0  # royalty already embedded in segment costs
        da=sc['da'][k]
        ebit=ebitda-da-18   # SBC 18
        interest=max(0.07*nd,10)+5
        tax=max(0,0.20*(ebit-interest))
        sust=sc['sust'][k]*infl; growth=sc['growth'][k]; furnas=sc['furnas_capex'][k]
        fcf=ebitda-interest-tax-sust-growth-furnas-20  # 20 = leases
        eq=sc['equity'][k]
        if eq: sh+=eq/sc['eq_px']; 
        nd=nd-fcf-eq
        sh*=1.007
        ni=ebit-interest-tax
        out[y]=dict(rev=rev,cu_kt=car_kt+tuc_kt,ebitda=ebitda,ebitda_m=ebitda/rev,ni=ni,fcf=fcf,nd=nd,sh=sh)
    return out
def value(o,y,mult,furnas_val,stream=95):
    r=o[y]; ev=mult*r['ebitda']
    eqv=ev+furnas_val-r['nd']-stream
    px=eqv/r['sh']
    return eqv,px,px/P0
def pr(name,sc,m3,m5,f3,f5):
    o=run(sc)
    print('==',name)
    for y in YEARS:
        r=o[y]; print(y, f"rev {r['rev']:.0f} cu_kt {r['cu_kt']:.0f} ebitda {r['ebitda']:.0f} ({r['ebitda_m']*100:.0f}%) NI {r['ni']:.0f} FCF {r['fcf']:.0f} ND {r['nd']:.0f} sh {r['sh']:.1f} EPS {r['ni']/r['sh']:.2f}")
    for y,m,f in [(2029,m3,f3),(2031,m5,f5)]:
        eqv,px,mu=value(o,y,m,f); print(f"  {y}: mult {m}x Furnas {f} -> equity {eqv:.0f}  px ${px:.2f}  {mu:.2f}x P0")
    return o
base=dict(cu=[5.35]*5, au=[3500]*5, nd0=320,
  car=[40,44,46,46,45], car_mt=[4.4,4.5,4.5,4.5,4.5],
  tuc=[24,34,33,28,24], tuc_mt=[2.6,3.8,3.8,3.8,3.8],
  xav=[45,45,45,45,35], stock=[15,0,0,0,0],
  da=[175,190,190,185,180], sust=[170,170,165,160,155], growth=[70,45,35,35,35],
  furnas_capex=[30,35,40,60,80], equity=[0,0,0,0,0], eq_px=30)
bear=dict(base, cu=[4.50,4.25,4.25,4.25,4.25], au=[3000]*5, tuc=[12,30,30,26,22], tuc_mt=[1.3,3.5,3.7,3.8,3.8],
  car=[38,42,44,44,43], xav=[40,40,40,35,25], furnas_capex=[30,30,20,10,10])
bull=dict(base, cu=[6.50,7.00,7.00,7.50,7.50], au=[4500]*5, tuc=[30,37,37,33,29], tuc_mt=[3.2,4.0,4.0,4.0,4.0],
  car=[44,49,50,50,49], car_mt=[4.5,4.6,4.6,4.6,4.6], xav=[55,55,55,50,45], furnas_capex=[40,100,250,350,350])
# bull's own base deck with my ops (isolate deck effect)
base_bulldeck=dict(base, cu=[5.45,5.75,5.85,5.85,5.85])
ob=pr('CORRECTED BASE (flat realized $5.35; Furnas pre-LI)',base,5.0,5.0,250,450)
pr('BASE ops but bull copper deck (futures x0.95)',base_bulldeck,5.0,5.0,250,450)
pr('BASE ops, bull deck, bull multiple 5.5x, bull Furnas',base_bulldeck,5.5,5.5,748,1799)
pr('CORRECTED BEAR',bear,4.5,4.5,100,100)
pr('CORRECTED BULL',bull,7.0,7.0,1200,2500)
# reverse-solve copper for 5x at 2031 under bull volumes, 7.5x and 10x, Furnas 3.3B
for mult in [7.5,10.0]:
    for c in np.arange(5.0,20.0,0.05):
        sc=dict(bull, cu=[c]*5)
        o=run(sc); eqv,px,mu=value(o,2031,mult,3300)
        if mu>=5: print(f'5x at 2031 needs flat realized Cu ~${c:.2f}/lb at {mult}x (bull vols, Furnas 3.3B)'); break
    for c in np.arange(5.0,30.0,0.05):
        sc=dict(bull, cu=[c]*5)
        o=run(sc); eqv,px,mu=value(o,2031,mult,3300)
        if mu>=10: print(f'10x at 2031 needs flat realized Cu ~${c:.2f}/lb at {mult}x'); break
