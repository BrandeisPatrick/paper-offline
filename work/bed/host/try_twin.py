import sys; sys.path.insert(0,'/src/host'); import case,time,json
for a in sys.argv[2:]:
    c=case.Case(case.load_kind(a),sys.argv[1],0)
    try:
        c.prepare(); F=c.twin(); print(json.dumps({k:v for k,v in F.items() if isinstance(v,bool)})); v=c.verdict(F,None,None); print(json.dumps(v)); d=case.diff(c.found,F['after']); print('settings that changed in the twin:',d)
        r={'actions':[],'changed settings':{}}; c.fresh(); F2=c.finish(r); print('second do-nothing run:',json.dumps(c.verdict(F2,r,[]))); c.T('done')
    finally: c.close()
