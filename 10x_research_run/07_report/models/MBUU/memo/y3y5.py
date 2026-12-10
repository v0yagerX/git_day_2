import sys
sys.path.insert(0,'/tmp/claude-0/s/834364320345/scratchpad/MBUU/model')
from resolve_model import solve, P0
sc={
 'Bear':dict(rev=[960,900,950,990,1020],mgn=[0.065,0.055,0.070,0.080,0.085],mult=5.5,bb=0.0,eo=10.0),
 'Base':dict(rev=[1045,1090,1135,1170,1200],mgn=[0.090,0.100,0.108,0.112,0.115],mult=6.5,bb=0.35,eo=35.0),
 'Bull':dict(rev=[1080,1200,1330,1430,1500],mgn=[0.10,0.125,0.15,0.165,0.175],mult=7.0,bb=0.5,eo=84.2),
}
for k,s in sc.items():
    rows,ev,eq,price,tra=solve(s['rev'],s['mgn'],s['mult'],s['bb'],earnout_cash=s['eo'])
    # TRA remaining at Y3: 38.7 - 3*3.3
    tra3=38.7-3*3.3
    r3=rows[2]; r5=rows[4]
    ev3=r3['ebitda']*s['mult']; eq3=ev3-r3['nd']-tra3; p3=eq3/r3['sh']
    print(k,'Y3: rev',r3['rev'],'ebitda',round(r3['ebitda'],1),'mgn',s['mgn'][2],'NI',round(r3['ni'],1),'FCF',round(r3['fcf'],1),'sh',round(r3['sh'],2),'nd',round(r3['nd'],1),'TRA',round(tra3,1),'EV',round(ev3,1),'eq',round(eq3,1),'px',round(p3,2),'x',round(p3/P0,2))
    print(k,'Y5: rev',r5['rev'],'ebitda',round(r5['ebitda'],1),'NI',round(r5['ni'],1),'FCF',round(r5['fcf'],1),'sh',round(r5['sh'],2),'nd',round(r5['nd'],1),'TRA',round(tra,1),'EV',round(ev,1),'eq',round(eq,1),'px',round(price,2),'x',round(price/P0,2))
    # Y3 sensitivity for bull at 8x/9x (touch path)
    if k=='Bull':
        for m in (8.0,9.0,10.0):
            p=(r3['ebitda']*m-r3['nd']-tra3)/r3['sh']; print('  Bull Y3 at',m,'x ->',round(p,2),round(p/P0,2))
        r4=rows[3]; tra4=38.7-4*3.3
        for m in (7.0,8.0,9.0):
            p=(r4['ebitda']*m-r4['nd']-tra4)/r4['sh']; print('  Bull Y4 (2030) at',m,'x ->',round(p,2),round(p/P0,2),'ebitda',round(r4['ebitda'],1))
# shares CAGR
for k,s5 in (('Bear',21.91),('Base',19.43),('Bull',18.79)):
    print(k,'share CAGR vs 20.59 FD', round(((s5/20.59)**(1/5)-1)*100,2),'%/yr')
# 2x bar math
print('2x price',round(2*P0,2),' 2x equity on 19.43M',round(2*P0*19.43,1))
# Base EBITDA needed for 2x at Y5 at 6.5x with base ND (+23.4 net cash) and TRA 22.2
for m in (5.5,6.0,6.5,7.0):
    print('EBITDA for 2x at',m,(2*P0*19.43-23.4+22.2)/m)
