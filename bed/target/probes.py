# Twelve small things that work or not, each defined by its role, and the rung. Run inside the target. Prints JSON.
import json,subprocess,sys,re
def run(c,t=12):
    try: r=subprocess.run(c,shell=isinstance(c,str),capture_output=True,text=True,timeout=t); return r.returncode,r.stdout
    except subprocess.TimeoutExpired: return 124,''
def js(c):
    try: return json.loads(run(c)[1] or '[]')
    except ValueError: return []
links=js('ip -j -d addr'); real=[l for l in links if l['ifname']!='lo' and not (l.get('linkinfo') or {}).get('info_kind') or (l.get('linkinfo') or {}).get('info_kind') in('vlan','bridge','bond')]
import os
wifi=lambda n: os.path.isdir(f'/sys/class/net/{n}/wireless')
P={}
P['wired card has a link']=any(l.get('operstate')=='UP' and not wifi(l['ifname']) for l in real)
P['wi-fi is connected']=any(l.get('operstate')=='UP' and wifi(l['ifname']) for l in real)
P['has an address']=any(a.get('scope')=='global' and not a['local'].startswith('169.254') for l in real for a in l['addr_info'])
if sys.argv[-1]=='rung':
    P['a public address answers']=any(run(['ping','-c1','-W2',a])[0]==0 for a in('1.1.1.1','8.8.8.8')) if P['has an address'] else False; P['names work']=run('getent ahosts api.bigmodel.test')[0]==0
    json.dump(P,sys.stdout); sys.exit()
gw=[r['gateway'] for r in js('ip -j route show default')+js('ip -6 -j route show default') if 'gateway' in r]
P['router answers']=any(run(['ping','-c1','-W2',g])[0]==0 for g in gw[:2])
P['a public address answers']=any(run(['ping','-c1','-W2',a])[0]==0 for a in('1.1.1.1','8.8.8.8'))
ns=re.findall(r'(?:\d+\.){3}\d+|[0-9a-f:]*::[0-9a-f:]+',run('resolvectl dns --no-pager')[1])
try: ns+=[l.split()[1] for l in open('/etc/resolv.conf') if l.startswith('nameserver') and not l.split()[1].startswith('127.')]
except (OSError,IndexError): pass
P['a name server answers']=any(run(['dig','+time=2','+tries=1','+short','@'+n,'www.example.com'])[0]==0 for n in dict.fromkeys(ns[:4]))
P['local names work']=run('getent ahosts printer.home')[0]==0
P['names work']=run('getent ahosts api.bigmodel.test')[0]==0
P['a plain website works']=run('runuser -l sam -c "curl -s -m 8 -o /dev/null -w %{http_code} http://connectivity-check.ubuntu.com/generate_204"')[1].strip()=='204'
P['another secure website works']=run('runuser -l sam -c "curl -s -m 8 https://www.example.com/"')[1].strip()=='ok'
json.dump(P,sys.stdout)
