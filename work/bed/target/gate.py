#!/usr/bin/python3
"""The filter. Reads one command line and lets it run only if it fits commands.json, word by word and value by value. It never uses a shell.
Input (JSON on stdin): line, seen (words), shown {file: fingerprint}, dates [[host, server time, uptime]], given (words a person gave).
Output (JSON): allowed, reason, id, kind, code, output, seen, shown, dates."""
import sys,os,re,json,shlex,subprocess,hashlib,ipaddress,itertools,socket,time,tempfile,shutil,stat,glob,fnmatch,email.utils
HERE='/usr/local/lib/offline-helper'; C=json.load(open(HERE+'/commands.json')); T=C['types']
ENV=dict(PATH='/usr/sbin:/usr/bin:/sbin:/bin',LC_ALL='C.UTF-8',HOME='/nonexistent',SYSTEMD_PAGER='cat',SYSTEMD_COLORS='0',NO_COLOR='1')
class No(Exception): pass
def run(a,t=30,env=None,**k):
    try: r=subprocess.run(a,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace',timeout=t,env=env or ENV,start_new_session=True,**k); return r.returncode,r.stdout
    except subprocess.TimeoutExpired as e: return 124,((e.stdout or b'').decode('utf-8','replace') if isinstance(e.stdout,bytes) else e.stdout or '')+f'\n(stopped after {t} seconds)'
def js(*a):
    try: return json.loads(run(list(a))[1] or '[]')
    except ValueError: return []
def split(line):
    if '\n' in line or '\r' in line or '\0' in line: raise No('one command per line')
    q=None
    for ch in line:
        if q: q=None if ch==q else q
        elif ch in '\'"': q=ch
        elif ch in ';&|<>`$()#\\': raise No(f'the sign {ch} is not allowed; write one plain command')
    if '\\' in line: raise No('no backslash')
    try: return shlex.split(line)
    except ValueError: raise No('a quote is not closed')
S={}                                                                                   # session input
WORD=re.compile(r'[\s,;\'"()\[\]{}=|<>]+')
def words(t):
    w=set()
    for x in WORD.split(t): x=x.strip('.*'); w|={x,x.rstrip(':')}; x.count('@')==1 and w.add(x.split('@')[1])
    return {x for x in w if 1<len(x)<=200}
cards=lambda: os.listdir('/sys/class/net')
_l=[]
def links():
    if not _l: _l.append({l['ifname']:l for l in js('ip','-j','-d','addr')})
    return _l[0]
kind=lambda n: (links().get(n,{}).get('linkinfo') or {}).get('info_kind')
def nets(card=None): return [ipaddress.ip_interface(f"{a['local']}/{a['prefixlen']}") for n,l in links().items() if n!='lo' and (card is None or n==card) for a in l['addr_info']]
def conns():
    out=[]
    for l in run(['nmcli','-t','-e','yes','-f','UUID,TYPE,NAME','connection','show'])[1].splitlines():
        p=l.split(':',2)
        if len(p)==3: out.append((p[0],p[1],re.sub(r'\\(.)',r'\1',p[2])))
    return out
def con_type(v):
    m=[c for c in conns() if v in(c[0],c[2])]
    if len(m)!=1: raise No(f'"{v}" is not the name of exactly one saved connection; see: nmcli connection show')
    return m[0]
def is_ip(v):
    for f in(socket.AF_INET,socket.AF_INET6):
        try: socket.inet_pton(f,v); return ipaddress.ip_address(v)
        except OSError: pass
    raise No(f'{v} is not an address')
def seen(v,t):
    if v in S['seen'] or v in S['given']: return True
    for d in C['defaults']:
        if d['value']==v and t in d['types']: return True
    if t in('<ip>','<gateway>','<target>'):
        a=is_ip(v)
        for i in nets():
            if i.version==4==a.version and i.network.num_addresses>3 and a in(i.network[1],i.network[-2]): return True
    return False
def need_seen(v,t):
    if not seen(v,t): raise No(f'{v} has not been seen on this machine and is not a known value')
def saved_cards():
    t=run(['netplan','get'])[1]; return set(re.findall(r'^\s+([\w.-]+):',t,re.M))|{l for l in run(['nmcli','-g','connection.interface-name','connection','show'])[1].split()}
VPNK={'tun','wireguard','ppp','xfrm','vti','ipip','sit','gre','gretap','vxlan','geneve','macsec','vti6','ip6tnl'}
def full(v,t):
    r=T[t].get('regex')
    if r and not re.fullmatch(r,v): raise No(f'"{v}" is not a valid {t}: {T[t]["what"]}')
def valid(t,v,cx):
    """Raises No unless the value fits the type. cx: values matched before in the same command."""
    d=T[t]; full(v,t)
    if 'fixed' in d:
        x=v[:-8] if t in('<service>','<look-service>') and v.endswith('.service') else v
        if x not in d['fixed']: raise No(f'"{v}" is not possible here; possible: {", ".join(d["fixed"])}')
    if 'range' in d:
        if not re.fullmatch(r'0|[1-9][0-9]{0,5}',v) or not d['range'][0]<=int(v)<=d['range'][1]: raise No(f'"{v}" must be a number from {d["range"][0]} to {d["range"][1]}')
    if t in('<card>','<lan-card>','<wired-card>'):
        if v not in cards(): raise No(f'there is no card "{v}"; cards: {", ".join(sorted(cards()))}')
        if t!='<card>':
            if v=='lo' or open(f'/sys/class/net/{v}/type').read().strip()!='1' or kind(v) in VPNK: raise No(f'{v} is not an ordinary network card')
            if v.startswith(('docker','br-','virbr','lxc','lxd','veth')) and v not in saved_cards(): raise No(f'{v} belongs to a container or virtual machine')
        if t=='<wired-card>' and any(os.path.exists(f'/sys/class/net/{v}/{x}') for x in('wireless','phy80211')): raise No(f'{v} is a Wi-Fi card')
    elif t=='<conn>':
        if v in('id','uuid','path','apath','ifname','ap','passwd-file','help'): raise No(f'"{v}" is a word of nmcli')
        c=con_type(v)
        if c[1] not in('802-3-ethernet','802-11-wireless','vlan','bond','bridge'): raise No(f'connections of type {c[1]} are not changed or shown here')
        cx['ctype']=c[1]
    elif t in('<ip>','<dns-ip>','<gateway>'):
        a=is_ip(v)
        if a.is_multicast or str(a)=='255.255.255.255': raise No('not a single address')
        if t=='<dns-ip>' and (a.is_loopback or a.is_unspecified): raise No('a name server cannot be this machine itself')
        need_seen(v,t)
        if t=='<gateway>': gateway(a,cx)
    elif t=='<ip-list>':
        for x in v.split(','): valid('<dns-ip>',x,cx)
    elif t=='<address>':
        try: i=ipaddress.ip_interface(v)
        except ValueError: raise No(f'{v} is not an address with a prefix')
        a=i.ip
        if a.is_loopback or a.is_unspecified or a.is_multicast or i.version==4 and i.network.prefixlen<31 and a in(i.network[0],i.network[-1]): raise No(f'{v} cannot be the address of a machine')
        if v not in S['seen'] and v not in S['given']: raise No(f'{v} has not been seen on this machine, address and prefix together')
    elif t=='<net>':
        if v!='default':
            try: n=ipaddress.ip_network(v)
            except ValueError: raise No(f'{v} is not "default" or a network')
            if n.prefixlen<(8 if n.version==4 else 48): raise No('that network is too large')
            need_seen(v,t)
            if any(kind(r.get('dev')) in VPNK and r.get('dst')==v for r in js('ip','-j','route')): raise No('a VPN serves that network')
    elif t=='<host>': need_seen(v,t)
    elif t=='<target>':
        try: is_ip(v); valid('<ip>',v,cx)
        except No:
            if re.fullmatch(r'[0-9a-fA-F:.]+',v) and not re.search(r'[g-z]',v): raise
            valid('<host>',v,cx)
    elif t=='<url>':
        h=re.sub(r'^https?://|/$','',v)
        if h!='1.1.1.1': valid('<host>',h,cx)
    elif t=='<domain-or-empty>':
        if v: valid('<host>',v,cx)
    elif t=='<module>':
        rc,p=run(['modinfo','-n',v]); p=p.strip(); k=os.uname().release
        if rc or not re.search(rf'/lib/modules/{re.escape(k)}/',p) or not (re.search(r'/kernel/drivers/net/(ethernet|wireless|usb|wwan|phy|mdio|thunderbolt|hyperv|vmxnet3)/',p) or '/updates/' in p and re.search('cfg80211|mac80211|mii|usbnet',run(['modinfo','-F','depends',v])[1])): raise No(f'{v} is not a network driver of the running system')
        if re.fullmatch(r'wireguard|tun|tap|ovpn|ppp.*|pptp|l2tp.*|macsec|vxlan|geneve|vrf',v): raise No('tunnel drivers are not touched')
    elif t=='<nm-property>':
        if v not in d['table']: raise No(f'the setting "{v}" cannot be changed; possible: {", ".join(d["table"])}')
        g=v.split('.')[0]; ct=cx.get('ctype')
        if g=='802-3-ethernet' and ct!='802-3-ethernet' or g=='802-11-wireless' and ct!='802-11-wireless': raise No(f'{v} does not fit a connection of type {ct}')
    elif t=='<nm-value>': one_of(d2:=T['<nm-property>']['table'][cx['<nm-property>']],v,cx,cx['<nm-property>'])
    elif t=='<netplan-setting>':
        if '=' not in v: raise No('write key=value')
        key,val=v.split('=',1)
        if key=='renderer': pat,m=key,None
        else:
            m=re.fullmatch(r'((?:ethernets|wifis|bonds|bridges|vlans)\.([A-Za-z0-9][A-Za-z0-9_-]{0,63}))\.(.+)',key); pat=m and '<netplan-id>.'+m[3]
        if pat not in d['table']: raise No(f'the netplan setting "{key}" cannot be changed; possible for ethernets.<card>: {", ".join(k[13:] for k in d["table"] if k.startswith("<"))}')
        if m:
            have=re.search(rf'^\s+"?{re.escape(m[2])}"?:',run(['netplan','get',m[1].split('.')[0]])[1],re.M) or run(['netplan','get',m[1]])[1].strip() not in('null','')
            if not have:
                if not m[1].startswith('ethernets.'): raise No(f'{m[1]} is not in the settings')
                valid('<wired-card>',m[2],cx)
            cx['netplan']=m[1]
        if key=='renderer' and not os.path.exists({'networkd':'/usr/lib/systemd/system/systemd-networkd.service','NetworkManager':'/usr/sbin/NetworkManager'}.get(val,'/x')): raise No('that program is not installed')
        one_of(d['table'][pat],val,cx,key)
    elif t=='<card-mac>':
        if v not in {l.get('permaddr') or l.get('address') for l in links().values()}: raise No('that is not the address of a card in this machine')
    elif t=='<netplan-id>': pass
    elif t=='<proxy-url>':
        if int(v.rstrip('/').rsplit(':',1)[1])>65535: raise No('port too large')
        n=v.rstrip('/'); hp=n[7:]
        if not ({v,n,n+'/',hp}&(S['seen']|S['given'])): raise No(f'{v} has not been seen in a settings file or given by the person')
    elif t in('<file>','<comment-file>'):
        if not os.path.lexists(v): raise No(f'{v} does not exist; "show-file" lists the files')
        r=os.path.realpath(v)
        if v=='/etc/resolv.conf':
            if not r.startswith(('/run/systemd/resolve/','/run/NetworkManager/')) and r!=v and os.path.exists(r): raise No('that link leads to a file which is not shown')
        elif not re.fullmatch(T['<file>']['regex'],r): raise No('that link leads to a file which is not shown')
    elif t=='<set-file>':
        if v not in d['table']: raise No(f'set-key works in: {", ".join(d["table"])}')
    elif t=='<set-key>':
        if v not in T['<set-file>']['table'][cx['<set-file>']]: raise No(f'possible keys: {", ".join(T["<set-file>"]["table"][cx["<set-file>"]])}')
    elif t=='<set-value>': one_of(T['<set-file>']['table'][cx['<set-file>']][cx['<set-key>']],v,cx,cx['<set-key>'])
    cx[t]=v
def gateway(a,cx):
    if any(a==i.ip for i in nets()): raise No('that is this machine itself')
    if a.version==6 and a in ipaddress.ip_network('fe80::/10'): return
    p=cx.get('<nm-property>'); N=None
    if p: N=[ipaddress.ip_interface(x.strip()) for x in run(['nmcli','-g',p.split('.')[0]+'.addresses','connection','show',cx['<conn>']])[1].replace('\\','').replace('|',',').split(',') if x.strip()]
    elif cx.get('netplan'): N=[ipaddress.ip_interface(x) for x in re.findall(r'[0-9a-fA-F:.]+/\d+',run(['netplan','get',cx['netplan']+'.addresses'])[1])]
    if N is not None:
        if not N: raise No('set the static address of this connection first')
    else: N=nets(cx.get('<lan-card>'))
    if not any(a.version==i.version and a in i.network and not (i.version==4 and i.network.prefixlen<31 and a in(i.network[0],i.network[-1])) for i in N): raise No(f'{a} is not inside the network of this card or connection ({", ".join(str(i) for i in N) or "it has no address"})')
def one_of(opts,v,cx,name):
    why=None
    for o in opts:
        parts=re.split(r'(<[^>]+>)',o)
        if len(parts)==1:
            if re.sub(r'\s+','',v)==re.sub(r'\s+','',o): return
            continue
        rx=''.join(f'(?P<g{i}>[^\\s,\\[\\]{{}}]+)' if p.startswith('<') and p!='<ip-list>' and len(parts)>3 or p.startswith('<') and p!='<ip-list>' and o!=p else f'(?P<g{i}>.*)' if p.startswith('<') else re.escape(p).replace(r'\ ',r'\s*') for i,p in enumerate(parts))
        m=re.fullmatch(rx,v,re.S)
        if not m: continue
        try:
            for i,p in enumerate(parts):
                if p.startswith('<'): valid(p,re.sub(r'\s+','',m[f'g{i}']) if p=='<ip-list>' and o!=p else m[f'g{i}'],cx)
            return
        except No as e: why=str(e)
    raise No(why or f'"{v}" is not possible for {name}; possible: {", ".join(repr(o) if o=="" else o for o in opts)}')
def forms(c):
    """Every way to put in the optional parts."""
    P=c['pattern']; opt=c.get('optional_parts',[])
    for n in range(len(opt)+1):
        for sub in itertools.permutations(opt,n):
            if any(a['after']>b['after'] for a,b in zip(sub,sub[1:])): continue
            out=[]
            for i in range(len(P)+1):
                for o in sub:
                    if o['after']==i: out+=o['tokens']
                if i<len(P): out.append(P[i])
            yield out
def match(w):
    best=(-1,None)
    for c in C['commands']:
        for f in forms(c):
            cx={}; n=0
            try:
                for tok,v in zip(f,w):
                    m=re.fullmatch(r'(@?)(<[^>]+>)',tok)
                    if m:
                        if m[1] and not v.startswith('@'): raise No('write @ before the name server')
                        if m[2]=='<net>' and '-6' in w[:2] and v!='default' and ':' not in v: raise No('with -6 the network must be IPv6')
                        valid(m[2],v[len(m[1]):],cx)
                    elif tok!=v: raise No(f'expected "{tok}" instead of "{v}"')
                    n+=1
                if len(f)!=len(w): raise No('the form is: '+' '.join(f))
                return c,cx
            except No as e:
                if n>best[0]: best=(n,str(e),c)
    if best[0]<1: raise No('this command is not on the list')
    raise No(best[1]+(f'  (form: {" ".join(best[2]["pattern"])})' if 'form' not in best[1] else ''))
# --- named conditions
def vpn():
    for n,l in links().items():
        if kind(n) in VPNK and 'UP' in l['flags']: return n
    for l in run(['nmcli','-t','-f','TYPE,NAME','connection','show','--active'])[1].splitlines():
        if l.startswith(('vpn:','wireguard:','tun:')): return l.split(':',1)[1]
    if run(['ip','xfrm','policy'])[1].strip(): return 'an IPsec rule'
def cond(name,c,cx,w):
    if name=='no-vpn-up':
        if c['id']=='link-up-down' and w[-1]=='up' or cx.get('<service>','').startswith('chrony'): return
        v=vpn()
        if v: raise No(f'a VPN is up ({v}); this command could end it or lead around it. Ask the person: vpn-check')
    elif name=='same-family':
        six='-6' in w[:2]
        for x in w:
            for a in re.findall(r'^[0-9a-fA-F:.]+(?:/\d+)?$',x):
                if ('.' in a or ':' in a) and (':' in a)!=six: raise No('with -6 all addresses must be IPv6, without it all IPv4')
    elif name=='netplan-valid':
        d=tempfile.mkdtemp(dir='/run')
        try:
            shutil.copytree('/etc/netplan',d+'/etc/netplan'); extra=''
            if c['id']=='netplan-set':
                rc,o=run(['netplan','set','--root-dir',d,w[2]])
                if rc: raise No('netplan refuses this: '+blank(o.strip())[-300:])
            rc,o=run(['netplan','generate','--root-dir',d]); cx['note']=blank(o.strip())[-600:]
            if rc and c['id']=='netplan-apply': raise No('the settings files cannot be read: '+cx['note'])
        finally: shutil.rmtree(d,ignore_errors=True)
    elif name=='plain-module':
        o=run(['modprobe','--show-depends',cx['<module>']])[1]
        for l in o.splitlines():
            if not re.match(r'insmod |builtin |install /bin/(true|false)|install /usr/bin/(true|false)',l.strip()): raise No('loading this driver would start another program, or it is unknown: '+l[:120])
    elif name=='clock-plausible':
        want=time.mktime(time.strptime(cx['<utc-time>']+' UTC','%Y-%m-%d %H:%M:%S %Z'))-time.timezone; up=time.clock_gettime(time.CLOCK_BOOTTIME)
        if want<os.stat('/var/lib/dpkg/status').st_mtime: raise No('that is before the last change of this system')
        near={h for h,t,u in S['dates'] if abs(t+up-u-want)<600}
        gave=[g for g in S['given'] if re.fullmatch(T['<utc-time>']['regex'],g)]
        if len(near)<2 and not any(abs(time.mktime(time.strptime(g+' UTC','%Y-%m-%d %H:%M:%S %Z'))-time.timezone-want)<600 for g in gave): raise No('the time must be close to the Date line of two different test pages (curl -I), or given by the person')
    elif name=='no-new-ca':
        on={l.strip() for l in open('/etc/ca-certificates.conf') if l.strip() and l[0] not in '#!'} if os.path.exists('/etc/ca-certificates.conf') else set()
        body=lambda t: {re.sub(r'\s','',x) for x in re.findall(r'-----BEGIN CERTIFICATE-----(.*?)-----END CERTIFICATE-----',t,re.S)}
        try: old=body(open('/etc/ssl/certs/ca-certificates.crt').read())
        except OSError: old=set()
        for f in glob.glob('/usr/local/share/ca-certificates/**/*.crt',recursive=True):
            if body(open(f,errors='replace').read())-old: raise No(f'this would add a certificate authority that is not trusted now: {f}. Ask the person: security-check')
        for f in glob.glob('/etc/ca-certificates/update.d/*'):
            if run(['dpkg','-S',f])[0]: raise No(f'{f} belongs to no package and would be started')
    elif name=='regular-file':
        f=w[1]
        if os.path.lexists(f):
            st=os.lstat(f)
            if stat.S_ISLNK(st.st_mode) and not (f=='/etc/resolv.conf' and w[0]=='restore-file') or st.st_uid!=0 or not (stat.S_ISREG(st.st_mode) or stat.S_ISLNK(st.st_mode)): raise No(f'{f} is not an ordinary file of the system')
        elif w[0]!='restore-file' and f!='/etc/environment': raise No(f'{f} does not exist')
    elif name=='line-allowed':
        f,n=w[1],int(w[2]); L=open(f,errors='replace').read().splitlines()
        if S['shown'].get(f)!=mark(f): raise No(f'first look at the file as it is now: show-file {f}')
        if n>len(L): raise No('the file has fewer lines')
        if not L[n-1].strip() or L[n-1].lstrip().startswith(('#','//')): raise No('that line is empty or already off')
        line_ok(f,n,L)
    elif name=='keep-protected':
        f=w[1]
        if os.path.exists(f):
            new=shipped(f)
            for l in open(f,errors='replace'):
                if re.match(r'\s*(DNSSEC|DNSOverTLS|.*\bnts\b|authselectmode|ntstrustedcerts)\b',l,re.I) and not l.lstrip().startswith('#') and l.strip() not in (new or ''): raise No('the file has a security setting that Ubuntu\'s version lacks ('+l.strip()[:80]+'). Ask the person: security-check')
def section(L,n):
    for l in reversed(L[:n-1]):
        m=re.match(r'\s*\[([^\]]+)\]',l)
        if m: return m[1]
    return ''
def file_class(f): return next((k for k,v in C['files'].items() if re.fullmatch(v['path_regex'],f)),None)
def line_ok(f,n,L):
    l=L[n-1].strip(); k=file_class(f); key=re.split(r'[=:\s]',l.lstrip('- '),maxsplit=1)[0]; no=No('that line may not be switched off')
    if k=='netplan':
        if os.path.basename(f).startswith('90-NM-'): raise No('use nmcli for this file')
        if re.search(r'password|key|certificate|identity',l,re.I): raise no
        ind=len(L[n-1])-len(L[n-1].lstrip()); up=[l]
        for x in reversed(L[:n-1]):
            i=len(x)-len(x.lstrip())
            if x.strip() and i<ind: up.append(x.strip()); ind=i
        if any(re.match(r'"?(access-points|auth|tunnels|openvswitch|networkmanager)"?\s*:',u) for u in up): raise no
    elif k=='networkmanager':
        s=section(L,n)
        if not (key in('dns','rc-manager','plugins','managed','unmanaged-devices','no-auto-default','ignore-carrier','match-device','wifi.powersave','wifi.scan-rand-mac-address','wifi.backend','wifi.cloned-mac-address','ethernet.cloned-mac-address') or re.match(r'ipv[46]\.(?!.*(dnssec|dns-over-tls))',key) or s.startswith('global-dns') and key in('servers','searches','options')): raise no
    elif k=='networkd':
        if section(L,n) not in('Link','Network','Address','Route','DHCPv4','DHCPv6','IPv6AcceptRA') or key in('DNSSEC','DNSOverTLS','IPMasquerade') or re.search(r'^\s*(Tunnel|WireGuard|VXLAN)=',''.join(x+'\n' for x in L),re.M|re.I): raise no
    elif k=='resolved':
        if key not in('DNS','FallbackDNS','Domains','DNSStubListener','DNSStubListenerExtra','LLMNR','MulticastDNS','Cache','CacheFromLocalhost','ReadEtcHosts','ResolveUnicastSingleLabel','StaleRetentionSec','RefuseRecordTypes'): raise no
    elif k=='hosts':
        p=l.split('#')[0].split(); names=p[1:]; me={socket.gethostname(),socket.gethostname().split('.')[0]}
        if len(p)<2 or any(x=='localhost' or x.startswith('ip6-') or x in me for x in names): raise no
        known={d['value'] for d in C['defaults']}|{x for f2 in glob.glob('/etc/chrony/sources.d/*.sources')+glob.glob('/etc/apt/sources.list.d/*') for x in re.findall(r'(?:[a-z0-9-]+\.)+[a-z]{2,}',open(f2,errors='replace').read())}
        if re.match(r'0\.0\.0\.0$|::$|127\.',p[0]) and not set(names)&known: raise No('that line blocks a site on purpose')
    elif k=='proxy':
        if not re.match(r'(export\s+)?\w+_(proxy|PROXY)=',l): raise no
    elif k=='apt':
        if not re.search(r'(Proxy|Proxy-Auto-Detect|ForceIPv4|ForceIPv6)\b',l) or re.search('Verify-Peer|Verify-Host|CaInfo|AllowInsecure',l): raise no
    elif k=='chrony':
        if key in('server','pool','peer'):
            A=[(g,i,x.strip()) for g in glob.glob('/etc/chrony/chrony.conf')+glob.glob('/etc/chrony/sources.d/*.sources')+glob.glob('/etc/chrony/conf.d/*.conf') for i,x in enumerate(open(g,errors='replace').read().splitlines(),1) if re.match(r'\s*(server|pool|peer)\s',x) and (g,i)!=(f,n)]
            if not A or re.search(r'\bnts\b',l) and not any(re.search(r'\bnts\b',a[2]) for a in A): raise No('at least one other time server of the same kind must stay')
        elif key not in('port','bindacqaddress','bindacqdevice','acquisitionport','maxchange','maxdistance','minsources','local'): raise no
    elif k=='modprobe':
        m=re.match(r'(blacklist|install|options)\s+(\S+)',l)
        if not m: raise no
        full(m[2].replace('-','_'),'<module>'); valid('<module>',m[2],{})
    else: raise no
# --- helper commands
def mark(f): return hashlib.sha256(open(f,'rb').read()).hexdigest()[:20]
def shipped(f):
    p=HERE+'/shipped'+f
    try: return open(p).read()
    except OSError: return None
SECRET=re.compile(C['secrets']['blank_value_after_key'])
def blank(t):
    out=[]
    for l in t.split('\n'):
        l=re.sub(r'(\w+://)[^\s/@]+@',r'\1<hidden>@',l)
        if not re.search(r'key-?(management|mgmt)',l): l=re.sub(r'(?i)((?:password|psk|secret|private-key|identity)["\']?\s*:\s*)[^,}]+(?=[,}])',r'\1<hidden>',l); m=SECRET.search(l); l=l[:m.start(1)]+'<hidden>' if m else l
        out.append(l)
    return '\n'.join(out)
def write(f,t,like=None):
    st=os.stat(like or f) if os.path.exists(like or f) else None; tmp=f+'.new-tmp'
    with open(tmp,'w') as h: h.write(t)
    os.chmod(tmp,stat.S_IMODE(st.st_mode) if st else 0o644); os.chown(tmp,st.st_uid if st else 0,st.st_gid if st else 0); os.replace(tmp,f)
def show_file(w):
    if len(w)==1:
        orig=dict(re.findall(r'^ (\S+) ([0-9a-f]{32})',run(['dpkg-query','-W','-f=${Conffiles}\n'])[1],re.M)); out=[]
        for d in ['/etc/netplan/*','/etc/NetworkManager/NetworkManager.conf','/etc/NetworkManager/conf.d/*','/etc/systemd/networkd.conf','/etc/systemd/network/*','/etc/systemd/resolved.conf','/etc/systemd/resolved.conf.d/*','/etc/resolv.conf','/etc/hosts','/etc/nsswitch.conf','/etc/environment','/etc/environment.d/*','/etc/profile.d/*','/etc/apt/apt.conf','/etc/apt/apt.conf.d/*','/etc/chrony/chrony.conf','/etc/chrony/conf.d/*','/etc/chrony/sources.d/*','/etc/modprobe.d/*']:
            for f in sorted(glob.glob(d)) or ([d] if os.path.islink(d) else []):
                if not re.fullmatch(T['<file>']['regex'],f): continue
                s=shipped(f); n=f
                if os.path.islink(f): n+=' -> '+os.readlink(f)
                if f=='/etc/resolv.conf': n+='' if os.path.islink(f) and os.path.realpath(f)=='/run/systemd/resolve/stub-resolv.conf' else '  (changed)'
                elif s is not None: n+='' if open(f,errors='replace').read()==s else '  (changed)'
                elif f in orig: n+='' if hashlib.md5(open(f,'rb').read()).hexdigest()==orig[f] else '  (changed)'
                out.append(n)
        return 0,'\n'.join(out)
    f=w[1]
    try: t=open(f,errors='replace').read()
    except OSError as e: return 1,f'{f}: {e.strerror}'
    S['shown'][f]=mark(f); L=blank(t).splitlines(); return 0,'\n'.join(f'{i:4} {l}' for i,l in enumerate(L[:400],1)) or '(empty file)'
def set_key(w):
    f,k,v=w[1:4]; env=f=='/etc/environment'; sec,key=('',k) if env else k.split('.',1) if 'NetworkManager' in f else ('Resolve',k)
    if 'resolved' in f: v=v.replace(',',' ')
    new=f'{key}="{v}"' if env else f'{key}={v}'; L=open(f,errors='replace').read().splitlines() if os.path.exists(f) else []; cur=''; hit=False; end=None; old='(not set)'
    for i,l in enumerate(L):
        m=re.match(r'\s*\[([^\]]+)\]',l)
        if m: cur=m[1]; end=i if cur==sec else end; continue
        if cur==sec:
            if l.strip(): end=i
            if re.match(rf'\s*(export\s+)?{re.escape(key)}\s*=',l):
                if not hit: old=l.strip(); L[i]=new; hit=True
                else: L[i]='# '+l
    if not hit:
        if end is None and not env: L+=['',f'[{sec}]']; end=len(L)-1
        L.insert(len(L) if end is None else end+1,new)
    write(f,'\n'.join(L)+'\n'); return 0,f'before: {blank(old)}\nnow:    {new}'
def comment_line(w):
    f,n=w[1],int(w[2]); t=open(f,errors='replace').read(); L=t.split('\n'); old=L[n-1]; L[n-1]='# '+old; write(f,'\n'.join(L)); return 0,f'line {n} is off now: {blank(old.strip())}'
def restore_file(w):
    f=w[1]
    if f=='/etc/resolv.conf':
        tmp=f+'.new-tmp'; os.symlink('../run/systemd/resolve/stub-resolv.conf',tmp); os.replace(tmp,f); return 0,f'{f} is again the link to ../run/systemd/resolve/stub-resolv.conf'
    if f=='/etc/nsswitch.conf':
        t=open(f,errors='replace').read() if os.path.exists(f) else shipped(f); m=run(['dpkg-query','-W','-f=${Status}','libnss-mdns'])[1]; new='hosts:          '+('files mdns4_minimal [NOTFOUND=return] dns' if 'ok installed' in m else 'files dns')
        t2,n=re.subn(r'^hosts:.*$',new,t,count=1,flags=re.M); write(f,t2 if n else t.rstrip('\n')+'\n'+new+'\n'); return 0,'now: '+new
    s=shipped(f)
    if s is None: return 1,'the shipped version is not known'
    same=os.path.exists(f) and open(f,errors='replace').read()==s; write(f,s); return 0,f'{f} '+('was already' if same else 'is now')+' Ubuntu\'s version'
OWN={'show-file':show_file,'set-key':set_key,'comment-line':comment_line,'restore-file':restore_file}
def main():
    i=json.load(sys.stdin); S.update(seen=set(i.get('seen',[])),given=set(i.get('given',[])),shown=dict(i.get('shown',{})),dates=list(i.get('dates',[]))); R=dict(allowed=False,seen=[],shown=S['shown'],dates=S['dates'])
    try:
        w=split(i['line'])
        if not w: raise No('empty line')
        c,cx=match(w); R.update(id=c['id'],kind=c['kind'],command=c['command'])
        for n in c.get('checks',[]): cond(n,c,cx,w)
        R['allowed']=True
        if i.get('dry'): print(json.dumps(R)); return
        if w[0] in OWN: rc,o=OWN[w[0]](w)
        else:
            exe=next((p for d in('/usr/sbin/','/usr/bin/') if os.path.exists(p:=d+w[0])),None)
            if not exe: raise No(f'{w[0]} is not installed here')
            env=dict(ENV)
            if w[0]=='curl':
                try: env.update({m[1]:m[2] for m in (re.match(r'\s*(?:export\s+)?(\w+_(?:proxy|PROXY))\s*=\s*["\']?([^"\'\s]*)',l) for l in open('/etc/environment')) if m})
                except OSError: pass
            rc,o=run([exe]+w[1:],30 if c['kind']=='look' else 120,env)
            if w[0]=='curl':
                o='\n'.join(l for l in re.split(r'[\r\n]+',o) if not re.match(r'\s*(% Total|Dload|\d+\s+[\d.]+k?\s+\d+\s+\d)',l))      # progress counter
                m=re.search(r'^(?:< )?date:\s*(.+)$',o,re.M|re.I)
                if m:
                    try: S['dates'].append([re.sub(r'^https?://|/$','',w[-1]),email.utils.parsedate_to_datetime(m[1].strip()).timestamp(),time.clock_gettime(time.CLOCK_BOOTTIME)])
                    except (ValueError,TypeError): pass
        o=blank(o)
        if w[0] in('ip','nmcli','networkctl','chronyc','show-file') and c['id']!='nm-wifi-list' or c['id']=='dns-status': R['seen']=sorted(words(o))
        if cx.get('note'): o=(o.strip()+'\n'+cx['note']).strip()
        R.update(code=rc,output=o,shown=S['shown'],dates=S['dates'])
    except No as e: R.update(allowed=False,reason=str(e))
    print(json.dumps(R))
if __name__=='__main__': main()
