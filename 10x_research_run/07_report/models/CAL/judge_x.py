import json,sys
cf=json.load(open('judge_cf.json'))
def ser(tag,ns='us-gaap',unit=None,form=None,fp=None,dur=None):
    f=cf['facts'][ns].get(tag)
    if not f: return []
    out={}
    for u,arr in f['units'].items():
        if unit and u!=unit: continue
        for x in arr:
            if form and not x['form'].startswith(form): continue
            if fp and x.get('fp')!=fp: continue
            key=(x.get('start'),x['end'])
            if dur is not None and x.get('start'):
                import datetime
                d=(datetime.date.fromisoformat(x['end'])-datetime.date.fromisoformat(x['start'])).days
                if not (dur[0]<=d<=dur[1]): continue
            out[key]=(x['val'],x['accn'],x['form'],x.get('filed'))
    return sorted(out.items(),key=lambda k:k[0][1])
cmd=sys.argv[1]
if cmd=='cover':
    for k,v in ser('EntityCommonStockSharesOutstanding','dei')[-12:]: print(k,v)
elif cmd=='annual':
    for tag in ['SalesRevenueNet','SalesRevenueGoodsNet','Revenues','RevenueFromContractWithCustomerIncludingAssessedTax','OperatingIncomeLoss']:
        for k,v in ser(tag,dur=(350,380)): 
            if v[2].startswith('10-K'): print(tag,k,v[0])
else:
    for tag in sys.argv[1:]:
        for k,v in ser(tag)[-14:]: print(tag,k,v)
