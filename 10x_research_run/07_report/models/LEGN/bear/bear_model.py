# Bear red-team model for LEGN. All inputs cited in LEGN_bear.md.
import math
P0=16.87
start_netcash=0.8525-0.0441   # $B, Q3-26 6-K: cash+TD 852.5 - Janssen advance 44.1
start_ads=200.15              # M ADS, Q3-26 diluted WASO 400.3M ord /2
nts26=2.70                    # $B FY26E (597+657+710 + ~735 Q4E)

def run(name, g, gm, opex, tax, dil, mult, other=0.04, share=0.4975, conv=0.85, years=5, pipeline=0.0, verbose=True):
    nts=nts26; nc=start_netcash+0.02  # ~Q4-26 FCF
    ads=start_ads
    out={}
    for i in range(years):
        nts*=1+g[i]
        collab=share*nts
        rev=collab+other
        ebit=gm[i]*collab+other*0.95-opex[i]
        interest=0.03*nc
        ni=(ebit+interest)*(1-tax)
        fcf=ni*conv
        nc+=fcf
        ads*=1+dil
        y=2027+i
        out[y]=dict(nts=nts,rev=rev,ebit=ebit,opm=ebit/rev,ni=ni,nc=nc,ads=ads)
    res={}
    for y in (2029,2031):
        o=out[y]
        ev=mult*o['ebit']+pipeline
        eq=ev+o['nc']
        px=eq*1000/o['ads']
        res[y]=(px,px/P0)
        if verbose:
            print(f"{name} FY{y}: NTS {o['nts']:.2f}B rev {o['rev']:.2f}B EBIT {o['ebit']:.3f}B OPM {o['opm']*100:.1f}% NI {o['ni']:.3f} netcash {o['nc']:.2f} ADS {o['ads']:.1f}M -> EV {ev:.2f} eq {eq:.2f} px ${px:.2f} = {px/P0:.2f}x")
    return res

print('--- Bull base replicated (bull inputs, our P0) ---')
run('BullBase',[0.15,0.12,0.10,0.07,0.05],[0.60,0.60,0.60,0.61,0.61],[0.79,0.81,0.83,0.845,0.86],0.20,0.02,12)
print('--- Step 1: bull base, tax 23% ---')
run('S1',[0.15,0.12,0.10,0.07,0.05],[0.60,0.60,0.60,0.61,0.61],[0.79,0.81,0.83,0.845,0.86],0.23,0.02,12)
print('--- Step 2: + dilution 2.5%/yr ---')
run('S2',[0.15,0.12,0.10,0.07,0.05],[0.60,0.60,0.60,0.61,0.61],[0.79,0.81,0.83,0.845,0.86],0.23,0.025,12)
print('--- Step 3: + exit 10x EV/EBIT ---')
run('S3',[0.15,0.12,0.10,0.07,0.05],[0.60,0.60,0.60,0.61,0.61],[0.79,0.81,0.83,0.845,0.86],0.23,0.025,10)
print('--- Step 4: + NTS growth 13/10/7/4/2 (competition) ---')
run('S4',[0.13,0.10,0.07,0.04,0.02],[0.60,0.60,0.60,0.61,0.61],[0.79,0.81,0.83,0.845,0.86],0.23,0.025,10)
print('--- Step 5 (CORRECTED BASE): + GM 59/59/59/60/60, opex 0.78/0.80/0.83/0.85/0.88 ---')
run('CorrBase',[0.13,0.10,0.07,0.04,0.02],[0.59,0.59,0.59,0.60,0.60],[0.78,0.80,0.83,0.85,0.88],0.23,0.025,10)
print('--- Corrected bull (frontline success, NTS 5.0B FY29 / 6.2B FY31, 16x + $2B pipeline) ---')
run('CorrBull',[0.185,0.25,0.25,0.13,0.10],[0.62,0.63,0.63,0.64,0.64],[0.82,0.88,0.94,0.99,1.03],0.21,0.02,16,pipeline=2.0)
print('--- What the stock needs: 5x at FY29 ---')
for m in (12,16,20):
    # solve EBIT needed for 5x at FY29 using ~212M ADS, netcash ~1.5B
    need_eq=5*P0*212/1000
    print(m,'x EBIT needed', round((need_eq-1.5)/m,3),'B; equity',round(need_eq,1))
# GBM touch probabilities
from math import log,sqrt,exp
from statistics import NormalDist
N=NormalDist().cdf
def touch(mult,sig,mu,T=5):
    b=log(mult); m=mu-sig*sig/2
    return N((-b+m*T)/(sig*sqrt(T)))+exp(2*m*b/(sig*sig))*N((-b-m*T)/(sig*sqrt(T)))
def term(mult,sig,mu,T=5):
    b=log(mult); m=mu-sig*sig/2
    return 1-N((b-m*T)/(sig*sqrt(T)))
for sig,mu in [(0.58,0.08),(0.58,0.04),(0.80,0.04),(0.45,0.06)]:
    print(f"GBM sig {sig} mu {mu}: P5touch {touch(5,sig,mu):.3f} P5term {term(5,sig,mu):.3f} P10touch {touch(10,sig,mu):.3f}")
