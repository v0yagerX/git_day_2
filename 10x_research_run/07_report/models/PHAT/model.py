# PHAT scenario model. Verified inputs (10-Q Q3-26 acc 0001193125-26-436961; IBKR P0) + labelled assumptions.
import json
P0 = 5.25
# ---- verified starting point 2026-09-30 ----
cash_q3 = 184.558
tl_principal = 175.0          # Hercules term loan, + final fee 3.5
rif_paid_q3 = 36.4            # aggregate RIF payments to 9/30/26
RIF_INV = 275.0; RIF_CAP = 2*RIF_INV; RIF_MIN_2028 = RIF_INV
# FD shares at P0 (TSM): basic 81.291520 (cover 10/27/26) + PFW 3.859 + RSU 2.819774 + PSU 0.393636 + options TSM est 0.8
FD0 = 81.291520 + 3.859 + 2.819774 + 0.393636 + 0.8
# Q4-26 estimate: revenue = FY guide mid 317.5 - 9M 217.297
q4_rev = 317.5 - 217.297
rif_rate = 0.08   # 2026 YTD effective = 19.016/217.297 = 8.75%; assume 8.0% with annual-threshold step-downs (UNVERIFIED tiers)
def run(name, rev, gm, opex, sbc, miles, dil, ev_mult_y3, metric_y3, ev_mult_y5, metric_y5, raise_2028=0.0, raise_px=None, tax=0.05):
    years = [2027, 2028, 2029, 2030, 2031]
    # Q4-26 roll-forward (estimate): op income ~ +8, RIF pay 0.0875*q4_rev, TL interest 4.3, int inc 1.6, WC -5
    cash = cash_q3 + 8 + 5.9 - 0.0875*q4_rev - 4.3 + 1.6 - 5
    rif_paid = rif_paid_q3 + 0.0875*q4_rev
    tl = tl_principal
    sh = FD0
    prev_rev = 317.5
    rows = []
    for i, y in enumerate(years):
        R = rev[i]; GP = R*gm[i]
        ebit = GP - opex[i] - sbc[i] - miles[i]
        ebitda = ebit + 0.5 + 0  # D&A ~0.5
        # term loan: amort 52.5 in 2028, balloon 2029 (126 incl 3.5 fee)
        tl_int = tl*0.0985
        tl_pay = 0.0
        if y == 2028: tl_pay = 52.5
        if y == 2029: tl_pay = tl - 52.5 + 3.5 if tl > 0 else 0; tl_pay = 126.0
        int_inc = max(cash, 0)*0.035
        rif_pay = min(rif_rate*R, max(RIF_CAP - rif_paid, 0))
        rif_paid += rif_pay
        trueup = 0.0
        if y == 2028 and rif_paid < RIF_MIN_2028:
            trueup = RIF_MIN_2028 - rif_paid; rif_paid += trueup
        pretax = ebit - tl_int + int_inc  # (GAAP RIF interest ignored for cash tax approx)
        taxes = tax*max(pretax - rif_pay, 0)
        dNWC = 0.05*(R - prev_rev)
        fcf_unlev = ebit + sbc[i] - taxes - dNWC - 0.5
        fcf_eq = fcf_unlev - tl_int + int_inc - rif_pay
        cash += fcf_eq - tl_pay - trueup
        tl = max(tl - (52.5 if y == 2028 else 0) - (122.5 if y == 2029 else 0), 0)
        raised = 0
        if y == 2028 and raise_2028 > 0:
            cash += raise_2028; new = raise_2028/raise_px; sh += new; raised = new
        sh *= (1+dil)
        rif_rem = max(RIF_CAP - rif_paid, 0)
        ni = pretax - taxes - 0.10*(rif_rem)  # crude: GAAP RIF interest ~10% of remaining
        rows.append(dict(year=y, rev=R, gm=gm[i], ebit=round(ebit,1), opm=round(ebit/R,3), ebitda=round(ebitda,1),
                         tl_int=round(tl_int,1), rif_pay=round(rif_pay,1), trueup=round(trueup,1), taxes=round(taxes,1),
                         fcf_eq=round(fcf_eq,1), fcf_margin=round(fcf_eq/R,3), cash=round(cash,1), tl=round(tl,1), rif_rem=round(rif_rem,1),
                         net_debt=round(tl + (3.5 if tl>0 else 0) + rif_rem - cash,1), shares=round(sh,2), raised_sh=round(raised,2), ni_approx=round(ni,1)))
        prev_rev = R
    def price(yidx, mult, metric):
        r = rows[yidx]
        base = r['ebitda'] if metric == 'ebitda' else r['rev']
        ev = mult*base
        eq = ev - r['net_debt']
        return round(ev,1), round(eq,1), round(eq/r['shares'],2), round(eq/r['shares']/P0,2)
    y3 = price(2, ev_mult_y3, metric_y3); y5 = price(4, ev_mult_y5, metric_y5)
    return rows, y3, y5

S = {}
# BEAR: GAIN extension for tablets vacated/carved out; ANDAs accepted 2027; generic entry ~Q3-2030 after Orange Book DS (4/10/2030) / DP (8/11/2030) patents
S['bear'] = run('bear', rev=[430,490,505,320,110], gm=[0.79,0.79,0.79,0.74,0.62], opex=[250,255,255,200,120], sbc=[24,22,20,15,10],
                miles=[0,20,0,0,0], dil=0.04, ev_mult_y3=1.2, metric_y3='ebitda', ev_mult_y5=0.5, metric_y5='rev', raise_2028=0, raise_px=None)
# BASE: GAIN extension upheld (NCE*GAIN to 5/3/2032); tegoprazan launches 2027; revenue near consensus then decelerates
S['base'] = run('base', rev=[470,575,660,730,770], gm=[0.79]*5, opex=[255,270,285,295,300], sbc=[25]*5,
                miles=[15,25,0,35,0], dil=0.03, ev_mult_y3=4.5, metric_y3='ebitda', ev_mult_y5=1.0, metric_y5='ebitda')
# BULL: upheld + pediatric +6mo (Nov-2032) + PRN NERD label ~2029 + PCP expansion; revenue toward mgmt "$1B GI" aspiration
S['bull'] = run('bull', rev=[520,690,860,1000,1100], gm=[0.79]*5, opex=[270,300,330,350,360], sbc=[28]*5,
                miles=[25,50,50,50,0], dil=0.025, ev_mult_y3=7.0, metric_y3='ebitda', ev_mult_y5=1.5, metric_y5='ebitda')
for k,(rows,y3,y5) in S.items():
    print('=====',k)
    for r in rows: print(r)
    print('Y3 (EV, equity, price, xP0):', y3); print('Y5 (EV, equity, price, xP0):', y5)
json.dump({k:{'rows':v[0],'y3':v[1],'y5':v[2]} for k,v in S.items()}, open('/tmp/claude-0/s/834364320345/scratchpad/PHAT/model_out.json','w'), indent=1)
print('FD0', FD0, 'mcap FD', FD0*P0)
