P0=27.25
def run(g, margins, mult, cash0=15.0, sh0=10.81, sbc=12.0, gross_iss=0.035, buy_frac=0.5, capex=60.0, da=54.0, restr=5.0, tax=0.27, intr=3.0, verbose=False):
    rev=2362.0; sh=sh0; cash=cash0
    # iterate price path guess
    px_guess=None
    for it in range(30):
        rev=2362.0; sh=sh0; cash=cash0; rows=[]
        for y,m in enumerate(margins,1):
            rev*=1+g
            ebit=rev*m; ebitda=ebit+da
            ni=(ebit-intr-restr)*(1-tax)
            fcf=ni+da+sbc-capex            # cash FCF incl. SBC add-back
            true_fcf=fcf-sbc               # after paying for SBC dilution
            # price this year: interpolate P0 -> terminal guess
            px = P0 + (px_guess-P0)*y/len(margins) if px_guess else P0
            # gross issuance in shares: SBC dollars / price, net of ~20% withholding
            iss = sbc/px*0.8
            buy_usd = sbc*0.8 + max(true_fcf,0)*buy_frac
            buy_sh = buy_usd/px
            sh = sh + iss - buy_sh
            cash += fcf - buy_usd
            rows.append((y,round(rev),round(m*100,2),round(ebit,1),round(ni,1),round(fcf,1),round(buy_usd,1),round(sh,2),round(cash,1),round(px,1)))
        ev=(ebit+da)*mult
        eq=ev+cash
        px_t=eq/sh
        if px_guess and abs(px_t-px_guess)<0.01: break
        px_guess=px_t
    if verbose:
        print('y rev m% ebit ni fcf buyback shares avgNetCash px_assumed')
        for r in rows: print(r)
    return dict(ev=round(ev),cash=round(cash),sh=round(sh,2),px=round(px_t,2),mult=round(px_t/P0,2),eps=round(ni/sh,2),pe=round(px_t/(ni/sh),1) if ni>0 else None, shchg_pa=round(((sh/sh0)**(1/len(margins))-1)*100,2))
print('CORRECTED BASE (-0.5%/yr rev; margin 1.8->2.25%; 3.5x; avg-year net cash start +15M; 50% of post-SBC FCF to buybacks)')
print(run(-0.005,[0.018,0.019,0.020,0.021,0.0225],3.5,verbose=True))
print('Base with 100% buyback:', run(-0.005,[0.018,0.019,0.020,0.021,0.0225],3.5,buy_frac=1.0))
print('Base with YE net cash convention (+60M start):', run(-0.005,[0.018,0.019,0.020,0.021,0.0225],3.5,cash0=60))
print('Base, 2.5% terminal margin, flat rev:', run(0.0,[0.019,0.021,0.023,0.024,0.025],3.5))
print('Bull-input base (3.0%, +1%, 3.5x):', run(0.01,[0.02,0.023,0.025,0.028,0.03],3.5,cash0=15))
print('Corrected bull (5.5%, +2.5%, 4.5x, 100% buyback):', run(0.025,[0.025,0.033,0.042,0.05,0.055],4.5,buy_frac=1.0,capex=65))
print('Bull-bull (7%, +3.5%, 5x, 100% buyback):', run(0.035,[0.03,0.04,0.053,0.062,0.07],5.0,buy_frac=1.0,capex=65))
print('Bear (-2%, 0% margin, 3.0x):', run(-0.02,[0.012,0.008,0.004,0.002,0.0],3.0,buy_frac=0.0))
print('---- FINAL corrected base: restr 8M/yr (FY25 5.0, FY26 9.3, 9M FY27 ~14.9 excl gains), WC drag 5M/yr via capex+5')
fb=run(-0.005,[0.018,0.019,0.020,0.021,0.0225],3.5,restr=8.0,capex=65.0,verbose=True)
print(fb)
for mult in [3.0,3.5,4.0,4.5]:
    print('exit',mult, run(-0.005,[0.018,0.019,0.020,0.021,0.0225],mult,restr=8.0,capex=65.0)['mult'])
for m in [0.015,0.0225,0.03]:
    print('terminal margin',m, run(-0.005,[0.018,0.019,0.020,0.021,m],3.5,restr=8.0,capex=65.0)['mult'])
