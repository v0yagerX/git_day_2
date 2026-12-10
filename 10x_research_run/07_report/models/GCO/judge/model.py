P0=27.25
rev0=2362.0  # FY27E guidance ~-3% vs FY26 2436.1; consensus 2361.7
def case(g=0.0025, m=0.025, mult=3.5, sh_chg=-0.02, netcash=60, da=54, charges=5, interest=3, tax=0.27, capex=58, sh0=10.8):
    rev=rev0*(1+g)**5
    ebit=rev*m; ebitda=ebit+da
    ni=(ebit-charges-interest)*(1-tax)
    fcf=ni+da-capex
    sh=sh0*(1+sh_chg)**5
    ev=ebitda*mult; eq=ev+netcash; px=eq/sh
    return dict(rev=rev,ebit=ebit,ebitda=ebitda,ni=ni,fcf=fcf,sh=sh,ev=ev,eq=eq,px=px,mult=px/P0,eps=ni/sh,pe=px/(ni/sh))
b=case()
for k,v in b.items(): print(k, round(v,3))
print('--- sensitivities')
for lbl,kw in [('m2.0',dict(m=0.02)),('m2.25',dict(m=0.0225)),('m3.0',dict(m=0.03)),('x3.0',dict(mult=3.0)),('x4.5',dict(mult=4.5)),('g-0.5',dict(g=-0.005)),('g+1',dict(g=0.01)),('sh-3',dict(sh_chg=-0.03)),('sh-1',dict(sh_chg=-0.01)),('bull-ish m3.0 x4.0 sh-3 g1',dict(m=0.03,mult=4.0,sh_chg=-0.03,g=0.01)),
  ('bear m0 x3 sh0 g-2 nc0',dict(m=0.0,mult=3.0,sh_chg=0.0,g=-0.02,netcash=0)),
  ('bull m7 x5 sh-6 g3.5 nc100',dict(m=0.07,mult=5.0,sh_chg=-0.06,g=0.035,netcash=100)),
  ('bull2 m5.5 x4.5 sh-5 g2.5 nc100',dict(m=0.055,mult=4.5,sh_chg=-0.05,g=0.025,netcash=100))]:
    r=case(**kw); print(lbl, 'px',round(r['px'],2),'mult',round(r['mult'],2),'ebit',round(r['ebit'],1),'sh',round(r['sh'],2))
# 5x requirement
tgt=5*P0
for sh in (9.76,8.5):
    for mult in (3.5,4.0,5.0):
        ev=tgt*sh-60; ebitda=ev/mult; ebit=ebitda-54
        print(f'5x: shares {sh}M mult {mult}x -> equity {tgt*sh:.0f} EV {ev:.0f} EBITDA {ebitda:.0f} EBIT {ebit:.0f} margin on 2392 {ebit/2392*100:.1f}% on 2800 {ebit/2800*100:.1f}%')
print('mktcap 5x at 10.78M', tgt*10.78, '2021 peak mcap Nov (14.607M)', 73.72*14.607, 'Aug(15.109M)', 73.72*15.109)
print('EV at P0', P0*10.78+77.643-31.665, 'EV/TTM adj EBITDA', (P0*10.78+77.643-31.665)/91.7, 'EV/FY27E', (P0*10.78+45.98)/(37+53.3))
print('scenario EV mult', 0.35*0.6+0.60*b['mult']+0.05*5.0)
