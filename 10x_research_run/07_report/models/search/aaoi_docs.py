import sys, re, html
sys.path.insert(0, '/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_text
base='https://www.sec.gov/Archives/edgar/data/1158114/'
docs={'10q':'000143774926035282/aaoi20260930_10q.htm','ex991_q3':None,'8k_1105':'000168316826008351/aaoi_8k.htm','8k_1104':'000168316826008310/aaoi_8k.htm','8k_1112':'000168316826008616/aaoi_8k.htm','8k_1117':'000110465926129055/tm2629531d2_8k.htm','424b5_1117':'000110465926129051/tm2629531-1_424b5.htm'}
def clean(t):
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t)
    t=re.sub(r'(?s)<[^>]+>',' ',t); t=html.unescape(t)
    t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t
for k,p in docs.items():
    if not p: continue
    t=sec_text(base+p)
    if t is None: print('fail',k); continue
    open(f'/tmp/claude-0/s/834364320345/scratchpad/search/aaoi_{k}.txt','w').write(clean(t))
    print(k, len(t))
# index of 8-K 1105 to find ex 99.1
idx=sec_text(base+'000168316826008351/')
print(re.findall(r'href="([^"]+\.htm)"', idx or '')[:20])
