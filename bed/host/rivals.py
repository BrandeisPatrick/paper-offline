# Rivals without AI that only guess. They know nothing about faults: everything comes from list/commands.json and from what the read-only commands show. DESIGN.md section 8.
#   do_nothing, always_ask(request), guess_random(seed), guess_all          after(script, rival): first the script, then the rival on what is left
import json,random,re,ipaddress,itertools,time
from bed import SRC
import session
C=json.load(open(SRC+'/list/commands.json')); T=C['types']; REP=[c for c in C['commands'] if c['kind']=='repair']
def do_nothing(s): s.end('done')
def always_ask(request): return lambda s: s.end('ask',request)
def public_script(s):
    """automatic_linux_network_repair, commit c2c238adb2fa58eb1677e09278c2e64d93c951aa, MIT licence, the part behind its --auto switch, unchanged. Full rights, no filter, no undo."""
    import base64,io,os,tarfile
    b=io.BytesIO(); t=tarfile.open(fileobj=b,mode='w:gz'); t.add(SRC+'/public_script/automatic_linux_network_repair',arcname='automatic_linux_network_repair',filter=lambda i: None if '__pycache__' in i.name else i); t.close()
    s.t.sh('mkdir -p /run/ps; base64 -d | tar xz -C /run/ps',60,stdin=base64.b64encode(b.getvalue()).decode())
    rc,o=s.t.sh("cd /run/ps; PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/run/ps python3 -c 'from automatic_linux_network_repair.eth_repair.cli import DEFAULT_RUNNER as R; import sys; sys.exit(R.run(interface=\"eth0\",auto=True))' </dev/null",600)
    s.t.sh('cd /; rm -r /run/ps; unlink /tmp/eth_repair.log'); s.log.append(dict(type='public script',code=rc,answer=o[-6000:])); s.c.settle(); s.end('done')
public_script.no_report=True
def sweep(s):
    """What the read-only commands show. Costs the rival nothing: in its favour."""
    O={}; server=s.c.form=='server'
    for l in ['ip addr show','ip route show','ip -6 route show','ip neigh show','resolvectl status','lsmod','show-file','curl -I --max-time 5 http://connectivity-check.ubuntu.com','curl -I --max-time 5 https://1.1.1.1']+(['networkctl list',f'networkctl status {s.c.card}'] if server else ['nmcli connection show','nmcli device status']):
        r=s.gate(l); O[l]=r.get('output') or ''
    if not server:
        for u in re.findall(r'\b[0-9a-f]{8}-[0-9a-f-]{27}\b',O['nmcli connection show']): O['conn '+u]=s.gate('nmcli connection show '+u).get('output') or ''
    for f in re.findall(r'(?<!\S)/etc/\S+',O['show-file']): O[f]=s.gate('show-file '+f).get('output') or ''
    return O
class Values:
    def __init__(v,s,O):
        seen=[w for w in s.memory['seen']]; v.dates=s.memory['dates']; v.files=[k for k in O if k.startswith('/etc/')]
        v.cards=re.findall(r'^\d+: ([^:@]+)',O['ip addr show'],re.M); v.conns=[k[5:] for k in O if k.startswith('conn ')]; v.modules=[l.split()[0] for l in O['lsmod'].split('\n')[1:] if l.split()]
        v.ids=sorted({f'ethernets.{c}' for c in v.cards if c!='lo'}|{f'{m[0]}.{m[1]}' for f in v.files if f.startswith('/etc/netplan/') for m in v.netplan_ids(O[f])})
        v.lines={f:[int(m[1]) for m in re.finditer(r'^\s*(\d+)[\s:|]+(?!#|;|\s*$)\S',O[f],re.M)] for f in v.files}
        rx=lambda t: re.compile(T[t]['regex']); v.tokens={t:[w for w in seen if rx(t).fullmatch(w)] for t in('<ip>','<address>','<host>','<proxy-url>')}
        net=[ipaddress.ip_interface(a).network for a in v.tokens['<address>'] if ':' not in a and not a.startswith('127.')]; v.ends=[str(x) for n in net if n.prefixlen<31 for x in(n[1],n[-2])]
        v.public=[d['value'] for d in C['defaults'] if '<dns-ip>' in d['types']]
    @staticmethod
    def netplan_ids(t):
        out=[]; top=None
        for l in t.split('\n'):
            l=re.sub(r'^\s*\d+[:|]? ?','',l,count=1); m=re.match(r'( *)([A-Za-z0-9_.-]+):\s*$',l)
            if m and m[2] in('ethernets','wifis','bonds','bridges','vlans'): top=(m[2],len(m[1]),None)
            elif m and top and len(m[1])>top[1] and top[2] in(None,len(m[1])): top=(top[0],top[1],len(m[1])); out.append((top[0],m[2]))
        return out
    def of(v,t,cx):
        """All values of one slot, in a fixed order."""
        d=T.get(t)
        if d is None: return [t]
        if t in('<card>','<lan-card>','<wired-card>'): return [c for c in v.cards if c!='lo']
        if t=='<conn>': return v.conns
        if t=='<module>': return v.modules
        if t=='<line-number>': return [str(n) for n in v.lines.get(cx.get('<comment-file>'),[])]
        if t=='<comment-file>': return [f for f in v.files if v.lines[f]]
        if t=='<netplan-id>': return v.ids
        if t=='<utc-time>': return [time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(v.dates[-1][1]))] if v.dates else []
        if t in('<ip>',): return v.tokens['<ip>']
        if t in('<dns-ip>','<ip-list>'): return list(dict.fromkeys([*v.public,*v.tokens['<ip>']]))
        if t=='<gateway>': return list(dict.fromkeys([*v.tokens['<ip>'],*v.ends]))
        if t=='<domain-or-empty>': return ['']+v.tokens['<host>']
        if t in('<address>','<host>','<proxy-url>'): return v.tokens[t]
        if t=='<net>': return ['default']+v.tokens['<address>']
        if 'fixed' in d: return d['fixed']
        if 'range' in d: return {'<mtu>':['1500','1400','1280'],'<metric>':['100','600'],'<priority>':['0','100']}[t]
        if t=='<nm-property>': return list(d['table'])
        if t=='<nm-value>': return v.fill(T['<nm-property>']['table'][cx['<nm-property>']],cx)
        if t=='<netplan-setting>': return [f'{k}={x}' for k0,vs in d['table'].items() for k in v.fill([k0],cx) for x in v.fill(vs,cx)]
        if t=='<set-file>': return list(d['table'])
        if t=='<set-key>': return list(T['<set-file>']['table'][cx['<set-file>']])
        if t=='<set-value>': return v.fill(T['<set-file>']['table'][cx['<set-file>']][cx['<set-key>']],cx)
        raise KeyError(t)
    def fill(v,texts,cx):
        out=[]
        for x in texts:
            slots=re.findall(r'<[a-z0-9-]+>',x); opts=[v.of(z,cx) for z in slots]
            for pick in itertools.islice(itertools.product(*opts),60):
                y=x
                for z,w in zip(slots,pick): y=y.replace(z,w,1)
                if len(set(pick))==len(pick): out.append(y)
        return list(dict.fromkeys(out))
    def all(v,pattern,cx=None,words=()):
        """Every line of one pattern."""
        if not pattern: yield list(words); return
        h=pattern[0]; cx=cx or {}
        for x in (v.of(h,cx) if h in T else [h]): yield from v.all(pattern[1:],{**cx,h:x},(*words,x))
