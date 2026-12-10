# Stage-4 resolved base case for MBUU. Inputs cited in resolve_MBUU.md.
P0=20.66
def run(rev, mgn, mult, bb_share, earnout_cash=35.0, fd0=20.59, nd0=133.41, q4_fcf=15.0,
        tra0=38.7, tra_pay=3.3, other_cash=4.0, da=52.0, sbc_pct=0.0055, capex_pct=0.035,
        nwc_pct=0.12, rate=0.055, tax=0.25, verbose=False, price_guess=None):
    nd=nd0-q4_fcf; tra=tra0; sh=fd0; prev=1026.0
    n=len(rev)
    pg = price_guess or [P0]*n
    rows=[]
    for i,(r,m) in enumerate(zip(rev,mgn)):
        e=r*m; sbc=r*sbc_pct; intr=max(nd,0)*rate
        ebt=e-da-sbc-intr-other_cash; tx=max(ebt,0)*tax
        ni=ebt-tx
        capex=r*capex_pct; dnwc=(r-prev)*nwc_pct; prev=r
        tp=min(tra_pay,tra); tra-=tp
        eo=earnout_cash/3 if i<3 else 0.0
        fcf=e-intr-tx-capex-dnwc-other_cash-tp
        post=fcf-eo
        bb=max(post,0)*bb_share
        px=pg[i]
        sh=sh + sbc/px - bb/px
        nd=nd - post + bb
        rows.append(dict(yr=2027+i,rev=r,ebitda=e,ni=ni,fcf=fcf,eo=eo,bb=bb,nd=nd,sh=sh,px=px))
    ev=rev[-1]*mgn[-1]*mult
    eq=ev-nd-tra
    price=eq/sh
    return rows, ev, eq, price, tra
def solve(rev,mgn,mult,bb_share,**kw):
    pg=[P0]*len(rev)
    for _ in range(50):
        rows,ev,eq,price,tra=run(rev,mgn,mult,bb_share,price_guess=pg,**kw)
        new=[P0+(price-P0)*(i+1)/len(rev) for i in range(len(rev))]
        if max(abs(a-b) for a,b in zip(new,pg))<1e-4: break
        pg=new
    return rows,ev,eq,price,tra
if __name__=='__main__':
    rev=[1045,1090,1135,1170,1200]; mgn=[0.090,0.100,0.108,0.112,0.115]
    rows,ev,eq,price,tra=solve(rev,mgn,6.5,0.35)
    for r in rows: print({k:round(v,2) for k,v in r.items()})
    print('BASE EV',round(ev,1),'eq',round(eq,1),'TRA',round(tra,1),'price',round(price,2),'mult',round(price/P0,2))
    for mult in [5.0,5.5,6.0,7.0,8.0]:
        print('exit',mult, round(solve(rev,mgn,mult,0.35)[3]/P0,2))
    for m5 in [0.095,0.105,0.125]:
        mg=[0.09,0.10]+[0.10+(m5-0.10)*k/3 for k in (1,2,3)]
        print('m5',m5, round(solve(rev,mg,6.5,0.35)[3]/P0,2))
    # Bear scenario: 2027-28 downturn
    rb=[960,900,950,990,1020]; mb=[0.065,0.055,0.070,0.080,0.085]
    rows,ev,eq,price,tra=solve(rb,mb,5.5,0.0,earnout_cash=10.0)
    print('BEAR price',round(price,2),round(price/P0,2),'nd',round(rows[-1]['nd'],1),'sh',round(rows[-1]['sh'],2))
    # Bull scenario: boom; 1,500M at 17.5% by Y5
    ru=[1080,1200,1330,1430,1500]; mu=[0.10,0.125,0.15,0.165,0.175]
    for mult in [6.5,7.0,8.0]:
        rows,ev,eq,price,tra=solve(ru,mu,mult,0.5,earnout_cash=84.2)
        print('BULL',mult,'price',round(price,2),round(price/P0,2),'ebitda',round(1500*.175,1),'nd',round(rows[-1]['nd'],1),'sh',round(rows[-1]['sh'],2))
    # what EBITDA needed for 5x at Y5 with bull net cash/shares
    rows,ev,eq,price,tra=solve(ru,mu,7.0,0.5,earnout_cash=84.2)
    nd=rows[-1]['nd']; sh=rows[-1]['sh']
    for mult in [6.5,7,8,9]:
        print('EBITDA needed for 5x at',mult,'x:', round((5*P0*sh+nd+tra)/mult,1))
