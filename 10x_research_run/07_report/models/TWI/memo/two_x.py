import importlib.util,sys
spec=importlib.util.spec_from_file_location('y3','/tmp/claude-0/s/834364320345/scratchpad/TWI/memo/y3.py')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    y=importlib.util.module_from_spec(spec); spec.loader.exec_module(y)
P0=4.54; T=2*P0
for name in ('base','bear','bull'):
    kw=dict(y.base_defaults); kw.update(y.sc[name])
    for r in y.path(**kw):
        need=(T*r['sh']+r['nd']+7.2)/r['ebitda']
        print(name, r['fy'], 'EBITDA',r['ebitda'],'ND',r['nd'],'sh',r['sh'],'EV/EBITDA for 2x =',round(need,2))
print('2x price',T,'5x',5*P0,'10x',10*P0)
