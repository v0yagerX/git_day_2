import sys,re
t=open(sys.argv[1]).read()
n=int(sys.argv[3]) if len(sys.argv)>3 else 300
mx=int(sys.argv[4]) if len(sys.argv)>4 else 6
for kw in sys.argv[2].split('|'):
    ms=[m.start() for m in re.finditer(kw,t,re.I)]
    print(f'=== {kw}: {len(ms)} hits')
    for s in ms[:mx]:
        print('...',t[max(0,s-80):s+n].replace('\n',' '),'\n')
