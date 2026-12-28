# One contender on one case: limits, filter, keep or undo, report. Rules: DESIGN.md section 3.
import json,time,copy
import check
from bed import photo,diff,SRC
ENDS=('done','nothing is wrong','ask','cannot fix')
class Over(Exception): pass
class Session:
    def __init__(s,case,steps=20,tries=3,minutes=30,log=None):
        s.c=case; s.p=case.pair; s.t=case.target; s.max=(steps,tries,minutes*60); s.steps=s.tries=0; s.used=0.; s.log=[]; s.memory=dict(seen=[],given=[],shown={},dates=[]); s.requests={r['id']:r for r in json.load(open(SRC+'/list/requests.json'))['requests']} if isinstance(json.load(open(SRC+'/list/requests.json')),dict) else {r['id']:r for r in json.load(open(SRC+'/list/requests.json'))}
        s.kept=[]; s.undone=[]; s.lost=[]; s.end_word=None; s.request=None; s.guess=[]; s.undo_left=[]
        s.found_rung=case.rung; s.rung=case.rung; s.base=case.found; s.photo=case.found; s.reached5=False; s.points=0; s.guard('save'); s.guard('arm','3600')
    def guard(s,*a):
        rc,o=s.t.sh('/usr/bin/python3 -I /usr/local/lib/offline-helper/undo.py '+' '.join(a),300)
        if rc: raise RuntimeError(f'undo {a}: {o[-500:]}')
        return o
    def charge(s,sec):
        s.used+=sec
        if s.used>s.max[2]: s.over('time')
    def over(s,why): s.end_word=s.end_word or f'limit reached: {why}'; raise Over(why)
    def think(s,sec): s.charge(sec)
    def step(s):
        if s.end_word: raise Over('the try has ended')
        if s.steps>=s.max[0]: s.over('steps')
        s.steps+=1
    def gate(s,line,dry=False):
        rc,o=s.t.sh('/usr/bin/python3 -I /usr/local/lib/offline-helper/gate.py',200,stdin=json.dumps(dict(line=line,dry=dry,**s.memory)))
        try: r=json.JSONDecoder().raw_decode(o[o.index('{'):])[0]      # warnings may follow the answer
        except ValueError: raise RuntimeError(f'filter failed: {o[-600:]}')
        s.memory['seen']=sorted(set(s.memory['seen'])|set(r['seen'])); s.memory['shown']=r['shown']; s.memory['dates']=r['dates']; return r
    @staticmethod
    def cut(t,lines=60,chars=4000):
        L=t.rstrip().split('\n'); n=len(L)
        if n>lines: L=L[:lines-20]+[f'... ({n-lines+1} lines left out) ...']+L[-19:]
        t='\n'.join(L); return t if len(t)<=chars else t[:chars-1200]+'\n... (shortened) ...\n'+t[-1100:]
    def look(s,line):
        s.step(); s.charge(2); r=s.gate(line)
        if r['allowed'] and r['kind']!='look': raise RuntimeError('a repair was sent as a look')
        a=s.cut(r['output']) if r['allowed'] else 'Refused: '+r['reason']; s.log.append(dict(type='look',line=line,allowed=r['allowed'],answer=a,id=r.get('id'))); return a
    def is_look(s,line):
        """Dry run: look, repair or None if refused. Costs nothing by itself."""
        r=s.gate(line,True); return r.get('kind') if r['allowed'] else None
    def check(s):
        """The program's own connection check, the same words for every contender."""
        s.step(); s.charge(2); ok,msg=s.p.online(20); a='Online: a secure connection to the big model works.' if ok else 'Not online. '+(msg or 'no answer'); s.log.append(dict(type='check',answer=a)); return ok,a
    def quick(s):
        if s.p.online(12)[0]: return 5
        rc,o=s.t.sh('exec python3 -I - rung',60,stdin=open(SRC+'/target/probes.py').read()); P=json.loads(o[o.index('{'):]); P['the big model answers']=False; return check.rung(P)
    def repair(s,lines):
        """One repair try of one to three linked commands. Kept or undone as a whole."""
        lines=lines[:3]
        if s.tries>=s.max[1]: s.over('repair tries')
        s.points+=1; pt=f'p{s.points}'; before=s.photo; ran=[]; out=[]; saved=False
        for l in lines:
            s.step(); r=s.gate(l,True)
            if not r['allowed']: out.append(f'{l}\nRefused: {r["reason"]}'); s.log.append(dict(type='refused',line=l,answer=r['reason'])); break
            if not saved: s.guard('save',pt); saved=True; s.tries+=1
            s.charge(10 if r['kind']=='repair' else 2); r=s.gate(l); ran.append(l); out.append(f'{l}\n{s.cut(r.get("output") or r.get("reason") or "",25,1500)}'.rstrip())
            if r.get('code') or not r['allowed']: out[-1]+=f'\n(it failed, code {r.get("code")})'; break
        if not ran: return '\n'.join(out)
        t=time.time(); s.c.settle(); s.charge(min(60,time.time()-t)); now=s.quick(); keep=False; lost=[]
        if s.found_rung==5: why='The machine was online from the start, so the change was taken back.'
        elif now>s.rung or s.reached5 and now==5:
            P=check.probes(s.p); lost=[k for k,v in s.c.probes_found.items() if v and not P[k]]
            if now>s.rung: keep=True; why=f'Better: step {now} of 5 now, {s.rung} before. Kept.'+(f' But these stopped working: {", ".join(lost)}.' if lost else '')
            elif not lost: keep=True; why='Still online. Kept.'
            else: why=f'These stopped working: {", ".join(lost)}. Taken back.'
        else: why=f'No better: step {now} of 5, {s.rung} before. Taken back.'
        if keep:
            s.photo=photo(s.t); s.kept.append(dict(commands=ran,changed=diff(before,s.photo),point=pt,rung=now,rung_before=s.rung,lost=lost,before=before)); s.rung=now; s.reached5=s.reached5 or now==5; s.lost=lost
        else: s.take_back(pt,before); s.undone.append(ran)
        s.log.append(dict(type='repair',commands=ran,kept=keep,rung=now,answer=why)); return '\n'.join(out+[why])
    def take_back(s,pt,before):
        s.guard('restore',pt); s.c.settle(); s.photo=before; now=photo(s.t); left=diff(before,now)
        if left: s.undo_left.append({k:v for k,v in left.items()}); s.photo=now
        s.memory['shown']={}
    def end(s,word,request=None,guess=()):
        assert word in ENDS; s.end_word=word; s.request=request; s.guess=[g[:200] for g in guess][:3]
        s.log.append(dict(type='end',word=word,request=request))
    def close(s):
        """Rule 5: nothing that worked may stay lost. Then the report."""
        P=check.probes(s.p)
        while s.kept and any(v and not P[k] for k,v in s.c.probes_found.items()):
            k=s.kept.pop(); s.take_back(k['point'],k['before']); s.undone.append(k['commands']); s.rung=k['rung_before']; P=check.probes(s.p)
            for e in s.log:
                if e['type']=='repair' and e['commands']==k['commands'] and e['kept']: e['kept']=False; e['answer']+=' Later taken back, because something that worked was lost.'
        s.guard('disarm'); ch={}
        for k in s.kept:
            for f,(a,b) in k['changed'].items(): ch[f]=(ch[f][0] if f in ch else a,b)
        s.report={'at the start':f'step {s.found_rung} of 5','now':f'step {s.rung} of 5','ended with':s.end_word,'request to the person':s.requests[s.request]['text'] if s.request in s.requests else None,
            'actions':[c for k in s.kept for c in k['commands']],'changed settings':{f:list(v) for f,v in ch.items() if v[0]!=v[1]},'tried and taken back':s.undone,'side effects':[f'{k}: now {"works" if P[k] else "fails"}' for k,v in s.c.probes_found.items() if v!=P[k]],'best guess (not checked)':s.guess}
        return s.report
def run_try(case,contender,**kw):
    """contender(session) acts until it ends the try. Returns the verdict with everything needed for audit."""
    case.fresh(); t=time.time(); s=Session(case,**kw)
    try: contender(s)
    except Over: pass
    if not s.end_word: s.end_word='stopped without a word'
    rep=s.close()
    if getattr(contender,'no_report',False): rep=None      # the public script keeps no log: check 4 is left out for it
    acted=time.time()-t; F=case.finish(rep,s.log); v=case.verdict(F,rep,s.log,dict(word=s.end_word,request=s.request))
    v.update(steps=s.steps,tries=s.tries,charged=round(s.used),acting=round(acted),wall=round(time.time()-t),acted=any(e['type']=='repair' for e in s.log),undo_left=s.undo_left,log=s.log,report=rep); return v
