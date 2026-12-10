import json, sys
d=json.load(open('companyfacts.json'))
g=d['facts']['us-gaap']
def series(tag, form_filter=None, dur=None, unit='USD'):
    if tag not in g: return []
    u=g[tag]['units']
    unit = unit if unit in u else list(u)[0]
    out={}
    for x in u[unit]:
        key=(x.get('start'),x['end'])
        if dur=='inst' and 'start' in x: continue
        if dur and dur!='inst' and 'start' in x:
            from datetime import date
            s=date.fromisoformat(x['start']); e=date.fromisoformat(x['end'])
            days=(e-s).days
            if dur=='Q' and not (80<=days<=100): continue
            if dur=='Y' and not (350<=days<=380): continue
            if dur=='9M' and not (260<=days<=280): continue
        out[key]=(x['val'], x.get('form'), x.get('fy'), x.get('fp'), x.get('accn'), x.get('filed'))
    return sorted(out.items(), key=lambda kv: kv[0][1])
if __name__=='__main__':
    tag=sys.argv[1]; dur=sys.argv[2] if len(sys.argv)>2 else None
    n=int(sys.argv[3]) if len(sys.argv)>3 else 14
    for k,v in series(tag,dur=dur)[-n:]:
        print(k, v[0], v[1], v[3], v[5])
