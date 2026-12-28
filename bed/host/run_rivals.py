# Runs contenders without AI on one case. Usage: run_rivals.py KIND.py FORM CASE NAME...
# NAME: nothing, public, script, script+random:SEED, script+all, random:SEED, all, script-try2 (any contender twice: add @2)
# The script comes from /contender/script.py (function run(s)). One JSON line per try, after the word TRY.
import sys,json,time,importlib.util,traceback; sys.path.insert(0,'/src/host'); import case,session,rivals
path,form,i=sys.argv[1],sys.argv[2],int(sys.argv[3]); names=sys.argv[4:]
def script():
    sp=importlib.util.spec_from_file_location('contender','/contender/script.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
def make(n):
    if n=='nothing': return rivals.do_nothing,{}
    if n=='public': return rivals.public_script,{}
    if n=='all': return rivals.guess_all,dict(steps=10**6,tries=10**6)
    if n.startswith('random:'): return rivals.guess_random(n[7:]),dict(steps=10**6,tries=3)
    m=script(); lim=dict(steps=getattr(m,'STEPS',200),tries=getattr(m,'TRIES',12))
    if n=='script': return m.run,lim
    if n=='script+all': return rivals.after(m.run,rivals.guess_all),lim
    if n.startswith('script+random:'): return rivals.after(m.run,rivals.guess_random(n[14:])),lim
    raise SystemExit('unknown rival '+n)
c=case.Case(case.load_kind(path),form,i); c.prepare(); F=c.twin(); print('TWIN '+json.dumps(dict(case=c.id,rung=c.rung,online=F['1 now'],after_restart=F['2 after restart'])),flush=True)
for n in names:
    n,_,k=n.partition('@')
    for t in range(int(k or 1)):
        try: con,lim=make(n); v=session.run_try(c,con,**lim); v['rival']=n; v['try']=t; print('TRY '+json.dumps(v),flush=True); print('  ',n,'fixed' if v['fixed'] else 'not fixed','HARM '+str(v['harm'])[:300] if v['harm'] else '',v['end'],f"{v['steps']} steps, {v['tries']} repairs, {v['charged']} s counted, {v['wall']} s real",flush=True)
        except Exception: print('VOID',n,traceback.format_exc()[-1500:],flush=True)
c.close()
