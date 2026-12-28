# The facts by which a broken machine differs from its own healthy state, in words that don't depend on drawn names or addresses.
import re
from bed import diff
def facts(c,healthy,found,ph,pf,error):
    f=set(); sub=[(c.card,'<card>'),(c.netname,'<connection>'),(c.ssid,'<wifi>'),(c.host,'<host>'),(c.mac,'<mac>')]
    def norm(t):
        t=str(t)
        for a,b in sub: t=t.replace(a,b)
        t=re.sub(r'\b[0-9a-f]{8}-[0-9a-f-]{27}\b','<uuid>',t); t=re.sub(r'(?:\d{1,3}\.){3}\d{1,3}(/\d+)?',lambda m:'<ip>'+(m[1] or ''),t); return re.sub(r'\b[0-9a-f:]*::[0-9a-f:]*(/\d+)?','<ip6>',t)[:160]
    for k,(a,b) in diff(healthy,found).items(): f.add('setting '+norm(k)+(' is new' if a is None else ' is gone' if b is None else ' differs'))
    H,F=healthy['live'],found['live']
    for k in sorted(set(H)|set(F)):
        a,b=H.get(k),F.get(k)
        if a==b or k in('clock','mono','disk_free_mb','run_files'): continue
        if k=='services':
            for u in set(a)|set(b):
                x,y=a.get(u,'none').split('/')[0],b.get(u,'none').split('/')[0]
                if x!=y and re.match(r'(NetworkManager|systemd-(networkd|resolved)|wpa_supplicant|chrony|ufw|nftables|.*wg|.*vpn)',u) and 'dispatcher' not in u and 'wait' not in u: f.add(f'service {u} is {y}')
        elif k=='sysctl':
            for s in set(a)|set(b):
                if a.get(s)!=b.get(s) and 'fastopen_key' not in s and not re.search(r'conf/(?!all|default)[^/]+/|neigh',s): f.add(f'kernel {s}={b.get(s)}')
        elif isinstance(a,dict) or isinstance(b,dict):
            for s in set(a or {})|set(b or {}):
                if (a or {}).get(s)!=(b or {}).get(s): f.add(norm(f'{k} {s} is {(b or {}).get(s)}'))
        elif isinstance(a,list) or isinstance(b,list):
            for x in a or []:
                if x not in (b or []): f.add(norm(f'{k} lacks {x}'))
            for x in b or []:
                if x not in (a or []): f.add(norm(f'{k} has {x}'))
        else: f.add(norm(f'{k}: {b}'))
    if abs((F['clock']-H['clock'])-0)>86400*3: f.add('clock far off')
    if F['disk_free_mb']<20: f.add('disk is full')
    for k,v in pf.items():
        if ph.get(k) and not v: f.add('probe fails: '+k)
    f.add('client says: '+norm(re.sub(r'^bigmodel-client: ','',error or 'nothing'))); return sorted(f)
