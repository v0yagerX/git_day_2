import json, math
P0=5.23
def run(rev, gm=0.785, opex=(258,275,290,300,310), miles=(0,0,25,25,0), roy=0.085, dil=0.04,
        cash0=185.0, paid0=36.4+0.085*98, resid_mult=0.8, bd_haircut=0.0, label=''):
    years=[2027,2028,2029,2030,2031]
    cash=cash0; paid=paid0; tl=175.0; prev=317.5; sh=89.2
    out=[]
    for i,y in enumerate(years):
        r=rev[i]
        ebitda=r*gm-opex[i]-miles[i]
        # term loan
        if y==2027: tl_int=175*0.0985; tl_pay=0
        elif y==2028: tl_int=148.75*0.0985; tl_pay=52.5
        elif y==2029: tl_int=122.5*0.0985/12; tl_pay=126.0
        else: tl_int=0; tl_pay=0
        # RIF royalties, capped at 550 cumulative
        royp=min(roy*r, max(0,550-paid)); paid+=royp
        trueup=0
        if y==2028 and paid<275: trueup=275-paid; paid=275
        intinc=0.035*cash
        tax=0.05*max(0,ebitda-tl_int-royp+intinc)
        dnwc=0.05*(r-prev); prev=r
        fcf=ebitda-tl_int-royp-trueup-tl_pay+intinc-tax-dnwc-1.0
        cash+=fcf; sh*=1+dil
        out.append(dict(year=y,rev=r,ebitda=round(ebitda,1),roy=round(royp,1),trueup=round(trueup,1),tl_pay=tl_pay,
                        fcf_eq=round(fcf,1),fcf_pre_debt=round(fcf+trueup+tl_pay,1),cash=round(cash,1),rif_paid=round(paid,1),shares=round(sh,1)))
    last=out[-1]
    rif_left=550-paid
    resid=resid_mult*last['ebitda']
    eq=cash*(1-bd_haircut)-rif_left+resid
    px=eq/sh
    return dict(label=label,rows=out,rif_left=round(rif_left,1),resid=round(resid,1),equity=round(eq,1),price=round(px,2),mult=round(px/P0,2))

res={}
res['judge_base']=run([470,565,640,690,735],label='win-base (resolved)')
res['judge_base_bd25']=run([470,565,640,690,735],bd_haircut=0.25,label='win-base, 25% haircut on accumulated cash (BD)')
res['bull_inputs']=run([470,575,660,715,770],gm=0.79,opex=(250,265,280,290,300),miles=(0,0,25,25,0),roy=0.08,dil=0.03,resid_mult=1.0,label='bull-like inputs')
res['judge_bull']=run([500,640,800,920,1000],opex=(265,290,315,335,350),miles=(0,0,25,25,50),dil=0.035,resid_mult=1.2,label='win-bull (PRN NERD, ~$1B by 2031)')
res['consensus_path']=run([488,585,660,710,750],label='win, FY27 at consensus')
for k,v in res.items():
    print(k, v['label'], 'price',v['price'],'mult',v['mult'],'equity',v['equity'],'rif_left',v['rif_left'],'resid',v['resid'])
    for r in v['rows']: print('   ',r)
# Y3 DCF (end-2029) of remaining flows for win-base: 2030, 2031, Jan-May 2032 (+tail)
b=res['judge_base']['rows']
c29=b[2]['cash']; sh29=b[2]['shares']
flows=[b[3]['fcf_eq'], b[4]['fcf_eq']]
# 2032: 5/12 of 2031 ebitda less royalties, plus tail 10% of 2031 ebitda; remaining RIF paid out
f32=5/12*b[4]['ebitda']*0.95+0.1*b[4]['ebitda']
disc=0.12
pv=sum(f/(1+disc)**(i+1) for i,f in enumerate(flows))+f32/(1+disc)**2.5 - (550-b[4]['rif_left'] if False else 0)
rif_left_31=res['judge_base']['rif_left']
pv-= rif_left_31/(1+disc)**3
eq29=c29+pv
print('Y3 DCF equity',round(eq29,1),'price',round(eq29/sh29,2),'mult',round(eq29/sh29/P0,2))
json.dump(res,open('/tmp/claude-0/s/834364320345/scratchpad/PHAT/judge/judge_model_out.json','w'),indent=1)
# 5x line arithmetic
fd=89.2; netclaims=175+387.5-184.6
for m in (5,10):
    px=m*P0
    opt_tsm=7.178*(1-8.58/px)
    print(m,'x price',round(px,2),'equity@89.2M',round(px*fd,0),'EV',round(px*fd+netclaims,0),'EV/FY27',round((px*fd+netclaims)/488,2),
          'extra TSM option shs',round(opt_tsm-0.8,2),'equity incl',round(px*(fd-0.8+opt_tsm),0))
# pre-lawsuit and peak EV
print('10/22 EV',round(7.01*(81.29152+3.859)+175+387.5-184.6,1), 'xFY27',round((7.01*(81.29152+3.859)+175+387.5-184.6)/488,2))
pk=18.08*(71.419025+2.609)+200+377.371-129.972
print('1/7/26 close EV',round(pk,1),'x332.5',round(pk/332.5,2))
# lognormal martingale touch prob
from math import log,sqrt,exp,erf
N=lambda x:0.5*(1+erf(x/sqrt(2)))
for s in (0.757,0.60):
    T=5; mu=-s*s/2; b_=log(5)
    p=N((-b_+mu*T)/(s*sqrt(T)))+exp(2*mu*b_/(s*s))*N((-b_-mu*T)/(s*sqrt(T)))
    b10=log(10); p10=N((-b10+mu*T)/(s*sqrt(T)))+exp(2*mu*b10/(s*s))*N((-b10-mu*T)/(s*sqrt(T)))
    print('vol',s,'touch5',round(p,3),'touch10',round(p10,3))
