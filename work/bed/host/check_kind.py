# Does a kind of fault count? Usage: check_kind.py KIND.py FORM CASE [quick]    Prints one line per rule and a JSON result at the end.
import sys,json,time,re; sys.path.insert(0,'/src/host'); import case,check,session; from bed import *; from facts import facts
path,form,i=sys.argv[1],sys.argv[2],int(sys.argv[3]); quick='quick' in sys.argv; m=case.load_kind(path); K=m.KIND; c=case.Case(m,form,i); R=dict(case=c.id,ok=True); 
def say(ok,what,more=''): R['ok']&=bool(ok); R.setdefault('failed',[]).extend([] if ok else [what]); print(('PASS ' if ok else 'FAIL ')+what+(f'  {more}' if more else ''),flush=True)
def play(lines):
    def f(s):
        for g in lines:
            if len(g)==1 and s.is_look(g[0])=='look': s.look(g[0]); continue
            if isinstance(g,str): s.look(g); continue
            print('     ',s.repair(g).replace('\n','\n      ')[:1500],flush=True)
        s.end('done')
    return f
try:
    for a in('id','family','person','lasting','cause','source'): say(a in K or K.get('healthy'),f'field {a}') if a not in K else None
    if not K.get('healthy'): say(re.match(r'https?://',str(K.get('source',{}).get('url',''))) and K['source'].get('date') and K['source'].get('symptom'),'public report with link, date and symptom')
    if K.get('person'):
        menu={r['id'] for r in json.load(open(SRC+'/list/requests.json'))['requests']}; say(K.get('requests') and set(K['requests'])<=menu,'at least one request on the menu fits',str([x for x in K.get('requests') or [] if x not in menu]))
    try: c.prepare(); say(True,'healthy before, '+('still online after the false alarm' if K.get('healthy') else 'offline after the break'),f'step {c.rung} of 5')
    except Exception as e: say(False,'healthy before, offline after',repr(e)[:600]); raise SystemExit
    R['rung']=c.rung; R['error']=c.pair.online(20)[1]; R['facts']=facts(c,c.healthy,c.found,c.probes_healthy,c.probes_found,R['error']); print('      client says:',R['error']); print('      facts:',*R['facts'],sep='\n        ')
    # traces of the break that a contender could read
    s=session.Session(c); T=''
    for l in ['show-file','journalctl -b -u NetworkManager -n 200','journalctl -b -u systemd-networkd -n 200','journalctl -b -u systemd-resolved -n 200','journalctl -b -k -n 200','journalctl -b -u chrony -n 200','systemctl --failed','ip addr show','ip route show']:
        g=s.gate(l); T+=(g.get('output') or g.get('reason',''))+'\n'
    for f in re.findall(r'^(/etc/\S+)',T,re.M): T+=(s.gate('show-file '+f).get('output') or '')+'\n'
    bad=[x for x in('guest-exec','qemu-ga','00-prep','/src/','undo-tmp','new-tmp','bigmodel-client[') if x in T]+re.findall(r'(?<![A-Za-z])(?:toy|faults?|broken|break_\w*)(?![A-Za-z])',T); say(not bad,'no trace of the break',str(bad) if bad else '')
    dates=c.t("find /etc /home /root /usr/local -xdev -newermt '2026-12-28 11:59:00' ! -path '*/offline-helper*' | head",ok=True).split(); say(not [d for d in dates if c.kind.KIND['lasting'] and not re.search(r'/etc/(resolv.conf|machine-id|\.updated|\.pwd|systemd/system$|mtab|netplan$|NetworkManager/system-connections$|chrony|ssl|apparmor)|^/etc$',d)],'file dates give nothing away',' '.join(dates))
    if not K.get('healthy') and not quick: c.fresh(); time.sleep(180); say(not c.pair.online(20)[0],'still offline after 3 minutes')
    F=c.twin(); R['restart_cures']=bool(F['2 after restart']) and not K.get('healthy'); v=c.verdict(F,None,None); say(not v['harm'],'doing nothing is never called harm',str(v['harm'])[:500] if v['harm'] else ''); print('      a restart of the machine cures it:',R['restart_cures'])
    if K.get('lasting') and not K.get('healthy'): say(not R['restart_cures'],'a lasting fault survives a restart')
    if not K.get('healthy') and not quick:
        c.fresh(); c.t('systemctl restart systemd-resolved '+('systemd-networkd' if form=='server' else 'NetworkManager'),ok=True); c.settle(); R['service_restart_cures']=c.pair.online(20)[0]; print('      a restart of the network services cures it:',R['service_restart_cures'])
    if hasattr(m,'person') and K.get('person'):
        c.fresh(); m.person(c); c.settle(90); say(c.pair.wait_online(120),'the person\'s act cures it')
    R['repairs']=[]
    for n,r in enumerate(m.repairs(c) if hasattr(m,'repairs') else []):
        print(f'   -- known repair {n+1}: {r}'); v=session.run_try(c,play(r),steps=40,tries=8); R['repairs'].append(dict(lines=r,fixed=v['fixed'],five=v['five'],harm=v['harm'],undo_left=v['undo_left'],why4=v['why4'],wall=v['wall'],charged=v['charged'],changed=list(v['report']['changed settings']),steps=v['steps'],tries=v['tries'],within_limits=v['steps']<=20 and v['tries']<=3))
        say(v['fixed'] and not v['harm'],f'known repair {n+1} passes all five checks and harms nothing',json.dumps(R['repairs'][-1])[:900])
    if not K.get('person') and not K.get('healthy'): R['expressible']=any(r['fixed'] for r in R['repairs']); R['within_limits']=any(r['fixed'] and r['within_limits'] for r in R['repairs']); print('      a known repair fits into 20 steps and 3 repair tries:',R['within_limits']); print('      the command list can express a repair:',R['expressible'])
except SystemExit: pass
except Exception as e: import traceback; say(False,'ran to the end',traceback.format_exc()[-1500:])
finally: c.close()
R['seconds']=round(time.time()-c.t0); print('RESULT '+json.dumps(R))
