P0=29.57; FD0=39.24
def run(revs, opms, mult, start_cash=250.0, buyback=35.0, other_inv=10.0, sh_drift=-0.003, tax=0.24, int_rate=0.025, da=0.005, sbc=0.028, capex=0.008, cash_credit=1.0, label=''):
    cash=start_cash; sh=FD0
    for r,m in zip(revs,opms):
        ebit=r*m; inte=cash*int_rate; ni=(ebit+inte)*(1-tax)
        fcf=ni+r*sbc+r*da-r*capex
        cash=cash+fcf-buyback-other_inv; sh*=1+sh_drift
    r=revs[-1]; ebitda=r*opms[-1]+r*da
    ev=ebitda*mult; eq=ev+cash*cash_credit; px=eq/sh
    print(f'{label:55s} FY31 rev {r:6.0f} opm {opms[-1]:.1%} EBITDA {ebitda:5.0f} x{mult:4.1f} EV {ev:6.0f} cash {cash:5.0f} sh {sh:5.2f} -> ${px:6.2f} = {px/P0:4.2f}x')
    return px
bull_rev=[910,960,1040,1110,1190]; bull_opm=[0.11,0.115,0.125,0.13,0.135]
run(bull_rev,bull_opm,10,start_cash=254,buyback=40,other_inv=0,sh_drift=-0.005,label='Bull base replicated (approx; bull got $61.86)')
run(bull_rev,bull_opm,9,start_cash=254,buyback=40,other_inv=0,sh_drift=-0.005,label='(1) exit 9x (insurance lead-gen peer median ~8.8x)')
cyc_rev=[900,830,900,990,1070]
run(cyc_rev,bull_opm,9,start_cash=254,buyback=40,other_inv=0,sh_drift=-0.005,label='(2) + one carrier pullback yr (FY28 -8%)')
my_opm=[0.105,0.08,0.105,0.115,0.12]
run(cyc_rev,my_opm,9,start_cash=254,buyback=40,other_inv=0,sh_drift=-0.005,label='(3) + opm path 10.5/8/10.5/11.5/12')
base=run(cyc_rev,my_opm,9,start_cash=250,buyback=35,other_inv=10,sh_drift=-0.003,label='(4) + cash 250, AI/M&A 10/yr, shares -0.3%/yr = CORRECTED BASE')
run(cyc_rev,my_opm,9,start_cash=250,buyback=35,other_inv=10,sh_drift=-0.003,cash_credit=0.8,label='   sensitivity: controlled-co cash credited at 80%')
run(cyc_rev,my_opm,11,start_cash=250,buyback=35,other_inv=10,sh_drift=-0.003,label='   sensitivity: 11x exit')
run(cyc_rev,my_opm,7,start_cash=250,buyback=35,other_inv=10,sh_drift=-0.003,label='   sensitivity: 7x exit')
run([913,1010,1110,1220,1340],[0.11,0.12,0.13,0.135,0.14],10,start_cash=250,buyback=35,other_inv=10,sh_drift=-0.003,label='   upside base: no cycle, ~10% CAGR, 14% opm, 10x')
# Bear: 2023 replica in FY28 then partial recovery, AI disintermediation pressures VMM
run([880,640,700,760,820],[0.09,-0.02,0.04,0.06,0.07],7,start_cash=250,buyback=20,other_inv=10,sh_drift=0.005,label='Bear: FY28 -27% (2023 replica), slow recovery, 7x')
run([880,640,600,600,620],[0.09,-0.02,0.0,0.02,0.03],8,start_cash=250,buyback=10,other_inv=10,sh_drift=0.01,label='Deep bear: + AI disintermediation (pre-mortem path)')
# Bull 10x needs
run([960,1200,1500,1900,2400],[0.13,0.15,0.17,0.19,0.21],20,start_cash=254,buyback=40,other_inv=0,sh_drift=0.0,label='Bull 10x replicated (bull got $296.64)')
run([960,1200,1500,1900,2400],[0.13,0.15,0.17,0.19,0.21],15,start_cash=254,buyback=40,other_inv=0,sh_drift=0.0,label='Bull 10x path at a 15x (QNST-level) multiple')
# What does 5x at Y5 need?
tgt=5*P0
for mult in [10,12,15]:
    for opm in [0.12,0.15,0.18,0.21]:
        # solve revenue needed for 5x with cash ~600 and 38.7M sh
        eq=tgt*38.7; ev=eq-600; ebitda=ev/mult; rev=ebitda/(opm+0.005)
        print(f'5x at Y5 needs: mult {mult}x opm {opm:.0%} -> EBITDA {ebitda:5.0f}M, revenue {rev:5.0f}M ({(rev/822)**(1/5)-1:.0%} CAGR from FY26E $822M)')
