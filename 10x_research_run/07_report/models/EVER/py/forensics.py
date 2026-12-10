import json
E=json.load(open('/home/user/git_day_2/10x_research_run/01_screen/data/shortlist_enriched/EVER.json'))
rev=E['series']['rev']; opi=E['series']['opinc']
ad={'2024-03-31':60.2e6,'2024-06-30':80.7e6,'2024-09-30':100.6e6,'2024-12-31':103.463e6,'2025-03-31':119.772e6,'2025-06-30':111.109e6,'2025-09-30':123.8e6,'2025-12-31':145.985e6,'2026-03-31':134.954e6,'2026-06-30':138.189e6,'2026-09-30':155.444e6,
    '2023-03-31':73.6e6,'2023-06-30':43.3e6,'2023-09-30':35.6e6,'2023-12-31':35.0e6}
ar={'2023-03-31':39.186,'2023-06-30':22.05,'2023-09-30':22.151,'2023-12-31':21.181,'2024-03-31':38.286,'2024-06-30':48.033,'2024-09-30':48.244,'2024-12-31':61.346,'2025-03-31':61.803,'2025-06-30':54.96,'2025-09-30':68.179,'2025-12-31':75.149,'2026-03-31':71.783,'2026-06-30':76.024,'2026-09-30':79.945}
ap={'2024-12-31':59.975,'2025-03-31':57.286,'2025-06-30':58.993,'2025-09-30':67.945,'2025-12-31':76.851,'2026-03-31':68.216,'2026-06-30':70.288,'2026-09-30':83.595}
print('quarter  rev  VMM  opm  DSO  overhead%')
for q in sorted(ad):
    r=rev[q]; vmm=(r-ad[q])/r; om=opi[q]/r
    dso=ar[q]*1e6/r*91.25
    print(q, round(r/1e6,1), f'{vmm:.1%}', f'{om:.1%}', round(dso,1), f'{vmm-om:.1%}', 'AP/ad days', round(ap.get(q,0)*1e6/ad[q]*91.25,1) if q in ap else '')
# related party
rp={'FY23':(3.6,187.5),'FY24':(14.5,344.963),'FY25':(41.2,500.666),'9M-26':(42.5,428.587),'Q3-25':(12.7,123.8),'Q3-26':(17.7,155.444)}
for k,(a,b) in rp.items(): print('RP',k,a,'% of ad',f'{a/b:.1%}')
print('RP Q3-26 % revenue', 17.7/218.077)
# TTM
ttm_rev=799.335; ttm_ocf=121.414; capex=6.093; sbc=22.974
# current tax TTM: total tax TTM = -38.19+5.691+5.324+6.965 ; deferred TTM = Q4-25 deferred + 9M26 deferred
tot_tax=-38.190+5.691+5.324+6.965
q4_def=-38.428  # FY25 deferred; 9M-25 deferred not tagged (full VA) -> assume ~0
def_ttm=q4_def+12.949
cur_tax=tot_tax-def_ttm
pretax_ttm=89.466+ (0.956+3.235) + (-0.079-0.0)  # op inc + interest + other approx
print('TTM total tax',round(tot_tax,2),'deferred',round(def_ttm,2),'current(cash-ish)',round(cur_tax,2),'pretax',round(pretax_ttm,1),'tax at 24%',round(pretax_ttm*0.24,1))
# WC contribution TTM: AP Q4-25 = 16.887-7.937 ; 9M26 6.808 ; AR Q4-25 = 13.813-6.843 ; 9M26 4.796 ; accrued Q4-25 = -2.105+0.689 ; 9M26 3.026; prepaid Q4-25 = 4.44-4.688 ; 9M26 -0.185
apc=(16.887-7.937)+6.808; arc=(13.813-6.843)+4.796; acc=(-2.105+0.689)+3.026; pre=(4.44-4.688)+(-0.185)
wc=apc-arc+acc-pre
print('TTM WC source: AP',round(apc,1),'AR use',round(arc,1),'accrued',round(acc,1),'prepaid',round(pre,1),'net',round(wc,1))
fcf=ttm_ocf-capex
owner=fcf-sbc-(pretax_ttm*0.24-cur_tax)-wc
print('FCF',round(fcf,1),'owner FCF (less SBC, normalized tax, ex-WC)',round(owner,1), f'{owner/ttm_rev:.1%}')
# Adj EBITDA gap
adj=94.883+(94.6-69.53)
print('TTM adj EBITDA',round(adj,1),'GAAP op inc',89.466,'gap',round(adj-89.466,1), 'gap%',f'{(adj-89.466)/89.466:.0%}')
# Q3 OCF and RP payable build
print('Q3-26 OCF',94.404-53.922,'AP change Q3',6.808+6.580,'RP payable build Q3',17.7-11.2,'RP payable 9M',11.4-3.7)
