import json, sys, datetime as dt
d=json.load(open('/tmp/claude-0/s/834364320345/scratchpad/EVER/companyfacts.json'))
F=d['facts']
def units(concept, ns='us-gaap'):
    c=F.get(ns,{}).get(concept)
    if not c: return []
    u=list(c['units'].values())[0]
    return u
def inst(concept, ns='us-gaap', since='2022-01-01'):
    out={}
    for x in units(concept,ns):
        if 'start' in x: continue
        if x['end']<since: continue
        out[x['end']]=(x['val'],x['form'],x['accn'],x.get('filed'))
    return dict(sorted(out.items()))
def dur(concept, ns='us-gaap', since='2022-01-01', months=3):
    out={}
    for x in units(concept,ns):
        if 'start' not in x: continue
        s=dt.date.fromisoformat(x['start']); e=dt.date.fromisoformat(x['end'])
        m=round((e-s).days/30.44)
        if x['end']<since: continue
        out.setdefault((m,x['end']),(x['val'],x['form'],x['accn'],x.get('filed')))
    return out
def q(concept, ns='us-gaap', since='2022-01-01'):
    """quarterly values, deriving Q4 = FY - 9M"""
    D=dur(concept,ns,since)
    res={}
    for (m,e),v in D.items():
        if m==3: res[e]=v[0]
    for (m,e),v in D.items():
        if m==12 and e not in res:
            # find 9M ending ~3 months before
            ed=dt.date.fromisoformat(e)
            for (m2,e2),v2 in D.items():
                if m2==9 and 80<(ed-dt.date.fromisoformat(e2)).days<100:
                    res[e]=v[0]-v2[0]
    return dict(sorted(res.items()))
if __name__=='__main__':
    mode=sys.argv[1]
    for c in sys.argv[2:]:
        if mode=='i': r=inst(c)
        elif mode=='q': r=q(c)
        else: r={f'{k[0]}m {k[1]}':v[0] for k,v in sorted(dur(c).items(), key=lambda z:z[0][1]) if k[0]==12}
        print(c)
        for k,v in r.items(): print('  ',k, v if not isinstance(v,tuple) else v[0], '' if not isinstance(v,tuple) else v[1])
