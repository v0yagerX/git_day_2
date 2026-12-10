import sys, re, json, html
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_json, sec_text
tk = sec_json('https://www.sec.gov/files/company_tickers_exchange.json', cache_name='tickers_exchange')
f = tk['fields']; T = {r[2]: dict(zip(f, r)) for r in tk['data']}
def filings(tick, forms=None, n=20):
    cik = T[tick]['cik']
    sub = sec_json(f'https://data.sec.gov/submissions/CIK{cik:010d}.json', cache_name=f'sub_{cik}', max_age_h=24)
    rec = sub['filings']['recent']
    out = []
    for i in range(len(rec['form'])):
        if forms and rec['form'][i] not in forms: continue
        out.append((rec['form'][i], rec['filingDate'][i], rec['accessionNumber'][i], rec['primaryDocument'][i], rec.get('items',[''])[i] if rec.get('items') else ''))
        if len(out) >= n: break
    return cik, out
def text_of(url):
    t = sec_text(url) or ''
    t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    t = html.unescape(t)
    return re.sub(r'\s+', ' ', t)
def exhibits(cik, acc):
    idx = sec_json(f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/index.json')
    return [it['name'] for it in (idx or {}).get('directory', {}).get('item', [])]
if __name__ == '__main__':
    tick = sys.argv[1]; mode = sys.argv[2]
    if mode == 'list':
        forms = sys.argv[3].split(',') if len(sys.argv) > 3 else None
        cik, fl = filings(tick, forms, 30)
        for x in fl: print(x)
    elif mode == 'ex':
        acc = sys.argv[3]; cik = T[tick]['cik']
        print(exhibits(cik, acc))
    elif mode == 'get':
        acc = sys.argv[3]; name = sys.argv[4]; cik = T[tick]['cik']
        t = text_of(f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{name}')
        a = int(sys.argv[5]) if len(sys.argv) > 5 else 0; b = int(sys.argv[6]) if len(sys.argv) > 6 else 6000
        print(t[a:b])
    elif mode == 'grep':
        acc = sys.argv[3]; name = sys.argv[4]; cik = T[tick]['cik']; pat = sys.argv[5]
        t = text_of(f'https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace("-","")}/{name}')
        for m in re.finditer(pat, t, flags=re.I):
            print('...', t[max(0,m.start()-400):m.end()+600], '\n')
