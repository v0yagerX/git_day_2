import sys
sys.path.insert(0,'/tmp/claude-0/s/834364320345/scratchpad/MBUU/model')
import resolve_model as m
P0=20.66
sc={'bear':([960,900,950,990,1020],[0.065,0.055,0.070,0.080,0.085],5.5,0.0,dict(earnout_cash=10.0)),
    'base':([1045,1090,1135,1170,1200],[0.090,0.100,0.108,0.112,0.115],6.5,0.35,{}),
    'bull':([1080,1200,1330,1430,1500],[0.10,0.125,0.15,0.165,0.175],7.0,0.5,dict(earnout_cash=84.2))}
for k,(r,mg,mult,bb,kw) in sc.items():
    rows,ev,eq,price,tra=m.solve(r,mg,mult,bb,**kw)
    for i in (2,3,4):
        x=rows[i]; tra_i=38.7-3.3*(i+1)
        ev_i=x['ebitda']*mult; eq_i=ev_i-x['nd']-tra_i; px=eq_i/x['sh']
        print(k,x['yr'],'rev',x['rev'],'ebitda',round(x['ebitda'],1),'ni',round(x['ni'],1),'fcf',round(x['fcf'],1),'nd',round(x['nd'],1),'tra',round(tra_i,1),'sh',round(x['sh'],2),'ev',round(ev_i,1),'px',round(px,2),'mult',round(px/P0,2),
              'need5x',round((5*P0*x['sh']+x['nd']+tra_i)/x['ebitda'],2), 'need2x', round((2*P0*x['sh']+x['nd']+tra_i)/x['ebitda'],2))
    print(k,'Y5 price',round(price,2),round(price/P0,2))
# 2x base on base net cash / shares
rows,ev,eq,price,tra=m.solve(*sc['base'][:4])
x=rows[-1]; need=(2*P0*x['sh']+x['nd']+tra)
print('2x base EV needed',round(need,1),'at6.5',round(need/6.5,1),'at6.0',round(need/6.0,1))
