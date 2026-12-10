import sys, json, pathlib
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
import s3_enrich as E
from common import sec_json
E.OUTDIR=pathlib.Path('/tmp/claude-0/s/834364320345/scratchpad/search/fg/enr')
tick=sec_json("https://www.sec.gov/files/company_tickers_exchange.json")
cmap={r[2].upper():r[0] for r in tick['data']}
def v(m,k):
    x=m.get(k); 
    if x is None: return None
    return x.get('value') if isinstance(x,dict) else x
for t in sys.argv[1:]:
    cik=cmap.get(t)
    if not cik: print(t,'NO CIK'); continue
    r=E.enrich({'symbol':t,'cik':cik})
    m=r['metrics']
    f=lambda k: v(m,k)
    def fm(x,p=False):
        if x is None: return 'NA'
        return f"{x*100:.1f}%" if p else f"{x/1e6:,.1f}M"
    print(f"== {t} CIK {cik} {r.get('sec_name')} | country {r.get('biz_country')} inc {r.get('state_inc')} | last periodic {r.get('last_periodic')} {r.get('last_periodic_form')} | mode {r.get('period_mode')} q0 {f('q0_end')}")
    print(f"  rev_ttm {fm(f('rev_ttm'))} prior {fm(f('rev_ttm_prior'))} g {fm(f('rev_growth_ttm'),1)} | yoy4q {[(e,round(y,3) if y is not None else None) for e,y in (f('rev_yoy_last4q') or [])]}")
    print(f"  gm {fm(f('gm_ttm'),1)} (prior {fm(f('gm_ttm_prior'),1)}) opm {fm(f('opm_ttm'),1)} (prior {fm(f('opm_ttm_prior'),1)}) opm_q0 {fm(f('opm_q0'),1)} opinc_ttm {fm(f('opinc_ttm'))}")
    print(f"  ocf {fm(f('ocf_ttm'))} fcf {fm(f('fcf_ttm'))} sbc {fm(f('sbc_ttm'))} ({fm(f('sbc_pct_rev'),1)}) ebitda {fm(f('ebitda_ttm'))}")
    print(f"  bs {f('bs_date')} cash {fm(f('cash'))} sti {fm(f('sti'))} debt {fm(f('debt'))} [{(m.get('debt') or {}).get('source','')[:120]}] equity {fm(f('equity'))}")
    sc=m.get('share_cagr') or {}
    print(f"  share_cagr {fm(sc.get('value'),1)} {sc.get('source','')} start {sc.get('start')} dil_q0 {fm(f('dil_shares_q0'))} cover {fm(f('cover_shares'))}")
    print(f"  rev series: {[(k[2:7],round(x/1e6,1)) for k,x in list(r['series'].get('rev',{}).items())[-9:]]}")
    print(f"  opinc series: {[(k[2:7],round(x/1e6,1)) for k,x in list(r['series'].get('opinc',{}).items())[-9:]]}")
    print(f"  gp series: {[(k[2:7],round(x/1e6,1)) for k,x in list(r['series'].get('gp',{}).items())[-9:]]}")
    print(f"  flags {r.get('flags')} shelf24m {r.get('shelf_24m')[:6] if r.get('shelf_24m') else None} mna {r.get('mna_9m')} f4_6m {r.get('form4_6m')} 8k402 {r.get('k8_402_12m')} 401 {r.get('k8_401_12m')}")
