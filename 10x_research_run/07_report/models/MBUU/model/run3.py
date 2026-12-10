import bridge as B
B.S={
 'Bear':dict(rev=[960,890,930,970,1000], m=[0.075,0.065,0.075,0.08,0.085], mult=5.5, earn=[5,0,0], bb=0.0, tra=[1,1,1,1,1], price_guess=[12,9,15,19,22]),
 'Base':dict(rev=[1050,1090,1140,1190,1240], m=[0.088,0.097,0.11,0.12,0.125], mult=6.5, earn=[10,10,9.3], bb=0.5, tra=[2,3,3,4,4], price_guess=[22,28,36,42,48]),
 'Bull':dict(rev=[1150,1300,1450,1560,1650], m=[0.12,0.15,0.175,0.19,0.20], mult=9.0, earn=[28,28,28.2], bb=0.6, tra=[3,4,6,7,8], price_guess=[50,80,114,140,165]),
}
for it in range(8):
    for n,p in B.S.items():
        p['price_guess']=[max(r['px'],5) for r in B.run(n,p)]
out={}
for n,p in B.S.items():
    rows=B.run(n,p); out[n]=rows
    print('==',n,'mult',p['mult'])
    for r in rows:
        print(r['y'],'rev',round(r['rev']),f"adjEBm {r['m']:.1%}",'adjEB',round(r['eb'],1),'D&A 52 SBC',round(0.006*r['rev'],1),'EBIT',round(r['ebit'],1),f"opm {r['opm']:.1%}",'int',round(r['intr'],1),'tax',round(r['tax'],1),'NI',round(r['ni'],1),'FCF',round(r['fcf'],1),f"fcfm {r['fcfm']:.1%}",'earn',r['earn'],'bb',round(r['bb'],1),'ND',round(r['nd'],1),'sh',round(r['sh'],2),'EV',round(r['ev']),'Eq',round(r['eq']),'px',round(r['px'],2),'xP0',round(r['mult'],2),'PE',round(r['pe'],1) if r['pe'] else None)
# Bull Y5 at 7x incl. TRA
y5=out['Bull'][-1]; tra_left=B.TRA0-sum(B.S['Bull']['tra'])
for m in [4.3,5,6,7,8,9,11]:
    eq=m*y5['eb']-y5['nd']-tra_left
    print('Bull Y5 @',m,'x EV',round(m*y5['eb']),'Eq',round(eq),'px',round(eq/y5['sh'],2),'xP0',round(eq/y5['sh']/B.P0,2))
y3=out['Bull'][2]; tra3=B.TRA0-sum(B.S['Bull']['tra'][:3])
for m in [4.3,6,7,8,9]:
    eq=m*y3['eb']-y3['nd']-tra3
    print('Bull Y3 @',m,'x px',round(eq/y3['sh'],2),'xP0',round(eq/y3['sh']/B.P0,2))
# shares/ND for Base/Bear yearly
