import sys, re, xml.etree.ElementTree as ET
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json, sec_text
def f4(cik, since='2026-06-09', codes=('P',)):
    js=sec_json(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json")
    r=js['filings']['recent']; out=[]
    for i in range(len(r['form'])):
        if r['form'][i] not in ('4','4/A') or r['filingDate'][i]<since: continue
        acc=r['accessionNumber'][i]; doc=r['primaryDocument'][i]
        raw=doc.split('/')[-1]
        x=sec_text(f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/{raw}")
        if not x: continue
        try: root=ET.fromstring(x.strip())
        except Exception: continue
        owner=root.findtext('.//reportingOwner/reportingOwnerId/rptOwnerName')
        rel=root.find('.//reportingOwner/reportingOwnerRelationship')
        title=(rel.findtext('officerTitle') or '') if rel is not None else ''
        isdir=(rel.findtext('isDirector') or '') if rel is not None else ''
        for t in root.findall('.//nonDerivativeTable/nonDerivativeTransaction'):
            code=t.findtext('transactionCoding/transactionCode')
            if code not in codes: continue
            d=t.findtext('transactionDate/value'); sh=float(t.findtext('transactionAmounts/transactionShares/value') or 0)
            px=t.findtext('transactionAmounts/transactionPricePerShare/value'); px=float(px) if px else None
            after=t.findtext('postTransactionAmounts/sharesOwnedFollowingTransaction/value')
            out.append((r['filingDate'][i],acc,owner,title or ('Director' if isdir in('1','true') else ''),d,code,sh,px,round(sh*(px or 0)),after))
    return out
if __name__=='__main__':
    cik=sys.argv[1]; since=sys.argv[2] if len(sys.argv)>2 else '2026-06-09'
    tot=0
    for o in f4(cik,since):
        print(o); tot+=o[8]
    print('TOTAL P value',tot)
