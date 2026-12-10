# Stage-4 judge model for LEGN (resolved inputs). All $ in billions.
P0=17.02  # IBKR last, conid 425569443, 2026-12-09 20:59:56 UTC
def run(name, nts26, g, gm, opex, tax, dil, mult, share=0.4975, other=0.040, cash0=0.8084, sh0=200.15, conv=0.85, ir=0.03, pipe=0.0, verbose=True):
    nts=nts26; cash=cash0; sh=sh0; rows=[]
    for i,(gi,gmi,ox) in enumerate(zip(g,gm,opex)):
        yr=2027+i
        nts*=1+gi
        collab=nts*share; rev=collab+other
        ebit=collab*gmi+other*0.9-ox   # license rev ~90% margin
        intr=cash*ir
        ni=(ebit+intr)*(1-tax)
        fcf=ni*conv
        cash+=fcf; sh*=1+dil
        rows.append((yr,nts,rev,ebit,ebit/rev,ni,fcf,cash,sh))
    yr,nts,rev,ebit,om,ni,fcf,cash,sh=rows[-1]
    ev=ebit*mult+pipe
    eq=ev+cash
    px=eq*1000/sh
    if verbose:
        print(f'== {name}')
        for r in rows:
            print('FY%d NTS %.2f Rev %.2f EBIT %.3f (%.1f%%) NI %.3f FCF %.3f netcash %.2f ADS %.1fM'%(r[0],r[1],r[2],r[3],100*r[4],r[5],r[6],r[7],r[8]))
        print('Y5 EV %.2f (x%.0f EBIT + pipe %.1f) equity %.2f price $%.2f = %.2fx P0'%(ev,mult,pipe,eq,px,px/P0))
    return px/P0, rows
# Resolved base: NTS bear path, GM 59/60, opex bear, tax 23%, dil 2.5%, 10x EBIT
base=run('RESOLVED BASE',2.70,[.13,.10,.07,.04,.02],[.59,.60,.60,.60,.60],[.78,.80,.83,.85,.88],.23,.025,10)
# Sensitivity: 12x exit
run('BASE @12x',2.70,[.13,.10,.07,.04,.02],[.59,.60,.60,.60,.60],[.78,.80,.83,.85,.88],.23,.025,12)
# Sensitivity: bull NTS path in base frame
run('BASE w/ bull NTS path',2.70,[.15,.12,.10,.07,.05],[.59,.60,.60,.60,.60],[.78,.80,.83,.85,.88],.23,.025,10)
# Bull (corrected): CARTITUDE-5 positive, NTS 5.0 FY29 / 6.2 FY31
run('BULL corrected',2.70,[.18,.25,.255,.12,.10],[.60,.62,.63,.64,.64],[.82,.90,.95,1.0,1.03],.21,.02,16,pipe=2.0)
# Bear
run('BEAR',2.70,[.08,.05,.02,-.05,-.05],[.58,.57,.57,.56,.56],[.78,.79,.80,.80,.80],.23,.025,8)
# what EBIT is needed for 5x at FY31 with 226.5M ADS and ~1.7B net cash
for m in (10,12,16,20):
    need=(5*P0*226.4/1000-1.7)/m
    print('5x at Y5 needs EBIT $%.2fB at %dx'%(need,m))
