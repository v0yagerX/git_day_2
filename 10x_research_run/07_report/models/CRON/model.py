# CRON Stage-2 model (all $M unless noted). Inputs cited in dossier.
P0=3.08
basic=366.471299; rsu=5.085838; dsu=0.905079; opts=0.588317; opt_k_cad=5.68; usdcad=1.43368
p0_cad=P0*usdcad
opt_itm = opts if opt_k_cad<p0_cad else 0.0
fd = basic+rsu+opt_itm
mcap_basic=basic*P0; mcap_fd=fd*P0
cash=411.191; restricted=3.826; sti=329.983; ncdep=95.629
cash_tot=cash+restricted+sti+ncdep
canad_close_eur=42.5; eurusd_close=1.119507
canad_usd=canad_close_eur*eurusd_close
leases=0.299+0.912
nci_book=52.673
loans=0.079+17.485; other_inv=5.424
cash_pf=cash_tot-canad_usd
ev_reported=mcap_basic-cash_tot+leases+nci_book
ev_pf=mcap_basic-cash_pf+leases+nci_book
print(f"P0 CAD {p0_cad:.3f}; options ITM? {opt_itm}")
print(f"FD shares {fd:.3f}M (+DSU if share-settled {fd+dsu:.3f}); mcap basic {mcap_basic:.1f}, FD {mcap_fd:.1f}")
print(f"cash total 9/30 {cash_tot:.3f}; CanAdelaar closing USD {canad_usd:.1f}; pro forma cash {cash_pf:.1f}")
print(f"EV reported {ev_reported:.1f}; EV pro forma {ev_pf:.1f}; EV pf ex non-op loans/inv {ev_pf-loans-other_inv:.1f}")
q={'rev':[44.531,45.210,53.007,63.450],'rev_p':[30.301,32.262,33.455,36.339],
   'gp':[16.189,19.153,28.451,32.283],'op':[-7.496,-1.833,7.404,9.026],'op_p':[-11.365,-4.072,-5.324,-0.503],
   'ocf':[11.835,10.898,24.010,34.336],'capex':[2.139,1.875,1.739,9.949],'sbc':[1.248,1.313,1.557,2.310],'da':[3.657,3.727,3.374,4.711]}
R=sum(q['rev']); Rp=sum(q['rev_p'])
print(f"TTM rev {R:.3f} prior {Rp:.3f} growth {R/Rp-1:.3%}")
print(f"TTM GM {sum(q['gp'])/R:.3%}; OPM {sum(q['op'])/R:.3%}; opinc {sum(q['op']):.3f} prior {sum(q['op_p']):.3f}")
print(f"incremental OPM {(sum(q['op'])-sum(q['op_p']))/(R-Rp):.3%}")
fcf=sum(q['ocf'])-sum(q['capex']); print(f"FCF {fcf:.3f} margin {fcf/R:.3%}; SBC% {sum(q['sbc'])/R:.3%}; EBITDA {sum(q['op'])+sum(q['da']):.3f}")
int_rcvd_ttm=26.835+(39.130-32.148); int_inc_ttm=26.910+(39.963-30.404)
print(f"TTM interest received {int_rcvd_ttm:.3f}; interest income net {int_inc_ttm:.3f}")
print(f"FCF ex interest received {fcf-int_rcvd_ttm:.3f}; ex also tax refund 12.127 -> {fcf-int_rcvd_ttm-12.127:.3f}")
adj_ttm=35.243+(10.110-9.654); print(f"TTM adj EBITDA {adj_ttm:.3f}")
canad_rev_eur=57.5/1.4; canad_ebitda_eur=57.5/2.9; eurusd_now=1.083072
print(f"CanAdelaar annualized rev EUR {canad_rev_eur:.1f} USD {canad_rev_eur*eurusd_now:.1f}; adjEBITDA EUR {canad_ebitda_eur:.1f} USD {canad_ebitda_eur*eurusd_now:.1f}")
pf_adj=adj_ttm+canad_ebitda_eur*eurusd_now; runrate=17.076*4+canad_ebitda_eur*eurusd_now
print(f"PF TTM adj EBITDA {pf_adj:.1f}; EV_pf/PF adj EBITDA {ev_pf/pf_adj:.2f}x; run-rate {runrate:.1f} -> {ev_pf/runrate:.2f}x")
print(f"EV_pf / PF TTM revenue {ev_pf/(R+canad_rev_eur*eurusd_now):.2f}x (PF rev {R+canad_rev_eur*eurusd_now:.1f})")
# DSO / DIO
print(f"DSO net-rev basis Q3'26 {44.227/63.450*92:.1f}d vs Q3'25 {27.091/36.339*92:.1f}d; gross-rev basis {44.227/83.904*92:.1f} vs {27.091/48.828*92:.1f}")
print(f"DIO Q3'26 {54.524/(29.525)*92:.1f}d vs Q3'25 {48.167/17.501*92:.1f}d")
# share CAGR
print(f"3y diluted WASO CAGR {(370.723706/381.100005)**(1/3)-1:.3%}; basic 12/31/25->11/2/26 {366.471299/381.592969-1:.3%}")
print(f"Altria % now est {156.573537/basic:.2%}")
eq_attr=1071.939; gw=63.984; intang=7.653
print(f"P/B {mcap_basic/eq_attr:.2f}; P/TBV {mcap_basic/(eq_attr-gw-intang):.2f}")
print('5x price',5*P0,'10x',10*P0,'5x mcap FD',5*P0*fd,'10x mcap FD',10*P0*fd)

