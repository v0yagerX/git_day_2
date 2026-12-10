import sys
sys.path.insert(0, '/tmp/claude-0/s/834364320345/scratchpad/TWI')
import model
from model import run
P0=4.54; sh0=65.97; NCI=7.2
def path(rev,mg,nd0=185,mult=6.0,dil=0.015,netint=26,tax=[13,13,14,15,15],capex_pct=0.028,wc=0.12,restr=5,rodaros=15):
    nd=nd0; prev=1400; out=[]
    for i,(r,m) in enumerate(zip(rev,mg)):
        e=r*m
        f=e-netint-tax[i]-capex_pct*r-wc*(r-prev)-restr-(rodaros if i==2 else 0)
        nd-=f; prev=r
        sh=sh0*(1+dil)**(i+1)
        ni=e-54-netint-tax[i]
        eq=e*mult-nd-NCI
        out.append(dict(fy=2027+i,rev=r,m=m,ebitda=round(e,1),ni=round(ni,1),fcf=round(f,1),nd=round(nd,1),sh=round(sh,2),ev=round(e*mult,1),eq=round(eq,1),px=round(eq/sh,2),x=round(eq/sh/P0,2)))
    return out
sc={
 'bear':dict(rev=[1400,1420,1450,1460,1460],mg=[.04,.045,.05,.05,.05],netint=30,tax=[12]*5,dil=0.02,mult=6.0),
 'base':dict(),
 'bull':dict(rev=[1550,1750,1950,2050,2000],mg=[.06,.085,.105,.115,.105],netint=22,tax=[13,18,30,38,35],dil=0.005,mult=6.0),
}
base_defaults=dict(rev=[1450,1520,1580,1620,1650],mg=[.045,.055,.060,.065,.065])
for k,v in sc.items():
    kw=dict(base_defaults); kw.update(v)
    p=path(**kw)
    print(k)
    for row in p: print('  ',row)
    print('  model.run check:',run(**kw))
# bull FY30 peak at 6.2x and 7.0x
kw=dict(base_defaults); kw.update(sc['bull'])
for m in (6.2,7.0):
    kw2=dict(kw); kw2['mult']=m
    print('bull FY30 @',m, path(**kw2)[3])
    print('bull FY29 @',m, path(**kw2)[2])
# 2x analysis: base FY31 EBITDA needed for 2x at 6.0x and 7.0x
b=path(**base_defaults)[4]
for m in (6.0,7.0):
    need=(2*P0*b['sh']+b['nd']+NCI)/m
    print('2x at FY31, mult',m,'EBITDA needed',round(need,1),'margin on 1650',round(need/1650*100,2))
# 2x touch at peak bull FY30: already. 2x at FY29 base?
b3=path(**base_defaults)[2]
for m in (6.0,7.0):
    need=(2*P0*b3['sh']+b3['nd']+NCI)/m
    print('2x at FY29, mult',m,'EBITDA needed',round(need,1),'margin on 1580',round(need/1580*100,2))
# 5x requirement check at FY30 on bull net debt
bp=path(**kw)[3]
for m in (6.2,7.0):
    need=(5*P0*bp['sh']+bp['nd']+NCI)/m
    print('5x at FY30 bull capital structure, mult',m,'EBITDA needed',round(need,1))
for m in (6.2,7.0):
    need=(10*P0*bp['sh']+bp['nd']+NCI)/m
    print('10x at FY30 bull capital structure, mult',m,'EBITDA needed',round(need,1))
