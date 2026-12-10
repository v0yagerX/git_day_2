P0=4.54; FD0=65.97; NCI=7.2
def run(name, rev_path, m_path, mult, nd0, dil, capex_pct=0.03, wc_pct=0.12, interest=None, tax=None, restr=None, rodaros=15, rod_year=2029, extra=0):
    nd=nd0; prev=1393; out=[]
    for i,(y,r,m) in enumerate(zip(range(2027,2032),rev_path,m_path)):
        e=r*m; capex=capex_pct*r; wc=wc_pct*max(r-prev,0); it=interest[i]; tx=tax[i]; rs=restr[i]
        fcf=e-capex-wc-it-tx-rs; nd=nd-fcf+(rodaros if y==rod_year else 0); prev=r
        out.append((y,round(r),round(e),round(fcf),round(nd)))
    sh=FD0*(1+dil)**5
    ev=mult*out[-1][2]; eq=ev-nd-NCI; px=eq/sh
    print(name); [print('  ',o) for o in out]
    print(f'   FY31 EBITDA {out[-1][2]} x{mult} EV {ev:.0f} netdebt {nd:.0f} equity {eq:.0f} shares {sh:.1f}M price ${px:.2f} = {px/P0:.2f}x P0')
    return px/P0
# Corrected base
rev=[1430,1480,1530,1565,1600]; mg=[0.048,0.055,0.060,0.063,0.065]
run('CORRECTED BASE 6.0x', rev, mg, 6.0, 175, 0.015, interest=[27,28,27,26,25], tax=[12,13,14,14,15], restr=[6,6,5,5,5])
run('CORRECTED BASE 7.0x', rev, mg, 7.0, 175, 0.015, interest=[27,28,27,26,25], tax=[12,13,14,14,15], restr=[6,6,5,5,5])
run('CORRECTED BASE 6.0x, bull net debt 154', rev, mg, 6.0, 154, 0.015, interest=[27,28,27,26,25], tax=[12,13,14,14,15], restr=[6,6,5,5,5])
# bull base replicated with only margin corrected to 6.5%
run('BULL BASE REV + 6.5% margin', [1480,1540,1600,1650,1700],[0.05,0.06,0.065,0.065,0.065],6.0,160,0.01,interest=[26,26,26,24,22],tax=[12,12,12,13,14],restr=[0,0,0,0,0])
# Corrected bull
run('CORRECTED BULL 5.5x', [1500,1700,1900,1950,1950],[0.065,0.085,0.10,0.105,0.10],5.5,175,0.005,interest=[27,26,22,18,14],tax=[14,20,30,36,36],restr=[5,5,5,5,5])
run('CORRECTED BULL 7.0x', [1500,1700,1900,1950,1950],[0.065,0.085,0.10,0.105,0.10],7.0,175,0.005,interest=[27,26,22,18,14],tax=[14,20,30,36,36],restr=[5,5,5,5,5])
# Corrected bear
run('CORRECTED BEAR 6.0x', [1390,1400,1430,1450,1460],[0.040,0.045,0.050,0.050,0.050],6.0,180,0.02,interest=[28,33,34,34,34],tax=[12,12,12,12,12],restr=[6,6,6,6,6])
