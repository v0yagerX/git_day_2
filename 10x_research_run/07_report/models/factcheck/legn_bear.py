import importlib.util,io,contextlib
spec=importlib.util.spec_from_file_location('lm','/tmp/claude-0/s/834364320345/scratchpad/LEGN/judge/model.py')
with contextlib.redirect_stdout(io.StringIO()):
    lm=importlib.util.module_from_spec(spec); spec.loader.exec_module(lm)
P0=17.02
_,rows=lm.run('BEAR',2.70,[.08,.05,.02,-.05,-.05],[.58,.57,.57,.56,.56],[.78,.79,.80,.80,.80],.23,.025,8,verbose=False)
for r in rows:
    yr,nts,rev,ebit,om,ni,fcf,cash,sh=r
    px=(rev*1.0+cash)*1000/sh
    print(yr,'nts',round(nts,2),'rev',round(rev,3),'ebit',round(ebit,3),round(om*100,1),'ni',round(ni,3),'fcf',round(fcf,3),'cash',round(cash,3),'sh',round(sh,1),'px@1xEVS',round(px,2),round(px/P0,2))
_,rows=lm.run('BULL',2.70,[.18,.25,.255,.12,.10],[.60,.62,.63,.64,.64],[.82,.90,.95,1.0,1.03],.21,.02,16,pipe=2.0,verbose=False)
for r in rows:
    yr,nts,rev,ebit,om,ni,fcf,cash,sh=r
    px=(ebit*16+2.0+cash)*1000/sh
    print('bull',yr,'nts',round(nts,2),'rev',round(rev,3),'ebit',round(ebit,3),round(om*100,1),'ni',round(ni,3),'fcf',round(fcf,3),'cash',round(cash,3),'sh',round(sh,1),'ev',round(ebit*16+2,2),'px',round(px,2),round(px/P0,2))
