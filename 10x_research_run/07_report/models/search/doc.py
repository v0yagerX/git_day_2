import sys, re, html, os, hashlib
sys.path.insert(0,'/home/user/git_day_2/10x_research_run/01_screen')
from common import sec_text
url=sys.argv[1]; pats=sys.argv[2].split(';;'); width=int(sys.argv[3]) if len(sys.argv)>3 else 300; maxhits=int(sys.argv[4]) if len(sys.argv)>4 else 4
cp='/tmp/claude-0/s/834364320345/scratchpad/search/docs/'+hashlib.md5(url.encode()).hexdigest()+'.txt'
os.makedirs(os.path.dirname(cp),exist_ok=True)
if os.path.exists(cp): t=open(cp).read()
else:
    raw=sec_text(url) or ''
    t=re.sub(r'<[^>]+>',' ',raw); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    open(cp,'w').write(t)
print('LEN',len(t))
for p in pats:
    hits=[m.start() for m in re.finditer(p,t,flags=re.I)]
    print(f'### {p}: {len(hits)} hits')
    last=-10**9; n=0
    for h in hits:
        if h-last<width: continue
        print('  ...'+t[max(0,h-width//3):h+width]+'...')
        last=h; n+=1
        if n>=maxhits: break
