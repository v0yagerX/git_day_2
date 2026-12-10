import sys,re
t=open(sys.argv[1]).read(); t=re.sub(r'\s+',' ',t)
kws=sys.argv[2].split('|'); w=int(sys.argv[3]) if len(sys.argv)>3 else 300
seen=[]
for k in kws:
    for m in re.finditer(k,t,re.I):
        s=m.start()
        if any(abs(s-x)<w for x in seen): continue
        seen.append(s); print(f"[{k}] ...{t[max(0,s-w//3):s+w]}...\n")
        if len([x for x in seen])>40: break
