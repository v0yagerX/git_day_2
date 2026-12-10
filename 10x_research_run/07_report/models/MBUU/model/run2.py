import bridge as B
B.S={
 'Bear':dict(rev=[960,900,950,1000,1040], m=[0.075,0.065,0.08,0.085,0.09], mult=5.5, earn=[5,0,0], bb=0.0, tra=[1,1,1,1,1], price_guess=[12,9,15,19,22]),
 'Base':dict(rev=[1060,1110,1170,1220,1270], m=[0.09,0.10,0.115,0.125,0.13], mult=6.5, earn=[10,10,9.3], bb=0.5, tra=[2,3,3,4,4], price_guess=[22,28,36,42,48]),
 'Bull':dict(rev=[1150,1300,1450,1560,1650], m=[0.12,0.15,0.175,0.19,0.20], mult=9.0, earn=[28,28,28.2], bb=0.6, tra=[3,4,6,7,8], price_guess=[50,80,114,140,165]),
}
import copy
for it in range(6):
    for n,p in B.S.items():
        rows=B.run(n,p)
        p['price_guess']=[max(r['px'],5) for r in rows]
for n,p in B.S.items():
    rows=B.run(n,p)
    print('==',n,'mult',p['mult'],'pg',[round(x,1) for x in p['price_guess']])
    for r in rows:
        print(r['y'],'rev',round(r['rev']),f"adjEBm {r['m']:.1%}",'adjEB',round(r['eb'],1),'EBIT',round(r['ebit'],1),f"opm {r['opm']:.1%}",'int',round(r['intr'],1),'tax',round(r['tax'],1),'NI',round(r['ni'],1),'FCF',round(r['fcf'],1),f"fcfm {r['fcfm']:.1%}",'earn',r['earn'],'bb',round(r['bb'],1),'ND',round(r['nd'],1),'sh',round(r['sh'],2),'EV',round(r['ev']),'Eq',round(r['eq']),'px',round(r['px'],2),'xP0',round(r['mult'],2),'PE',round(r['pe'],1) if r['pe'] else None)
# Sensitivities: bull Y5 at alternative multiples
rows=B.run('Bull',B.S['Bull'])
y5=rows[-1]; y3=rows[2]
for m in [4.3,5,6,7,8,9,10,11]:
    print('Bull Y5 @',m,'x ->', round((m*y5['eb']-y5['nd'])/y5['sh'],1), round((m*y5['eb']-y5['nd'])/y5['sh']/B.P0,2),'x P0 | Y3 ->',round((m*y3['eb']-y3['nd']-max(B.TRA0-sum(B.S['Bull']['tra'][:3]),0))/y3['sh']/B.P0,2))
# required EBITDA for 5x / 10x at Y5 under bull share count/net debt
for tgt in [5,10]:
    eq=tgt*B.P0*y5['sh']
    for m in [5,7,9]:
        print(f'{tgt}x at Y5 needs EV {eq+y5["nd"]:.0f}M -> adj EBITDA {(eq+y5["nd"])/m:.0f}M at {m}x')
