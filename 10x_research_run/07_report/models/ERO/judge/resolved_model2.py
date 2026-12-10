# Segment-calibrated resolved model (9M-26 FS note 3 segment costs; lbs derived)
P0=22.41; LB=2204.62
# 9M-26 calibration (FS note 3, verified): Caraiba CoP 187.0 + sales 10.2 = 197.2; Tucuma CoP 95.0 + sales 25.9 = 120.9
# lbs sold 9M-26: total 116.05M (MD&A, cited by both sides); Tucuma ~ revenue 328.8 / realized 5.84 = 56.3M lb; Caraiba = 59.7M lb
CAR_ANN=197.2/0.75; CAR_LB=59.7/0.75      # 263M$, 79.6M lb
TUC_ANN=120.9/0.75; TUC_LB=56.3/0.75      # 161M$, 75.1M lb
car_fixed=0.60*CAR_ANN; car_var=0.40*CAR_ANN/CAR_LB
tuc_var=(25.9/0.75)/TUC_LB; tuc_fixed=TUC_ANN-tuc_var*TUC_LB
def run(cu=5.40, gold=3500, car=None, tuc=None, mult=5.0, furnas=500.0, nd0=320.0, capex=None,
        tax=0.20, infl=0.025, brl=0.93, verbose=True, royalty_extra=0.0):
    car=car or {2027:41,2028:45,2029:46,2030:46,2031:45}
    tuc=tuc or {2027:26,2028:35,2029:34,2030:31,2031:27}
    capex=capex or {2027:290,2028:250,2029:235,2030:235,2031:235}
    xm={2027:40,2028:45,2029:45,2030:45,2031:35}; xs={2027:15}
    nd=nd0; sh=105.8; out={}
    for i,y in enumerate(range(2027,2032)):
        f=brl*(1+infl)**(i+1)
        cl=car[y]*1000*LB/1e6; tl=tuc[y]*1000*LB/1e6
        ccost=(car_fixed+car_var*cl)*f
        tfix=tuc_fixed*(0.85 if y==2027 else 1.0)  # partial care&maintenance during 2027 halt
        tcost=(tfix+tuc_var*tl)*f
        lbs=cl+tl
        rev=lbs*cu+25+ (xm[y]+xs.get(y,0))*gold*0.85/1000
        cost=ccost+tcost+(xm[y]*1850+xs.get(y,0)*700)/1000*(1+infl)**(i+1)+55*(1+infl)**(i+1)
        cost+=royalty_extra*lbs*max(cu-5.40,0)   # extra price-linked costs (CFEM, profit share) above base deck
        e=rev-cost
        da=160 if y==2027 else 175
        intr=0.065*460-0.03*max(-nd,0)
        ebt=e-da-18-intr; tx=max(ebt,0)*tax; ni=ebt-tx
        fcf=e-capex[y]-intr-tx-20
        nd-=fcf; sh*=1.007
        out[y]=dict(rev=rev,e=e,ni=ni,fcf=fcf,nd=nd,sh=sh,u=(ccost+tcost)/lbs,kt=car[y]+tuc[y])
        if verbose: print(f"{y} kt {car[y]+tuc[y]} rev {rev:6.0f} EBITDA {e:5.0f} ({e/rev:5.1%}) Cu cash cost/lb {(ccost+tcost)/lbs:4.2f} NI {ni:5.0f} EPS {ni/sh:5.2f} FCF {fcf:5.0f} ({fcf/rev:5.1%}) net debt {nd:6.0f} sh {sh:5.1f}")
    o=out[2031]; eq=mult*o['e']+furnas-o['nd']-6
    px=eq/o['sh']
    if verbose: print(f"  Y5: EV {mult*o['e']:.0f} + Furnas {furnas:.0f} + net cash {-o['nd']:.0f} - NCI 6 = equity {eq:.0f}; price {px:.2f}; x P0 {px/P0:.2f}")
    return out,eq,px
if __name__=='__main__':
    print('calib: car fixed %.0f var %.2f; tuc fixed %.0f var %.2f'%(car_fixed,car_var,tuc_fixed,tuc_var))
    print('== RESOLVED BASE'); run()
    print('== Y3 (2029) value at 5.0x:'); o,_,_=run(verbose=False); y=o[2029]; eq=5*y['e']+500*0.6-y['nd']-6; print('  Y3 price %.2f x %.2f'%(eq/y['sh'],eq/y['sh']/P0))
    print('== futures deck 5.85'); run(cu=5.85)
    print('== 5.5x'); run(mult=5.5)
    print('== bear vols (Car 40/44/46/46/45, Tuc 24/34/33/28/24) + 5.35'); run(cu=5.35, car={2027:40,2028:44,2029:46,2030:46,2031:45}, tuc={2027:24,2028:34,2029:33,2030:28,2031:24})
    print('== bull vols + futures + 5.5x + Furnas 1799'); run(cu=5.85, car={2027:42,2028:47,2029:48,2030:48,2031:48}, tuc={2027:30,2028:36,2029:35,2030:32,2031:28}, mult=5.5, furnas=1799)
    print('== copper bear deck 4.50/4.25'); 
    for cu in [4.25,4.5]: run(cu=cu, mult=5.0, furnas=100)
    print('== reverse solve 5x (bull vols 81/90/92/90/87, Furnas 3300, gold 4500, extra price-linked cost 0.05/lb per $ above 5.40)')
    bc={2027:47,2028:52,2029:54,2030:54,2031:54}; bt={2027:34,2028:38,2029:38,2030:36,2031:33}
    for m in [7.5,10]:
        for cu in [6.5,7.0,7.5,8.0,8.5,12,13,14]:
            o,eq,px=run(cu=cu,gold=4500,car=bc,tuc=bt,mult=m,furnas=3300,verbose=False,royalty_extra=0.05)
            print(f"  mult {m} cu {cu}: price {px:.1f} = {px/P0:.2f}x")
