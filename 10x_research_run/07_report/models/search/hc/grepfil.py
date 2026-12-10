import sys,re
sys.argv_saved=sys.argv[:]; sys.argv=['x']
exec(open('/tmp/claude-0/s/834364320345/scratchpad/search/hc/pr.py').read().split("if __name__")[0])
sym, form, since = sys.argv_saved[1], sys.argv_saved[2], sys.argv_saved[3]
pats = sys.argv_saved[4:]
cik=m[sym]; sub=sec_json(f"https://data.sec.gov/submissions/CIK{cik:010d}.json")
r=sub['filings']['recent']
for i,f in enumerate(r['form']):
    if f==form and r['filingDate'][i]>=since:
        acc=r['accessionNumber'][i].replace('-',''); doc=r['primaryDocument'][i]
        t=strip(sec_text(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{doc}"))
        open(f'{sym}_{form}.txt','w').write(t)
        print(sym, form, r['filingDate'][i], len(t))
        for p in pats:
            for mm in list(re.finditer(p,t))[:3]:
                print('>>',p,':',t[max(0,mm.start()-300):mm.start()+400]); print()
        break
