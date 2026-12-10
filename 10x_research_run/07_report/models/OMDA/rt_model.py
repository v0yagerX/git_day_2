P0=12.35
cash0=243.151; opt_cash=7.631*8.20  # $62.6M if all options exercised
sh0=62.038+7.631+3.595  # gross: basic + all options + all RSUs = 73.26M
def run(name,g,opm,fcfm,dil,exitEVS=None,exitEVEBIT=None,rint=0.035,y=5):
    rev=345.0; cash=cash0+opt_cash; sh=sh0; out=[]
    for i in range(y):
        rev*=1+g[i]; ebit=rev*opm[i]; fcf=rev*fcfm[i]; intinc=cash*rint*0.85  # after some tax leakage later
        cash+=fcf+intinc; sh*=1+dil
        out.append((2027+i,round(rev,1),round(ebit,1),round(fcf,1),round(cash,1),round(sh,2)))
    ev = rev*exitEVS if exitEVS else ebit*exitEVEBIT
    eq=ev+cash; px=eq/sh
    return out,ev,eq,px,px/P0
cases={
 'bear_reprice':dict(g=[0.02,0.03,0.04,0.04,0.04],opm=[-0.03,0.0,0.02,0.04,0.05],fcfm=[0.0,0.02,0.04,0.05,0.06],dil=0.045,exitEVS=0.9),
 'base_corrected':dict(g=[0.13,0.12,0.11,0.10,0.09],opm=[0.04,0.06,0.08,0.10,0.12],fcfm=[0.06,0.08,0.10,0.12,0.13],dil=0.035,exitEVEBIT=15),
 'bull_bridge_as_bull':dict(g=[0.28,0.30,0.30,0.28,0.25],opm=[0.06,0.11,0.16,0.21,0.26],fcfm=[0.08,0.12,0.16,0.19,0.22],dil=0.02,exitEVS=7.5),
}
for k,v in cases.items():
    out,ev,eq,px,m=run(k,**v)
    print(k); [print('  ',o) for o in out]
    print('   EV',round(ev),'Eq',round(eq),'px',round(px,2),'mult',round(m,2))
# base Y3 (FY29) corrected
out,ev,eq,px,m=run('b3',g=[0.13,0.12,0.11],opm=[0.04,0.06,0.08],fcfm=[0.06,0.08,0.10],dil=0.035,exitEVEBIT=18,y=3)
print('base Y3', out[-1], round(ev),round(px,2),round(m,2))
# sensitivity: what does corrected base give at bull's 2.2x EV/S
out,ev,eq,px,m=run('b',g=[0.13,0.12,0.11,0.10,0.09],opm=[0.04,0.06,0.08,0.10,0.12],fcfm=[0.06,0.08,0.10,0.12,0.13],dil=0.035,exitEVS=2.2)
print('base@2.2xEVS',round(px,2),round(m,2))
# bull base with only dilution fixed (3.5%) and P0 12.35
out,ev,eq,px,m=run('bb',g=[0.19,0.16,0.14,0.12,0.11],opm=[0.06,0.08,0.10,0.13,0.15],fcfm=[0.09,0.11,0.13,0.15,0.16],dil=0.035,exitEVS=2.2)
print('bull base path, 3.5% dil',round(px,2),round(m,2), out[-1])
# Cigna repricing sensitivity on FY26 run-rate
cigna_ann=57.7*4
for cut in [0.05,0.10,0.15]:
    print('cigna price cut',cut,'rev hit $M',round(cigna_ann*cut,1),'pct of FY26 rev',round(cigna_ann*cut/345*100,1))
