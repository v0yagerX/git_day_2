import json
P0=8.90; FD0=35.439; ND0=229.7  # $M, Q3 FY26 seasonal net debt (266.4-36.7)
def scen(name, rev, m, mult, fcf, div_ps=0.28, bb_usd=0.0, bb_px=12.0, gross_iss=1.1, extra=0.0):
    ebit=rev*m
    cum_fcf=sum(fcf)
    divs=sum(div_ps*FD0 for _ in fcf)
    shares=FD0+gross_iss*len(fcf)-bb_usd*len(fcf)/bb_px
    nd=ND0-(cum_fcf-divs-bb_usd*len(fcf))+extra
    ev=ebit*mult; eq=ev-nd; px=eq/shares
    return dict(name=name,rev=rev,margin=m,ebit=round(ebit,1),mult=mult,cum_fcf=cum_fcf,divs=round(divs,1),buybacks=bb_usd*len(fcf),
                shares=round(shares,2),net_debt=round(nd,1),ev=round(ev,1),equity=round(eq,1),price=round(px,2),x_P0=round(px/P0,2))
out=[]
# Bear-team corrected base: rev ~2,900 (+0.4%/yr), 3.25% EBIT, 6.0x, FCF ramp 35->60, buybacks just offset gross issuance
out.append(scen('Base (corrected)',2900,0.0325,6.0,[35,45,52,57,60],bb_usd=12.0,bb_px=11.0,gross_iss=1.2))
# Sensitivity: bull's 4.0% margin but 6.0x, bull revenue
out.append(scen('Base: bull margin, 6.0x',2990,0.040,6.0,[35,45,52,57,60],bb_usd=12.0,bb_px=11.0,gross_iss=1.2))
out.append(scen('Base: 3.25%, bull 6.5x',2900,0.0325,6.5,[35,45,52,57,60],bb_usd=12.0,bb_px=11.0,gross_iss=1.2))
# Bear: Famous ~0%, BP ~7% after Vietnam 301 tariffs: rev 2,650, EBIT 1.5%, 6.5x on trough, FCF 15-25, no buybacks, issuance 1.4M/yr
out.append(scen('Bear (corrected)',2650,0.015,6.5,[20,15,15,20,20],bb_usd=0,gross_iss=1.4))
# Bull (bull analyst's own): 3,350 x 7.0% x 8.0x, FCF ~ bull, heavy buybacks
out.append(scen('Bull (bull analyst inputs approx)',3350,0.07,8.0,[60,85,105,120,132],bb_usd=60,bb_px=30,gross_iss=0.6))
# Bull capped at own-history max multiple 7.5x
out.append(scen('Bull @7.5x (own max quarter-end)',3350,0.07,7.5,[60,85,105,120,132],bb_usd=60,bb_px=30,gross_iss=0.6))
for o in out: print(o)
# EBIT needed for 5x
for sh,nd,mult in [(35.4,100,7.5),(35.4,100,8.0),(30.0,150,7.5),(30.0,150,8.0)]:
    need=(5*P0*sh+nd)/mult
    print('5x needs EBIT', round(need,1), 'with shares',sh,'net debt',nd,'mult',mult, '-> margin on 2,900:', round(need/2900*100,2),'%')
json.dump(out,open('bear_bridge_out.json','w'),indent=1)
