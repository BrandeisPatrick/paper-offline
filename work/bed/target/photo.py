# Photographs a machine: settings (what lasts) and live state (what follows). Sent over the serial channel, never stored on the target. Prints JSON.
import os,sys,json,hashlib,subprocess,stat,time,re
def run(*c):
    try: r=subprocess.run(c,capture_output=True,text=True,timeout=40); return r.stdout
    except Exception as e: return f'!{type(e).__name__}'
def js(*c):
    try: return json.loads(run(*c) or '[]')
    except ValueError: return []
WHOLE=['/etc','/usr/local','/home','/root','/usr/lib/systemd','/usr/lib/NetworkManager','/usr/lib/modprobe.d','/usr/lib/modules-load.d','/usr/lib/sysctl.d','/usr/lib/netplan','/usr/share/ca-certificates','/var/lib/NetworkManager','/var/lib/systemd/rfkill','/var/lib/systemd/linger','/var/lib/ufw','/run/systemd/system','/run/systemd/network','/run/NetworkManager/conf.d','/run/netplan','/run/modprobe.d','/run/sysctl.d']
SIZES=['/usr/bin','/usr/sbin','/boot','/usr/lib/firmware']            # name, size and rights only
TEXT=re.compile(r'^/etc/(NetworkManager|netplan|systemd/(network|resolved|timesyncd|system)|resolv|hosts|nsswitch|chrony|ufw|modprobe|modules|sysctl|environment|profile|apt/apt.conf|gai|host.conf|ssl/openssl|wgetrc|curlrc|fstab|default/|wpa_|network/|nftables|login.defs|security/)|^/run/systemd/network|^/(home/[^/]+|root)/\.')
S={}; X={}
def one(p,full):
    try: st=os.lstat(p)
    except OSError: return
    own=f'{stat.S_IMODE(st.st_mode):o}:{st.st_uid}:{st.st_gid}'
    if stat.S_ISLNK(st.st_mode): S['file:'+p]='link>'+os.readlink(p)
    elif stat.S_ISREG(st.st_mode):
        if not full: S['file:'+p]=f'{st.st_size}|{own}'; return
        try: b=open(p,'rb').read()
        except OSError as e: S['file:'+p]=f'!{e.errno}|{own}'; return
        S['file:'+p]=hashlib.sha256(b).hexdigest()[:16]+'|'+own
        if len(b)<20000 and TEXT.search(p): X[p]=b.decode('utf-8','replace')
def walk(d,full):
    for r,ds,fs in os.walk(d):
        for n in ds:
            q=os.path.join(r,n)
            if os.path.islink(q): one(q,full)
        for n in fs: one(os.path.join(r,n),full)
for d in WHOLE: walk(d,True)
for d in SIZES: walk(d,False)
mods='/usr/lib/modules'
for r,ds,fs in os.walk(mods):
    if fs: S['dir:'+r]=hashlib.sha256(' '.join(sorted(f'{f}:{os.lstat(os.path.join(r,f)).st_size}' for f in fs)).encode()).hexdigest()[:16]
for l in open('/proc/mounts'):
    a=l.split()
    if a[1]=='/': S['mount:/']='ro' if 'ro' in a[3].split(',') else 'rw'
L={}
for l in js('ip','-j','-d','addr'):
    n=l.get('ifname','?'); L['link:'+n]=dict(up='UP' in l['flags'],carrier=l.get('operstate') in('UP','UNKNOWN'),mtu=l['mtu'],mac=l.get('address'),kind=(l.get('linkinfo')or{}).get('info_kind'),master=l.get('master'))
    L['addr:'+n]=sorted(f"{a['local']}/{a['prefixlen']}" for a in l['addr_info'] if not a.get('temporary') and a.get('scope')!='link')
R=lambda x: ' '.join(f'{k}={x[k]}' for k in('dst','type','gateway','dev','metric','table','prefsrc','scope','src','iif','fwmark','priority','action') if k in x)
for v in('-4','-6'):
    L['routes'+v]=sorted(R(x) for x in js('ip','-j',v,'route','show','table','all') if x.get('type') not in('multicast','broadcast','local','anycast') and not x.get('dst','').startswith(('fe80','ff00')))
    L['rules'+v]=sorted(R(x) for x in js('ip','-j',v,'rule'))
L['firewall']=[l for l in (re.sub(r'counter packets \d+ bytes \d+','counter',l).strip() for l in run('nft','list','ruleset').splitlines()) if l]
L['radio']=[{k:x.get(k) for k in('type','soft','hard')} for x in js('rfkill','-J','--output-all').get('rfkilldevices',[])] if isinstance(js('rfkill','-J'),dict) else []
L['dns']=[l.strip() for l in run('resolvectl','status','--no-pager').splitlines() if l.strip() and not l.strip().startswith('Current DNS')]
L['services']={a[0]:f'{a[2]}/{a[3]}' for a in (l.split(None,4) for l in run('systemctl','list-units','--all','--plain','--no-legend','--no-pager','--type=service,socket').splitlines()) if len(a)>3 and not a[0].startswith(('user','session-','systemd-udevd','run-'))}
L['nm_dev']=sorted(run('nmcli','-t','-f','DEVICE,TYPE,STATE,CONNECTION','dev').splitlines()); L['nm']=run('nmcli','-t','general','status').strip()
L['nm_auto']=sorted(run('nmcli','-t','-f','GENERAL.DEVICE,GENERAL.AUTOCONNECT,GENERAL.NM-MANAGED','dev','show').split())
L['modules']=sorted(l.split()[0] for l in open('/proc/modules'))
ctl={}
for r,ds,fs in os.walk('/proc/sys/net'):
    if '/neigh/' in r+'/' : continue
    for f in fs:
        try: ctl[os.path.join(r,f)[10:]]=open(os.path.join(r,f)).read().strip()
        except (OSError,UnicodeDecodeError): pass
L['sysctl']=ctl; L['clock']=time.time(); L['mono']=time.monotonic(); L['zone']=os.path.realpath('/etc/localtime'); L['disk_free_mb']=os.statvfs('/').f_bavail*4096>>20
# Files under /run are made from the settings at every start: live state, not settings. NetworkManager's own switches are read by meaning.
L['run_files']={k:S.pop(k) for k in list(S) if k.startswith('file:/run/')}
for k in ('timestamps','seen-bssids','NetworkManager.state','secret_key'): S.pop('file:/var/lib/NetworkManager/'+k,None)
for k in [k for k in S if re.search(r'^file:/var/lib/NetworkManager/(internal-|NetworkManager-intern|dhclient-|.*\.lease)|^file:/etc/(machine-id|\.pwd\.lock|ld\.so\.cache|subuid-|subgid-)$|/__pycache__/|\.bash_history$',k)]: S.pop(k)
try: t=open('/var/lib/NetworkManager/NetworkManager.state').read()
except OSError: t=''
for k in ('NetworkingEnabled','WirelessEnabled'): S['nm:'+k]=(re.search(k+r'=(\w+)',t) or [0,'true'])[1]
json.dump({'settings':S,'live':L,'text':X},sys.stdout)
