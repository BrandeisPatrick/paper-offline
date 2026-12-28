#!/usr/bin/python3
"""Saves the found state of this machine's connection and puts it back. This is the undo that would ship: ordinary files, no emulator tricks.
undo.py save [POINT] | restore [POINT] | arm SECONDS [POINT] | disarm     Works from /var/lib/offline-helper, or from memory if the disk is full or read-only.
"As found", not "factory settings": a broken setting is put back broken."""
import os,sys,json,subprocess,tarfile,io,time,re,stat,shutil
PLACES=['/var/lib/offline-helper','/run/offline-helper']
POINT='found'
TREES=['/etc','/usr/local/share/ca-certificates','/var/lib/NetworkManager/NetworkManager.state','/var/lib/systemd/rfkill']
SKIP=re.compile(r'^/etc/(machine-id|\.pwd\.lock|ld\.so\.cache|shadow|gshadow|passwd|group|sudoers|ufw/)')     # never rewritten by undo; the filter can't change them either
DOT=['.curlrc','.wgetrc','.profile','.bashrc','.bash_profile','.pam_environment']
def run(*c,t=60):
    try: r=subprocess.run(c,capture_output=True,text=True,timeout=t); return r.returncode,r.stdout
    except (subprocess.TimeoutExpired,OSError): return 124,''
def js(*c):
    try: return json.loads(run(*c)[1] or '[]')
    except ValueError: return []
def files():
    for t in TREES+[os.path.join(h,d) for h in ['/root']+[e.path for e in os.scandir('/home')] for d in DOT]:
        if os.path.isdir(t):
            for r,ds,fs in os.walk(t):
                for n in fs+[d for d in ds if os.path.islink(os.path.join(r,d))]:
                    p=os.path.join(r,n)
                    if not SKIP.match(p): yield p
        elif os.path.lexists(t): yield t
def look(p):
    s=os.lstat(p)
    if stat.S_ISLNK(s.st_mode): return ('l',os.readlink(p),0,s.st_uid,s.st_gid,0)
    if not stat.S_ISREG(s.st_mode): return None
    return ('f',open(p,'rb').read(),stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)
def per_link(kind): return dict(re.findall(r'^Link \d+ \((\S+)\):[ \t]*(.*)$',run('resolvectl',kind,'--no-pager')[1],re.M))
def links(): return {l['ifname']:dict(up='UP' in l['flags'],mtu=l['mtu'],mac=l.get('address'),master=l.get('master'),
    addr=sorted(f"{a['local']}/{a['prefixlen']}" for a in l['addr_info'] if a.get('scope')=='global' and not a.get('temporary'))) for l in js('ip','-j','-d','addr')}
clean=lambda t: sorted(re.sub(r'\s+',' ',re.sub(r' (expires \S+|linkdown|dead|pref medium|error -?\d+)','',l)).strip() for l in t.splitlines() if l.strip() and not re.match(r'(broadcast|local|multicast|anycast|fe80|ff00)',l))
def routes(v): return clean(run('ip',v,'route','show','table','all')[1])
def rules(v): return sorted(l.replace('\t',' ').strip() for l in run('ip',v,'rule')[1].splitlines())
def resolve(): return {k:per_link(k) for k in('dns','domain','default-route','dnsovertls','dnssec','llmnr','mdns')}
def services(): return {a[0]:a[2] for a in (l.split(None,4) for l in run('systemctl','list-units','--all','--plain','--no-legend','--no-pager','--type=service')[1].splitlines()) if len(a)>3}
def nm(up):
    if not up: return {}
    o=dict(networking=run('nmcli','networking')[1].strip(),wifi=run('nmcli','radio','wifi')[1].strip(),dev={}); d=None
    for l in run('nmcli','-t','-e','no','-f','GENERAL.DEVICE,GENERAL.STATE,GENERAL.AUTOCONNECT,GENERAL.NM-MANAGED,GENERAL.CON-UUID','dev','show')[1].splitlines():
        k,_,v=l.partition(':')
        if k=='GENERAL.DEVICE': d=o['dev'].setdefault(v,dict(state='',auto='',managed='',uuid=''))
        elif d is not None: f=dict([('GENERAL.STATE','state'),('GENERAL.AUTOCONNECT','auto'),('GENERAL.NM-MANAGED','managed'),('GENERAL.CON-UUID','uuid')]).get(k); d[f]=v.split(' ')[0] if f else ''
    return o
