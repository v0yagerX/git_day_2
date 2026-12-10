import sys, json
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json
def efts(q=None, forms=None, start='2024-12-01', end='2026-12-09', maxn=1000):
    out=[]; frm=0
    while True:
        url='https://efts.sec.gov/LATEST/search-index?'
        parts=[]
        if q: parts.append('q='+q)
        if forms: parts.append('forms='+forms)
        parts.append(f'dateRange=custom&startdt={start}&enddt={end}&from={frm}')
        r=sec_json(url+'&'.join(parts))
        if not r: break
        hits=r['hits']['hits']
        out+=hits
        tot=r['hits']['total']['value']
        frm+=len(hits)
        if not hits or frm>=tot or frm>=maxn: break
    return out, (r['hits']['total'] if r else None)
if __name__=='__main__':
    forms=sys.argv[1]; q=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None
    start=sys.argv[3] if len(sys.argv)>3 else '2024-12-01'
    hits,tot=efts(q,forms,start)
    seen={}
    for h in hits:
        s=h['_source']
        key=s['display_names'][0]
        if key not in seen: seen[key]=(s['file_date'],s['form'],s.get('sics'),s.get('biz_locations'))
    print('total',tot,'unique',len(seen))
    for k,v in sorted(seen.items(), key=lambda x:x[1][0]): print(v[0],v[1],k,v[2],v[3])
