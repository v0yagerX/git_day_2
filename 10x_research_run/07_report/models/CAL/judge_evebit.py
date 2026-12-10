import json,datetime as dt
import yfinance as yf, pandas as pd
cf=json.load(open('judge_cf.json'))
def raw(tag,ns='us-gaap'):
    f=cf['facts'][ns].get(tag); out=[]
    for u,arr in f['units'].items():
        for x in arr: out.append(x)
    return out
D=lambda s:dt.date.fromisoformat(s)
# quarterly operating income
oi=raw('OperatingIncomeLoss')
q={};fy={};ytd9={}
for x in oi:
    if not x.get('start'): continue
    d=(D(x['end'])-D(x['start'])).days
    if 80<=d<=100: q[x['end']]=x['val']
    elif 350<=d<=380: fy[x['end']]=x['val']
    elif 260<=d<=280: ytd9[x['end']]=(x['start'],x['val'])
# derive Q4 = FY - 9M with same start
for e,v in fy.items():
    if e in q: continue
    st=[x for x in oi if x['end']==e and x.get('start') and 350<=(D(x['end'])-D(x['start'])).days<=380][0]['start']
    nine=[val for (en,(s,val)) in ytd9.items() if s==st]
    if nine: q[e]=v-nine[0]
qs=sorted(q.items())
loc={x['end']:x['val'] for x in raw('LinesOfCreditCurrent')}
ltd={x['end']:x['val'] for x in raw('LongTermDebt')}
cash={x['end']:x['val'] for x in raw('CashAndCashEquivalentsAtCarryingValue')}
dil={}
for x in raw('WeightedAverageNumberOfDilutedSharesOutstanding'):
    if x.get('start') and 80<=(D(x['end'])-D(x['start'])).days<=100:
        v=x['val']; dil[x['end']]= v*1000 if v<1e6 else v
for x in raw('WeightedAverageNumberOfDilutedSharesOutstanding'):
    if x.get('start') and 350<=(D(x['end'])-D(x['start'])).days<=380 and x['end'] not in dil:
        v=x['val']; dil[x['end']]= v*1000 if v<1e6 else v
h=yf.Ticker('CAL').history(start='2017-01-01',end='2026-12-10',auto_adjust=False)
h.index=h.index.tz_localize(None)
rows=[]
for i in range(3,len(qs)):
    e=qs[i][0]
    if e<'2018-01-01': continue
    ttm=sum(v for _,v in qs[i-3:i+1])
    # check contiguity
    px=h['Close'][:pd.Timestamp(e)].iloc[-1]
    sh=dil.get(e)
    debt=loc.get(e,0)+ltd.get(e,0)
    if sh is None or e not in cash: continue
    ev=px*sh+debt-cash[e]
    rows.append((e,round(px,2),round(sh/1e6,2),round(debt/1e6,1),round(ttm/1e6,1),round(ev/1e6,0),round(ev/ttm,2) if ttm>0 else None))
for r in rows: print(r)
json.dump(rows,open('judge_evebit_out.json','w'))
print('ATH close',h['Close'].max(),h['Close'].idxmax(),'ATH high',h['High'].max(),h['High'].idxmax())