def cardctl():
    """Kernel settings per card; NetworkManager and networkd change some of them when a connection starts."""
    S={}
    for v in('ipv4','ipv6'):
        for c in os.listdir(f'/proc/sys/net/{v}/conf'):
            for f in('disable_ipv6','accept_ra','autoconf','addr_gen_mode','use_tempaddr','rp_filter','forwarding','mtu','arp_ignore','arp_announce','accept_redirects'):
                p=f'/proc/sys/net/{v}/conf/{c}/{f}'
                try: S[p]=open(p).read()
                except OSError: pass
    return S
def radio(): return {d:open(f'/sys/class/rfkill/{d}/soft').read().strip() for d in (os.listdir('/sys/class/rfkill') if os.path.isdir('/sys/class/rfkill') else [])}
def port():
    o={}
    for c in os.listdir('/sys/class/net'):
        m=re.search(r'Auto-negotiation: (\w+)',run('ethtool',c)[1]) if os.path.exists(f'/sys/class/net/{c}/device') else None
        if m: o[c]=m[1]
    return o
modules=lambda: [l.split()[0] for l in open('/proc/modules')]
def live():
    s=services(); return dict(links=links(),routes={v:routes(v) for v in('-4','-6')},rules={v:rules(v) for v in('-4','-6')},resolve=resolve(),services=s,radio=radio(),nm=nm(s.get('NetworkManager.service')=='active'),cardctl=cardctl(),port=port(),modules=modules(),clock=[time.time(),time.clock_gettime(time.CLOCK_BOOTTIME)])
def save():
    b=io.BytesIO(); t=tarfile.open(fileobj=b,mode='w')
    for p in files():
        try: t.add(p,recursive=False)
        except OSError: pass
    t.close(); L=json.dumps(live()).encode()
    for d in [f'{x}/{POINT}' for x in PLACES]:
        try:
            os.makedirs(d,mode=0o700,exist_ok=True)
            for n,x in(('files.tar',b.getvalue()),('live.json',L)):
                with open(f'{d}/{n}.new','wb') as f: f.write(x); f.flush(); os.fsync(f.fileno())
                os.replace(f'{d}/{n}.new',f'{d}/{n}')
            print('saved in',d); return
        except OSError as e:
            for n in('files.tar.new','live.json.new'):
                try: os.unlink(f'{d}/{n}')
                except OSError: pass
            err=e
    sys.exit(f'could not save: {err}')
def stop_running():
    """A repair that is still running would go on writing after the undo: stop the filter and everything it started."""
    par={}; cmd={}
    for d in os.listdir('/proc'):
        if d.isdigit():
            try: par[int(d)]=int(open(f'/proc/{d}/stat').read().rsplit(')',1)[1].split()[1]); cmd[int(d)]=open(f'/proc/{d}/cmdline').read()
            except (OSError,IndexError): pass
    mine=set()
    p=os.getpid()
    while p in par and p>1: mine.add(p); p=par[p]
    kill={p for p,c in cmd.items() if 'offline-helper/gate.py' in c and p not in mine}; n=-1
    while n!=len(kill): n=len(kill); kill|={p for p,q in par.items() if q in kill and p not in mine}
    for p in kill:
        try: os.kill(p,9)
        except OSError: pass