# Scenario engine
def scen(name, revs, ebitda_m, fcf_m, int_yield, tax, buyback, mna, earnout, sbc_dil, mult_y3, mult_y5, nci, shares0=fd, cash0=cash_pf, extra_issue=None):
    years=[2027,2028,2029,2030,2031]
    c=cash0; sh=shares0; out={}
    for i,y in enumerate(years):
        rev=revs[i]; e=ebitda_m[i]*rev; f=fcf_m[i]*rev
        interest=c*int_yield*(1-tax[i])
        px_guess = out.get('px',P0)
        c = c + f + interest - buyback[i] - mna[i] - earnout[i]
        # buyback shares at running price proxy (P0 path interpolated)
        sh = sh*(1+sbc_dil) - buyback[i]/max(px_guess,1.0)
        if extra_issue: sh += extra_issue[i]
        if y in (2029,2031):
            m = mult_y3 if y==2029 else mult_y5
            ev = m*e
            eq = ev + c + loans + other_inv - nci[0 if y==2029 else 1] - leases
            px = eq/sh
            out[y]=(rev,e,f,interest,c,sh,m,ev,eq,px,px/P0)
            out['px']=px
    print(f"--- {name}")
    for y in (2029,2031):
        rev,e,f,interest,c,sh,m,ev,eq,px,mx=out[y]
        print(f"{y}: rev {rev:.0f} EBITDA {e:.0f} opFCF {f:.0f} int(after tax) {interest:.1f} cash {c:.0f} shares {sh:.1f} mult {m}x EV {ev:.0f} equity {eq:.0f} px ${px:.2f} = {mx:.2f}x")
    return out
z=[0]*5
bear=scen('BEAR',[222,226,232,238,244],[0.08,0.09,0.10,0.10,0.10],[0.03,0.03,0.04,0.04,0.04],0.03,[0.15]*5,[40,40,40,30,30],[0,150,0,0,0],[10,10,0,0,0],0.008,6,6,[70,75])
base=scen('BASE',[265,298,330,360,390],[0.17,0.18,0.19,0.20,0.21],[0.08,0.09,0.10,0.11,0.12],0.03,[0.15,0.15,0.18,0.20,0.20],[45,45,45,45,45],[0,100,0,0,0],[10,10,0,0,0],0.008,9,9,[100,110])
bull=scen('BULL',[300,400,550,720,900],[0.20,0.22,0.24,0.26,0.27],[0.10,0.12,0.13,0.14,0.15],0.03,[0.15,0.18,0.20,0.22,0.25],[20,20,20,0,0],[150,200,150,0,0],[10,10,0,0,0],0.008,22,20,[150,200])
# 10x requirement solve
for sh in [365,371.6]:
  need_eq=10*P0*sh; print(f"10x needs equity {need_eq:.0f} at {sh}M sh; with net cash ~600 & NCI 300 -> EV {need_eq-600+300:.0f}; at 22x -> EBITDA {(need_eq-600+300)/22:.0f}; at 25% margin rev {(need_eq-600+300)/22/0.25:.0f}")
  need5=5*P0*sh; print(f"5x needs equity {need5:.0f}; with net cash ~650 & NCI 200 -> EV {need5-650+200:.0f}; at 20x EBITDA {(need5-650+200)/20:.0f}; at 25% margin rev {(need5-650+200)/20/0.25:.0f}; at 10x EBITDA {(need5-650+200)/10:.0f}")