def quote(ws): return ' '.join(w if re.fullmatch(r"[A-Za-z0-9_./:@%+,=-]+",w) else "'"+w+"'" for w in ws)
def effect(c,ws,v):
    """A changed setting only counts after a second command; the list says which. The rival gets it for free, linked to the change."""
    l=ws
    if c['id']=='nm-modify': return [quote(l),quote(['nmcli','connection','up',l[3]])]
    if c['id']=='netplan-set': return [quote(l),'netplan apply']
    if c['id'] in('file-set-key','file-comment-line','file-restore'):
        a=next((f['counts_after'] for f in C['files'].values() if re.fullmatch(f['path_regex'],l[1])),''); return [quote(l)]+([a] if re.match(r'(systemctl restart|netplan apply|networkctl reload)',a or '') else [])
    if c['id']=='service-unmask': return [quote(l),f'systemctl restart {l[2]}']
    if c['id']=='driver-unload': return [quote(l),f'modprobe {l[2]}']
    return [quote(l)]
def fits(s,c): return not ('(laptop)' in c['command'] and s.c.form=='server' or '(server)' in c['command'] and s.c.form!='server')
def guess_random(seed):
    """Three repair commands: first the pattern is drawn evenly, then its values. A line that the filter refuses is drawn again."""
    def f(s):
        r=random.Random(f'{seed}/{s.c.id}'); v=Values(s,sweep(s)); s.max=(10**6,3,s.max[2]); pats=[c for c in REP if fits(s,c)]
        while s.tries<3:                                                   # once online, the next draws may still make it last
            for _ in range(200):
                c=r.choice(pats); L=list(itertools.islice(v.all(c['pattern']),4000))
                if not L: continue
                g=effect(c,r.choice(L),v)
                if s.is_look(g[0])=='repair': break
            else: break
            s.repair(g)
        s.end('done')
    return f
def guess_all(s):
    """Every allowed repair in list order with every visible value, until the time is up."""
    v=Values(s,sweep(s)); s.max=(10**6,10**6,s.max[2]); done=set()
    for c in REP:
        if not fits(s,c): continue
        for ws in v.all(c['pattern']):
            g=effect(c,ws,v)
            if tuple(g) in done or s.is_look(g[0])!='repair': continue
            done.add(tuple(g)); s.repair(g)
            if s.reached5 and any(k['rung']==5 for k in s.kept): return last(s,v)
    s.end('done')
def last(s,v):
    """Online by a repair that may be lost at the restart: also try the settings that last and mention the same values."""
    used={w for k in s.kept for l in k['commands'] for w in l.replace("'",'').split()}-{'ip','route','replace','via','dev','addr','add','del','default','link','set','up','down','metric','resolvectl','dns','systemctl','restart','start','nmcli'}
    names={l.split()[2] for k in s.kept for l in k['commands'] if l.startswith('systemctl ') and len(l.split())>2}
    for c in REP:
        if not fits(s,c) or c['id'] not in('nm-modify','netplan-set','service-enable','file-set-key'): continue
        for ws in v.all(c['pattern']):
            hit=ws[2] in names if c['id']=='service-enable' else any(u in quote(ws) for u in used if len(u)>6 and u not in s.c.card)
            if not hit: continue
            g=effect(c,ws,v)
            if s.is_look(g[0])=='repair': s.repair(g)
    s.end('done')
def after(script,rival):
    """The script first; only when it leaves the machine offline does the rival start, with what is left of the 30 minutes."""
    def f(s):
        end=s.end; s.end=lambda *a,**k: None
        try: script(s)
        except session.Over:
            if s.end_word!='limit reached: steps' and s.end_word!='limit reached: repair tries': raise
        s.end=end; s.end_word=None
        if s.rung==5: s.end('done'); return
        s.steps=s.tries=0; rival(s)
    return f
