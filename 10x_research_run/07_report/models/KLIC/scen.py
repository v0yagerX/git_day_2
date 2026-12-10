P0=60.16
def run(rev,opm,mults,shares=54.0,conv=0.90,bb=30.0):
    nc=517.0
    for R,m in zip(rev,opm):
        ebit=R*m; ni=(ebit+0.03*nc)*0.79; nc+=conv*ni-0.82*shares-bb
    out={}
    for k in mults:
        px=(k*ebit+nc)/shares; out[k]=(round(px,1),round(px/P0,2))
    return round(ebit),round(nc),out
print('bear',run([1650,950,900,1050,1200],[0.23,0.04,0.02,0.09,0.14],[7,10,12]))
print('base',run([1690,1350,1250,1500,1750],[0.24,0.16,0.13,0.19,0.22],[7,10,12]))
print('bull',run([1800,1700,2100,2500,3000],[0.26,0.24,0.27,0.29,0.30],[12,15,18]))
w={'bear':(0.40,0.77),'base':(0.58,1.57),'bull':(0.02,5.2)}
print('pw', sum(a*b for a,b in w.values()))
# restate bull/bear multiples at P0
for lab,px in [('bull base',146.55),('bull bear',61.54),('bull bull',558.24),('bear corr base',92.7),('bear corr bear',45.9),('bear corr bull 15x',285.8),('bear corr bull 18x',335.5)]:
    print(lab, round(px/P0,2))
print('5x/10x',5*P0,10*P0,'5x vs 52w high', round(5*P0/135.80,2))
print('Haoseng AR', 0.326*425.164, 'Huatian AR',0.222*425.164)
print('FCF/NI FY21-26', 933.6/971.7, 'FCF/Rev', 933.6/(1517.66+1503.62+742.49+706.23+654.08+1182.94))
