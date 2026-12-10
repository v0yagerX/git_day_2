import importlib.util
spec=importlib.util.spec_from_file_location('m','/tmp/claude-0/s/834364320345/scratchpad/TWI/model.py')
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
print('base',m.run())
print('bull inputs',m.run(rev=[1470,1550,1600,1650,1700],mg=[.05,.065,.075,.08,.08]))
# scale path margin so FY31 margin = x, with FY29/FY30 lifted proportionally like the bull-input path
for x in [0.075,0.078,0.080,0.082,0.085,0.088]:
    mg=[.045,.055,.060+(x-.065)*0.75,x,x]
    print(x, m.run(mg=mg))
# static: FY31 margin only (path unchanged)
for x in [0.080,0.085,0.088]:
    print('static',x, m.run(mg=[.045,.055,.060,.065,x]))
