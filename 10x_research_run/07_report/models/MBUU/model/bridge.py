# MBUU scenario bridge. All base inputs from SEC 10-Q (acc 0001590976-26-000078) / 8-K Ex-99.1 / IBKR P0.
P0=20.19
SH0=20.589951   # FD shares (TSM) M: 19,653,313 ClA (cover 2026-11-02) + 270,419 LLC units + 294,319 vested dir RSUs + 371,900 unvested RSU/RSA
DEBT0=173.75; CASH0=40.344
ND0=DEBT0-CASH0
TRA0=38.672; EARNOUT_FV=29.268
REV26=235.698+295.537+252.941+242.0   # CY2026E: 3 actual quarters + Q4 guide midpoint
EB26=22.741+31.393+14.345+14.0
DA=52.0
years=[2027,2028,2029,2030,2031]
S={
 'Bear':dict(rev=[960,900,960,1010,1050], m=[0.075,0.065,0.08,0.085,0.09], mult=5.5, earn=[5,0,0], bb=0.0, tra=[1,1,1,1,1], price_guess=[16,13,14,16,17]),
 'Base':dict(rev=[1080,1150,1220,1280,1340], m=[0.095,0.11,0.125,0.135,0.14], mult=7.0, earn=[10,10,9.3], bb=0.5, tra=[2,3,4,4,5], price_guess=[24,30,37,43,48]),
 'Bull':dict(rev=[1150,1300,1450,1560,1650], m=[0.12,0.15,0.175,0.19,0.20], mult=9.0, earn=[28,28,28.2], bb=0.6, tra=[3,4,6,7,8], price_guess=[35,60,95,125,150]),
}
def run(name,p,verbose=False):
    nd=ND0; sh=SH0; tra_left=TRA0; earn_left=EARNOUT_FV; prev=REV26; rows=[]
    pg=p['price_guess']
    for i,y in enumerate(years):
        r=p['rev'][i]; eb=r*p['m'][i]; sbc=0.006*r
        ebit=eb-DA-sbc
        intr=max(nd,0)*0.06
        pretax=ebit-intr; tax=max(pretax,0)*0.25
        ni=pretax-tax
        capex=0.035*r; dnwc=0.12*(r-prev); prev=r
        tra=p['tra'][i]
        fcf=eb-capex-intr-tax-dnwc-tra
        earn=p['earn'][i] if i<3 else 0
        bb=max(fcf-earn,0)*p['bb']
        nd=nd-fcf+earn+bb
        tra_left-=tra; earn_left=max(earn_left-earn,0) if name!='Bull' else max(sum(p['earn'][i+1:3]) if i<2 else 0,0)
        sh=sh-bb/pg[i]+sbc/pg[i]
        ev=p['mult']*eb
        eq=ev-nd-max(tra_left,0)-(earn_left if i<2 else 0)
        px=eq/sh
        rows.append(dict(y=y,rev=r,m=p['m'][i],eb=eb,ebit=ebit,opm=ebit/r,intr=intr,tax=tax,ni=ni,fcf=fcf,fcfm=fcf/r,earn=earn,bb=bb,nd=nd,sh=sh,ev=ev,eq=eq,px=px,mult=px/P0,pe=px/(ni/sh) if ni>0 else None))
    return rows
if __name__=='__main__':
    print('ND0',round(ND0,1),'REV26',round(REV26,1),'EB26',round(EB26,1), 'EB26 margin',round(EB26/REV26,3))
    for n,p in S.items():
        print('==',n,'exit EV/EBITDA',p['mult'])
        for r in run(n,p):
            print(r['y'], 'rev',round(r['rev']), 'adjEBm',f"{r['m']:.1%}", 'adjEB',round(r['eb'],1),'EBIT',round(r['ebit'],1),f"opm {r['opm']:.1%}",'int',round(r['intr'],1),'tax',round(r['tax'],1),'NI',round(r['ni'],1),'FCF',round(r['fcf'],1),f"fcfm {r['fcfm']:.1%}",'earnout',r['earn'],'buyback',round(r['bb'],1),'ND',round(r['nd'],1),'sh',round(r['sh'],2),'EV',round(r['ev']),'Eq',round(r['eq']),'px',round(r['px'],2),'xP0',round(r['mult'],2),'P/E',round(r['pe'],1) if r['pe'] else None)