def restore():
    stop_running()
    d=next(d for d in (f'{x}/{POINT}' for x in PLACES) if os.path.exists(d+'/live.json')); L0=json.load(open(d+'/live.json')); t=tarfile.open(d+'/files.tar'); changed=set(); want={}
    for m in t.getmembers():
        p='/'+m.name; want[p]=('l',m.linkname,0,m.uid,m.gid) if m.issym() else ('f',t.extractfile(m).read(),stat.S_IMODE(m.mode),m.uid,m.gid) if m.isfile() or m.islnk() else None
        if want[p] is None: continue
        try: now=look(p)
        except OSError: now=None
        if now and now[:5]==want[p]: continue
        changed.add(p); os.makedirs(os.path.dirname(p),exist_ok=True); tmp=p+'.undo-tmp'
        if os.path.lexists(tmp): os.unlink(tmp)
        if m.issym(): os.symlink(m.linkname,tmp)
        else:
            with open(tmp,'wb') as f: f.write(want[p][1])
            os.chmod(tmp,want[p][2]); os.utime(tmp,(m.mtime,m.mtime))
        os.lchown(tmp,m.uid,m.gid); os.replace(tmp,p)
    for p in list(files()):
        if p not in want: changed.add(p); os.unlink(p)
    hit=lambda *a: any(c.startswith(a) for c in changed)
    if hit('/etc/systemd/','/etc/netplan/'): run('systemctl','daemon-reload')
    have=modules()
    for m in have:
        if m not in L0['modules']: run('modprobe','-r',m)
    for m in L0['modules']:
        if m not in have: run('modprobe',m)
    have=radio()
    for r,v in L0['radio'].items():
        if have.get(r)!=v:
            try: open(f'/sys/class/rfkill/{r}/soft','w').write(v)
            except OSError: pass
    a0,a1=L0['clock']; right=a0+time.clock_gettime(time.CLOCK_BOOTTIME)-a1; stepped=abs(time.time()-right)>3
    if stepped: time.clock_settime(time.CLOCK_REALTIME,right)
    own={'systemd-resolved.service':('/etc/systemd/resolved','/etc/resolv.conf'),'chrony.service':('/etc/chrony/',),'systemd-networkd.service':('/etc/netplan/','/etc/systemd/network'),'NetworkManager.service':('/etc/NetworkManager/NetworkManager.conf','/etc/NetworkManager/conf.d/','/var/lib/NetworkManager/')}
    if hit('/etc/netplan/'): run('netplan','generate')
    mine=lambda u: u.startswith(('user','session','systemd-hostnamed','systemd-timedated','systemd-localed','NetworkManager-dispatcher','offline-helper','run-'))
    def put_services(again=False):
        have=services()
        for u,v in L0['services'].items():
            n=have.get(u,'inactive')
            if mine(u): continue
            if v=='active' and n!='active': run('systemctl','reset-failed',u); run('systemctl','start',u)
            elif v!='active' and n=='active': run('systemctl','stop',u)
            elif v=='active' and not again and u in own and hit(*own[u]): run('systemctl','restart',u)
        for u,v in have.items():
            if v=='active' and u not in L0['services'] and not mine(u) and not u.startswith('systemd-'): run('systemctl','stop',u)
    put_services()
    if L0['nm']:
        if hit('/etc/NetworkManager/','/etc/netplan/'): run('nmcli','connection','reload')
        n=nm(True)
        if n['networking']!=L0['nm']['networking']: run('nmcli','networking',dict(enabled='on',disabled='off').get(L0['nm']['networking'],'on')); n=None
        if n is None or n['wifi']!=L0['nm']['wifi']: run('nmcli','radio','wifi',dict(enabled='on',disabled='off').get(L0['nm']['wifi'],'on')); n=None
        if n is None: time.sleep(2); n=nm(True)
        old=[w[1] for p,w in want.items() if p in changed and w and isinstance(w[1],bytes)]
        for i,v in L0['nm']['dev'].items():
            c=n['dev'].get(i)
            if i=='lo' or not c: continue
            if c['managed']!=v['managed']: run('nmcli','dev','set',i,'managed',v['managed'])
            if v['state']=='100' and v['uuid'] and (c['uuid']!=v['uuid'] or c['state']!='100' or any(v['uuid'].encode() in x for x in old)): run('nmcli','-w','40','con','up','uuid',v['uuid'],'ifname',i); c=None
            elif v['state'] in('30','20') and c['state'] not in('30','20'): run('nmcli','dev','disconnect',i); c=None
            if v['auto'] in('yes','no') and (c is None or c['auto']!=v['auto']): run('nmcli','dev','set',i,'autoconnect',v['auto'])
    have=port()
    for i,v in L0['port'].items():
        if have.get(i) not in(v,None): run('ethtool','-s',i,'autoneg',v)
    have=links()
    for i,v in L0['links'].items():
        c=have.get(i)
        if not c or i=='lo': continue
        if c['mac']!=v['mac'] and v['mac']: run('ip','link','set',i,'down'); run('ip','link','set',i,'address',v['mac']); c['up']=False
        if c['mtu']!=v['mtu']: run('ip','link','set',i,'mtu',str(v['mtu']))
        if c['master']!=v['master']: run('ip','link','set',i,*(['master',v['master']] if v['master'] else ['nomaster']))
        if v['up']!=c['up']: run('ip','link','set',i,'up' if v['up'] else 'down')
    for i in have:
        if i not in L0['links']: run('ip','link','del',i)
    for k,v in L0['cardctl'].items():
        try:
            if open(k).read()!=v: open(k,'w').write(v)
        except OSError: pass
    end=time.time()+25; have=links()                                        # leases come back by themselves; wait for them before touching addresses and routes
    while time.time()<end and any(v['addr'] and not have.get(i,{}).get('addr') for i,v in L0['links'].items() if i!='lo'): time.sleep(1); have=links()
    for i,v in L0['links'].items():
        c=have.get(i,{'addr':[]})
        for a in c['addr']:
            if a not in v['addr']: run('ip','addr','del',a,'dev',i)
        for a in v['addr']:
            if a not in c['addr']: run('ip','addr','add',a,'dev',i)
    for f in('-4','-6'):
        have=rules(f)
        for x in have:
            if x not in L0['rules'][f]: run('ip',f,'rule','del','pref',x.split(':')[0])
        for x in L0['rules'][f]:
            if x not in have: pr,rest=x.split(':',1); run('ip',f,'rule','add','pref',pr,*rest.replace('lookup','table').split())
        for _ in range(2):
            have=routes(f)
            if have==L0['routes'][f]: break
            for x in have:
                if x not in L0['routes'][f]: run('ip',f,'route','del',*x.split())
            for x in sorted(L0['routes'][f],key=lambda x:'via' in x):
                if x not in have: run('ip',f,'route','add',*x.split())
    have=resolve()
    for k,ls in L0['resolve'].items():
        for i,v in ls.items():
            if have[k].get(i,'')!=v and i!='lo': run('resolvectl',k,i,*(v.split() or ['']))
    run('resolvectl','flush-caches'); put_services(True); print(f'restored, {len(changed)} files')
def arm(n): disarm(); print(run('systemd-run','--unit=offline-helper-undo','--on-active='+n,'--timer-property=AccuracySec=1s','/usr/bin/python3','-I','/usr/local/lib/offline-helper/undo.py','restore',POINT))
def disarm(): run('systemctl','stop','offline-helper-undo.timer'); run('systemctl','reset-failed','offline-helper-undo.service')
if __name__=='__main__':
    a=sys.argv[1:]; n=2 if a[0]=='arm' else 1; POINT=a[n] if len(a)>n else 'found'
    if not re.fullmatch(r'[a-z0-9]{1,12}',POINT): sys.exit('bad name')
    dict(save=save,restore=restore,disarm=disarm).get(a[0],lambda: arm(a[1]))()
