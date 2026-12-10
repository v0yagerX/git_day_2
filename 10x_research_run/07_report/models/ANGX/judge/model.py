P0=4.63
# TSM at P0: 196.51 basic + 4.00 RSU + 18.04 ITM options (10-K buckets scaled 29.44/31.96) - proceeds 36.3/P0
tsm=196.51+4.00+18.04-36.3/P0
print('TSM shares at P0 %.2f  FD mcap %.1f'%(tsm,tsm*P0))
btc=304.1*50417/1e6
nd0=78.6-45.56-btc
print('BTC $%.2fM  net debt 9/30 incl BTC %.1f'%(btc,nd0))
nd_ye26=nd0+8   # Q4-26 burn judgment (adj EBITDA loss up to ~14M, partly offset by deferred rev)
def run(g,opm,dil,mult_ebit,label,extra_drag=(15,10,0,0,0),defrev=0.10,adds=0.03,contentinv=0.01,interest=(8.5,8,6,3,1),tax=(0,0,0,0,3),start=545.6,verbose=True):
    rev=[start]; 
    for x in g: rev.append(rev[-1]*(1+x))
    fcf=[]
    for i in range(5):
        r=rev[i+1]; d=rev[i+1]-rev[i]
        ebit=r*opm[i]
        f=ebit+adds*r+defrev*d-contentinv*r-interest[i]-extra_drag[i]-tax[i]
        fcf.append(f)
    netcash=-nd_ye26+sum(fcf)
    sh=tsm*(1+dil)**5
    ebit5=rev[5]*opm[4]
    ev=mult_ebit*ebit5
    eq=ev+netcash; px=eq/sh
    if verbose:
        print(label,'rev',[round(x,1) for x in rev[1:]],'FCF',[round(x,1) for x in fcf],'cumFCF %.0f'%sum(fcf))
        print('   FY31 rev %.0f EBIT %.1f EV %.0f (EV/S %.2fx) netcash %.0f shares %.1f eq %.0f px %.2f mult %.2fx'%(rev[5],ebit5,ev,ev/rev[5],netcash,sh,eq,px,px/P0))
    return px/P0
base=run([.25,.16,.12,.09,.07],[-.03,.01,.04,.06,.08],0.045,14,'BASE')
# FY29 (Y3) check
bull_rev=run([.25,.18,.14,.11,.09],[0.0,.04,.08,.10,.12],0.035,14,'BULL-INPUTS(rev/opm/dil) w/ my FCF',verbose=True)
bear=run([.15,.07,.04,.02,.01],[-.06,-.03,0,.01,.02],0.06,14,'BEAR',extra_drag=(15,20,0,0,0),interest=(8.5,8,8,8,8),tax=(0,)*5)
bear_px_alt=None
# bear at EV/S 0.6x
import math
rev=545.6
for x in [.15,.07,.04,.02,.01]: rev*=1+x
eq=0.6*rev-50; sh=tsm*1.06**5
print('BEAR @0.6x EV/S: rev %.0f eq %.0f sh %.1f px %.2f mult %.2fx'%(rev,eq,sh,eq/sh,eq/sh/P0))
# what 5x needs
for sh5 in [255]:
    eq=5*P0*sh5; print('5x equity %.0f at %d shares; EV at $0.5B net cash %.0f'%(eq,sh5,eq-500))
    for opm,m in [(0.15,14),(0.15,20),(0.20,18),(0.22,18)]:
        print('   OPM %.0f%% x%d EBIT -> revenue needed %.0f (CAGR from 545.6: %.1f%%)'%(opm*100,m,(eq-500)/m/opm,(((eq-500)/m/opm)/545.6)**(1/5)*100-100))
print('weighted Y5: %.2f'%(0.40*0.28+0.584*base+0.016*7.0))
# chains
def chain(a,fs):
    v=a; out=[]
    for f in fs: v*=f; out.append(round(v,3))
    return out
print('P5 touch',chain(5.83,[0.8,1.3,1.3,1.1,0.75,0.8,0.9]))
print('P5 term',chain(2.60,[0.8,1.0,1.3,1.1,0.75,0.8,0.9]))
print('P10 touch',chain(1.03,[0.8,1.3,1.3,1.1,0.75,0.8,0.9]))
