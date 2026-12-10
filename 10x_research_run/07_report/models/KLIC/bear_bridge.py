# KLIC red-team corrected bridge (computed 2026-12-09). Inputs cited in KLIC_bear.md.
P0=57.87; FD0=54.37; NC0=517.0; DPS=0.82; TAX=0.21; RATE=0.03
def run(name, revs, opms, conv, buyback, sh_growth, mults):
    nc=NC0; sh=FD0; ebits=[]
    for r,m in zip(revs,opms):
        ebit=r*m; ii=RATE*nc; ni=(ebit+ii)*(1-TAX); fcf=conv*ni
        sh=sh*(1+sh_growth); div=DPS*sh
        nc=nc+fcf-div-buyback; ebits.append(ebit)
    out={}
    for k in mults:
        eq=k*ebits[-1]+nc; px=eq/sh; out[k]=(round(px,2), round(px/P0,2))
    print(f"{name}: FY31 rev {revs[-1]} EBIT {ebits[-1]:.0f} netcash {nc:.0f} shares {sh:.2f} -> ", out)
    return out
# Bull's base replicated with P0 57.87 (bull used 57.98)
run('bull base (replicated)', [1700,1500,1650,1900,2100],[0.20,0.18,0.22,0.235,0.25],0.85,60,-0.005,[8,12])
# Corrected base: one down-cycle, FY31 upper-mid-cycle
run('corrected base', [1690,1300,1250,1500,1750],[0.23,0.14,0.13,0.18,0.22],0.90,35,0.0,[7,10,12])
# Corrected bear: FY23-style -45% then partial recovery
run('corrected bear', [1650,950,900,1050,1200],[0.22,0.06,0.04,0.10,0.14],1.00,20,0.003,[8,10,12])
# Bull's bull with corrected 15x multiple
run('bull-bull at 15x/22x', [1800,2100,2700,3300,3900],[0.25,0.27,0.31,0.32,0.33],0.70,40,0.003,[15,22])
# Corrected bull: TCB wins, shallow cycle
run('corrected bull', [1800,1700,2100,2500,3000],[0.25,0.22,0.27,0.29,0.30],0.80,50,0.0,[12,15,18])
# Solve: EBIT needed at FY31 for 5x given multiple and ~1.3B net cash, 54.4M sh
for k in [8,10,12,15,20]:
    need=(5*P0*54.4-1300)/k
    print(f"5x needs FY31 EBIT ${need:.0f}M at {k}x EV/EBIT -> revenue at 25% OPM ${need/0.25:.0f}M, at 30% ${need/0.30:.0f}M")
