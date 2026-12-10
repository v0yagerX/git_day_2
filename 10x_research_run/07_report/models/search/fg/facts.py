import sys, json
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
tick=sec_json("https://www.sec.gov/files/company_tickers_exchange.json")
cmap={r[2].upper():r[0] for r in tick['data']}
t=sys.argv[1]; concepts=sys.argv[2].split(','); since=sys.argv[3] if len(sys.argv)>3 else '2025-01-01'
cf=sec_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cmap[t]:010d}.json")
for ns in cf['facts']:
  for c in cf['facts'][ns]:
    if any(c==x or (x.endswith('*') and c.startswith(x[:-1])) for x in concepts):
      for u,arr in cf['facts'][ns][c]['units'].items():
        seen=set()
        for e in arr:
          if e['end']>=since:
            k=(e.get('start'),e['end'],e['val'])
            if k in seen: continue
            seen.add(k)
            print(f"{ns}:{c} [{u}] {e.get('start','')}->{e['end']} {e['val']:,} {e['form']} {e['filed']} fp={e.get('fp')}")
