# Stage-4 judge resolved base case for OMDA. All inputs cited in resolve_OMDA.md
import math, json
from statistics import NormalDist
N=NormalDist().cdf
P0=12.35  # IBKR last, conid 789886445, ts 1796849999 = 2026-12-09 20:59:59 UTC
# --- verification arithmetic
q4_25=260.210-184.364
print('Q4-25 rev',round(q4_25,3))
for lo,hi,label in [(344,346,'FY26 guide')]:
    print(label,'implied Q4-26',round(lo-257.189,2),round(hi-257.189,2),'YoY',round((lo-257.189)/q4_25-1,4),round((hi-257.189)/q4_25-1,4))
g25=(251.5-184.364,254.5-184.364); print('Q3-25 FY25 guide implied Q4-25',[round(v,2) for v in g25],'YoY',[round(v/47.978-1,3) for v in g25],'actual beat vs mid',round(q4_25/((g25[0]+g25[1])/2)-1,4))
print('Q3-26 QoQ implied',round((345-257.189)/91.306-1,4),' Q3-25 QoQ implied mid',round(((g25[0]+g25[1])/2)/68.030-1,4))
print('services rev per avg member YoY', round((85.106/62.936)/1.41-1,4))
print('Cigna rev Q3 YoY',round((53.7+4.0)/(41.8+3.0)-1,4),'non-Cigna',round((91.306-57.7)/(68.030-44.8)-1,4))
print('Cigna 9M YoY',round((151.1+13.9)/(108.2+9.0)-1,4),'non-Cigna 9M',round((257.189-165.0)/(184.364-117.2)-1,4))
print('interest share TTM pretax',round((5.305-3.414+5.581)/(8.875+5.159),4))
print('9M-26 FCF',round(7.313-(0.078+0.146+0.118)-(1.479+1.518+1.515),3))
print('allowance x',round(3.423/1.286,2),'pct gross AR',round(3.423/(24.616+27.0),4))
# GBM touch check, zero expected return (log drift -s^2/2)
def touch(m,s,T=5,mu_log=None):
    a=math.log(m); nu=-s*s/2 if mu_log is None else mu_log
    return N((-a+nu*T)/(s*math.sqrt(T)))+math.exp(2*nu*a/(s*s))*N((-a-nu*T)/(s*math.sqrt(T)))
for s in (0.45,0.55,0.64):
    print('GBM touch5 s=',s,round(touch(5,s),4),'touch10',round(touch(10,s),4))
# --- resolved base case
rev={2026:347.0}
gr={2027:.17,2028:.14,2029:.12,2030:.10,2031:.09}
opm={2027:.05,2028:.07,2029:.09,2030:.11,2031:.13}
fcfm={2027:.08,2028:.10,2029:.12,2030:.14,2031:.15}
for y in range(2027,2032): rev[y]=rev[y-1]*(1+gr[y])
cash=243.151+15.0+62.6   # 9/30/26 cash (XBRL) + Q4-26 FCF est (Q4-25 was $20.0M) + option proceeds 7.631M x ~$8.20
shares=73.26             # 62.038 basic + 7.631 options + 3.595 RSUs (10-Q cover, Note 6)
dil=0.035
out={}
for y in range(2027,2032):
    intinc=cash*0.03
    fcf=rev[y]*fcfm[y]+intinc*0.95
    cash+=fcf; shares*=1+dil
    ebit=rev[y]*opm[y]
    out[y]=dict(rev=round(rev[y],1),ebit=round(ebit,1),fcf=round(fcf,1),netcash=round(cash,1),shares=round(shares,2),int=round(intinc,1))
for y,mult in [(2029,18),(2031,15)]:
    o=out[y]; ev=o['ebit']*mult; eq=ev+o['netcash']; px=eq/o['shares']
    tax=0.05 if y==2029 else 0.10
    ni=(o['ebit']+o['int'])*(1-tax)
    o.update(ev=round(ev,1),ev_s=round(ev/o['rev'],2),price=round(px,2),mult_P0=round(px/P0,3),ni=round(ni,1),pe=round(px*o['shares']/ni,1))
for y in out: print(y,out[y])
# bull-case 5x requirement on resolved Y5 balance sheet
o=out[2031]; need_eq=5*P0*o['shares']; print('5x needs equity',round(need_eq),'EV',round(need_eq-o['netcash']),'EV/S on base rev',round((need_eq-o['netcash'])/o['rev'],2))
need_eq10=10*P0*o['shares']; print('10x needs equity',round(need_eq10),'EV',round(need_eq10-o['netcash']))
w={'repricing_bear':(0.33,0.70),'nonrenewal':(0.07,0.42),'base':(0.58,out[2031]['mult_P0']),'bull':(0.02,10.0)}
print('weights sum',sum(v[0] for v in w.values()),'weighted Y5',round(sum(a*b for a,b in w.values()),3))
chain=[('base',5.83),('surv',0.75),('inflection',1.4),('vol',1.1),('cigna',0.55),('decel',0.8),('quality',0.9),('distance',0.9)]
p=1
for k,v in chain:
    p= v if k=='base' else p*v; print(k,v,round(p,2))
json.dump(out,open('/tmp/claude-0/s/834364320345/scratchpad/OMDA/judge/judge_model_out.json','w'),indent=1)
