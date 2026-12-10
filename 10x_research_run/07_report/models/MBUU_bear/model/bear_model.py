# Red-team corrected bridge for MBUU. All inputs cited in MBUU_bear.md.
P0 = 20.66                      # IBKR last 2026-12-09 20:59:51 UTC
FD0 = 19.653313 + 0.270419 + 0.294319 + 0.371900   # M shares (cover 11/2/26 + LLC units + vested dir RSUs + unvested RSU/RSA)
ND0 = 173.75 - 40.344            # net debt 9/30/26 ($M)
Q4_FCF = 15.0                    # assumed Dec-26 qtr seasonal WC release (bull ignored; we credit it)
TRA0 = 38.672
REV26 = 1026.0                   # CY26E = Jan-Sep actual 784.2 + Dec-qtr guide mid 242
scen = {
 'Bear': dict(rev=[960, 900, 940, 980, 1000], m=[0.065, 0.055, 0.070, 0.080, 0.085], mult=5.5, earn=[5,5,0], earn_sh=0.0, bb=0.0, cashadj=6.0),
 'Base': dict(rev=[1040,1075,1105,1130,1150], m=[0.085, 0.095, 0.100, 0.105, 0.105], mult=6.0, earn=[12,12,11], earn_sh=0.0, bb=0.3, cashadj=5.0),
 'Bull': dict(rev=[1100,1220,1350,1450,1520], m=[0.10, 0.125, 0.15, 0.165, 0.175], mult=6.5, earn=[28,28,28.2], earn_sh=0.0, bb=0.5, cashadj=4.0),
}
def run(name, s, verbose=False):
    price_y5 = P0
    for it in range(60):
        nd = ND0 - Q4_FCF; sh = FD0; tra = TRA0; prev = REV26
        rows = []
        for y in range(5):
            r = s['rev'][y]; e = r * s['m'][y]
            dep = 34 + 1.0*y; amort = [10.6,10.0,9.5,9.0,8.5][y]
            interest = max(nd, 0) * 0.06 + 1.5
            sbc = 0.006 * r
            ebt = e - sbc - s['cashadj'] - dep - amort - interest
            tax = max(ebt, 0) * 0.24
            capex = 0.035 * r
            dnwc = 0.12 * (r - prev); prev = r
            trapay = min(3.0 + 0.01*max(ebt,0), tra); tra -= trapay
            fcf = e - s['cashadj'] - interest - tax - capex - dnwc - trapay
            earn = s['earn'][y] if y < 3 else 0
            px_y = P0 * (price_y5 / P0) ** ((y + 1) / 5)
            sh += sbc / px_y                       # SBC issued as shares at path price
            post = fcf - earn
            bb = s['bb'] * post if post > 0 else 0
            sh -= bb / px_y
            nd = nd - post + bb
            rows.append((2027+y, r, e, fcf, nd, sh, px_y))
        ev = s['mult'] * rows[-1][2]
        eq = ev - nd - tra
        newp = eq / sh
        if abs(newp - price_y5) < 1e-4: break
        price_y5 = 0.5*price_y5 + 0.5*newp
    if verbose:
        for rr in rows: print(name, ' '.join(f'{x:,.1f}' if isinstance(x,float) else str(x) for x in rr))
    return dict(ebitda=rows[-1][2], fcf=rows[-1][3], nd=nd, tra=tra, sh=sh, ev=ev, eq=eq, px=newp, mult=newp/P0)
res = {k: run(k, v, True) for k, v in scen.items()}
for k, r in res.items():
    print(k, {a: round(b, 2) for a, b in r.items()})
probs = {'Bear': 0.37, 'Base': 0.55, 'Bull': 0.08}
print('prob-weighted Y5 multiple', round(sum(probs[k]*res[k]['mult'] for k in res), 2))
# sensitivity of base to exit multiple and margin
for mult in [4.5, 5.0, 6.0, 6.5, 7.0]:
    s = dict(scen['Base']); s['mult'] = mult; print('Base mult', mult, round(run('x', s)['mult'], 2))
for m5 in [0.09, 0.10, 0.105, 0.115, 0.125]:
    s = dict(scen['Base']); s['m'] = scen['Base']['m'][:4] + [m5]; print('Base Y5 margin', m5, round(run('x', s)['mult'], 2))
# bull: what multiple is needed for 5x terminal
for mult in [6.5, 7.0, 8.0, 9.0]:
    s = dict(scen['Bull']); s['mult'] = mult; print('Bull mult', mult, round(run('x', s)['mult'], 2))
# Bull math re-based at the new P0
print('bull dossier base 53.24/P0 =', round(53.24/P0, 2), ' bull 129.43/P0 =', round(129.43/P0, 2))
