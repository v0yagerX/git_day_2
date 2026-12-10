import json, datetime as dt, sys
cf=json.load(open('/tmp/claude-0/s/834364320345/scratchpad/GCO/bear/companyfacts.json'))
g=cf['facts']['us-gaap']
def d(s): return dt.date.fromisoformat(s)
def series(tag, unit='USD'):
    if tag not in g: return {}
    v=g[tag]['units'].get(unit,[])
    return v
def inst(tag):
    out={}
    for x in series(tag):
        out[x['end']]=(x['val'],x['accn'],x['form'])
    return dict(sorted(out.items()))
def dur(tag, unit='USD'):
    # map (start,end)->val ; latest filed wins
    out={}
    for x in sorted(series(tag,unit), key=lambda x:x['filed']):
        if 'start' not in x: continue
        out[(x['start'],x['end'])]=(x['val'],x['accn'])
    return out
def quarters(tag, unit='USD'):
    dd=dur(tag,unit)
    q={}
    for (s,e),(v,a) in dd.items():
        days=(d(e)-d(s)).days
        if 85<=days<=98: q[e]=v
    # derive Q4 from annual minus 9M
    for (s,e),(v,a) in dd.items():
        days=(d(e)-d(s)).days
        if 360<=days<=372 and e not in q:
            # find 9M with same start
            for (s2,e2),(v2,a2) in dd.items():
                if s2==s and 266<=(d(e2)-d(s2)).days<=280:
                    q[e]=v-v2
    return dict(sorted(q.items()))
def annual(tag, unit='USD'):
    dd=dur(tag,unit); out={}
    for (s,e),(v,a) in dd.items():
        if 360<=(d(e)-d(s)).days<=372: out[e]=v
    return dict(sorted(out.items()))
