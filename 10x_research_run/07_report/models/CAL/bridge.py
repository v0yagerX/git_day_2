import json
P0=8.86
FD0=34.512958+0.845712+0.080748   # cover + PSU target (upper bound) + 2026 director RSUs
ND0=266.4-36.714                  # revolver - cash at 2026-10-31
DA=48.2; TAX=0.26; DIV_PS=0.28
def run(name, rev, opm, capex, wc, sbc_sh, buy_usd, buy_px, mult, rate=0.055, spi=0.0):
    sh=FD0; nd=ND0; debt=266.4; out=[]
    for i,(r,m) in enumerate(zip(rev,opm)):
        ebit=r*m
        interest=rate*max(debt,0)+1.0
        ni=(ebit-interest)*(1-TAX)
        fcf=ni+DA-capex[i]-wc[i]
        div=DIV_PS*sh
        bb=min(buy_usd[i], max(fcf-div,0))  # buybacks funded from FCF only
        sh_bought=bb/buy_px[i]
        sh=sh+sbc_sh-sh_bought+(spi if i==len(rev)-1 else 0)
        nd=nd-(fcf-div-bb)
        debt=max(nd+35,0)
        ev=ebit*mult
        eq=ev-nd
        px=eq/sh
        out.append(dict(fy=2027+i,rev=r,opm=m,ebit=round(ebit,1),interest=round(interest,1),ni=round(ni,1),fcf=round(fcf,1),fcf_m=round(fcf/r,4),div=round(div,1),buyback=round(bb,1),shares=round(sh,2),net_debt=round(nd,1),ev=round(ev,0),equity=round(eq,0),px=round(px,2),mult_p0=round(px/P0,2),pe=round(px/(ni/sh),1)))
    return out
S={}
S['bear']=run('bear',[2800,2760,2720,2690,2660],[0.020,0.018,0.018,0.016,0.015],[45]*5,[0]*5,1.0,[0]*5,[9]*5,7.5)
S['base']=run('base',[2870,2900,2930,2960,2990],[0.034,0.036,0.038,0.039,0.040],[55]*5,[3]*5,1.0,[15]*5,[11,13,15,17,19],6.5)
S['bull']=run('bull',[2900,3000,3100,3230,3350],[0.040,0.050,0.060,0.066,0.070],[58,60,62,65,68],[8,10,10,12,12],0.6,[40,60,80,90,90],[16,27,40,53,66],8.0,spi=0.469)
for k,v in S.items():
    print('==',k)
    for r in v: print(r)
json.dump(S,open('/tmp/claude-0/s/834364320345/scratchpad/CAL/bridge_out.json','w'),indent=1)
# 10x requirement
for sh in (27.0,30.0,35.4):
    for mult in (8.0,9.0):
        eq=88.6*sh; ev=eq+0  # assume zero net debt
        print('10x: shares',sh,'mult',mult,'EV',round(ev),'EBIT needed',round(ev/mult),'margin on 3.35B',round(ev/mult/3350*100,1),'%')
for sh in (27.0,30.0,35.4):
    for mult in (7.0,8.5):
        eq=44.3*sh; ev=eq+60
        print('5x: shares',sh,'mult',mult,'EV',round(ev),'EBIT needed',round(ev/mult),'margin on 3.1B',round(ev/mult/3100*100,1),'%')
