import sys,re
f,pat=sys.argv[1],sys.argv[2]
w=int(sys.argv[3]) if len(sys.argv)>3 else 400
mx=int(sys.argv[4]) if len(sys.argv)>4 else 8
t=open(f).read().replace('\n',' ')
n=0
last=-10**9
for m in re.finditer(pat,t,flags=re.I):
    if m.start()-last < w: continue
    last=m.start()
    print('>>', t[max(0,m.start()-w):m.end()+w]); print()
    n+=1
    if n>=mx: break
