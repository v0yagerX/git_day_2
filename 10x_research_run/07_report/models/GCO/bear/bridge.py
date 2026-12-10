P0=27.25
rev0=2362.0  # FY27E (guide ~-3%; consensus 2,361.7)
def case(g, m, da, mult, netcash, sh0, shchg, tax=0.27, interest=4.0, yrs=5):
    rev=rev0*(1+g)**yrs
    ebit=rev*m
    ebitda=ebit+da
    ni=(ebit-interest)*(1-tax)
    sh=sh0*(1+shchg)**yrs
    ev=ebitda*mult
    eq=ev+netcash
    px=eq/sh
    return dict(rev=round(rev),ebit=round(ebit,1),ebitda=round(ebitda,1),ni=round(ni,1),sh=round(sh,2),eps=round(ni/sh,2),ev=round(ev),eq=round(eq),px=round(px,2),mult=round(px/P0,2),pe=round(px/(ni/sh),1) if ni>0 else None)
print('Bull base replicated (bull P0 26.98):', case(0.01,0.03,55,3.5,60,10.82,-0.03,tax=0.28,interest=3), 'x', round(55.23/26.98,2))
print('Bull base at my P0:', round(55.23/P0,2))
print('Bull 10x-bull at my P0:', round(174.02/P0,2))
base=case(-0.005,0.0225,54,3.5,40,10.81,-0.015)
print('CORRECTED BASE:', base)
print('bear:', case(-0.02,0.0,50,3.0,0,10.81,0.0))
print('corrected bull:', case(0.025,0.055,58,4.5,80,10.81,-0.05))
print('bull-bull (bull inputs):', case(0.035,0.07,60,5.0,100,10.82,-0.06,tax=0.27,interest=2))
print('sensitivity base: margin x multiple')
for m in [0.015,0.02,0.0225,0.025,0.03]:
    print(m,[case(-0.005,m,54,x,40,10.81,-0.015)['mult'] for x in [3.0,3.5,4.0,4.5]])
# what is needed for 5x terminal: price 136.25
need=136.25
for sh in [8.0,9.0,10.0]:
    eq=need*sh
    print('shares',sh,'equity needed',round(eq), 'EV @netcash 60', round(eq-60), 'EBITDA @4x', round((eq-60)/4), '@5x', round((eq-60)/5))
# metrics at P0
basic=10.78; fd=11.12; debt=77.6; cash=31.7
mc=basic*P0; ev=mc+debt-cash
print('mcap basic',round(mc,1),'FD',round(fd*P0,1),'EV',round(ev,1),'EV/TTM adjEBITDA',round(ev/91.7,2),'EV/FY27E adjEBITDA(37+53)',round(ev/90,2))
print('lease-adj: EV+leases',round(ev+623.1,1),'EBITDAR',91.7+184.6,'x',round((ev+623.1)/(91.7+184.6),2))
print('5x mcap basic', round(5*P0*basic), '10x', round(10*P0*basic))
print('SBC/mcap', round(12.2/mc*100,1),'%')
print('Q3 adj EPS at 28.9% tax:', round(14186/(1-0.065)*(1-0.289)/10808,2))
print('DIO now', round(595.2/(2414.6-(367.1+785.4))*365), 'prior', round(558.1/(2382.1-(349.6+759.8))*365))
print('DSO now', round(48.975/2414.6*365,1), 'prior', round(55.83/2382.1*365,1))
print('AP/Inv now', round(209.996/595.212,3), 'prior', round(212.668/558.059,3))
