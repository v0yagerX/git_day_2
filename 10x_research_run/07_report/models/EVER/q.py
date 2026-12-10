import json,sys
d=json.load(open('cf.json'))['facts']['us-gaap']
def show(tag, since='2022-10-01', forms=None, dur=None):
    if tag not in d: print(tag,'MISSING'); return
    for u,arr in d[tag]['units'].items():
        seen=set()
        rows=[]
        for x in arr:
            if x['end']<since: continue
            key=(x.get('start'),x['end'])
            if key in seen: continue
            seen.add(key)
            rows.append((x.get('start'),x['end'],x['val'],x['form'],x.get('fp'),x['accn']))
        rows.sort(key=lambda r:(r[1],r[0] or ''))
        print('==',tag,u)
        for r in rows: print(r)
for t in sys.argv[1:]: show(t)
