#!/usr/bin/python3
# Brings up the world: router, neighbour, names, time and internet addresses. Reads /etc/world/case.json; run again after changing it.
import json,subprocess,os,ipaddress
def sh(c,ok=False): r=subprocess.run(c,shell=True,capture_output=True,text=True); assert ok or r.returncode==0,(c,r.stderr); return r.stdout
D=dict(net='192.168.77.0/24',router=1,neighbour=200,dns2=53,wnet='192.168.88.0/24',lo=50,hi=99,lease='2h',v6=False,mtu=1500)
try: D.update(json.load(open('/etc/world/case.json')))
except OSError: pass
n=ipaddress.ip_network(D['net']); a=lambda i: str(n.network_address+i); P=n.prefixlen; os.makedirs('/run/world',exist_ok=True)
sh('ip link set lo up; ip addr flush dev eth0; ip link set eth0 up')
for i in (D['router'],D['neighbour'],D['dns2']): sh(f'ip addr add {a(i)}/{P} dev eth0')
if not os.path.exists('/sys/class/net/inet0'): sh('modprobe dummy',True); sh('ip link add inet0 type dummy 2>/dev/null; ip link set inet0 up')
NET={'api.bigmodel.test':'203.0.113.10','1.ntp.ubuntu.com':'203.0.113.21','2.ntp.ubuntu.com':'203.0.113.22','3.ntp.ubuntu.com':'203.0.113.23','4.ntp.ubuntu.com':'203.0.113.24','ntp-bootstrap.ubuntu.com':'203.0.113.25','ntp.ubuntu.com':'203.0.113.26',
     'connectivity-check.ubuntu.com':'203.0.113.40','ubuntu.com':'203.0.113.43','archive.ubuntu.com':'203.0.113.44','security.ubuntu.com':'203.0.113.45','deb.debian.org':'203.0.113.46','www.example.com':'203.0.113.41','www.example.org':'203.0.113.42','dns.google':'8.8.8.8','one.one.one.one':'1.1.1.1','dns.quad9.net':'9.9.9.9'}
for ip in NET.values(): sh(f'ip addr replace {ip}/32 dev inet0')
m=ipaddress.ip_network(D['wnet']); b=lambda i: str(m.network_address+i)
if not os.path.exists('/sys/class/net/wifi0'): sh('ip link add wifi0 type bridge')
sh(f'ip addr flush dev wifi0; ip link set wifi0 up; ip addr add {b(D["router"])}/{m.prefixlen} dev wifi0; ip addr add {b(D["neighbour"])}/{m.prefixlen} dev wifi0')
if D['v6']:
    sh('ip -6 addr replace fd77::1/64 dev eth0 nodad')
    for h,ip in NET.items(): sh(f'ip -6 addr replace 2001:db8:113::{ip.split(".")[-1]}/128 dev inet0 nodad')
sh('echo 1 > /proc/sys/net/ipv4/ip_forward')
c=f'''no-resolv
no-hosts
bind-dynamic
dhcp-authoritative
dhcp-leasefile=/run/world/leases
dhcp-range={a(D["lo"])},{a(D["hi"])},{n.netmask},{D["lease"]}
dhcp-option=option:router,{a(D["router"])}
dhcp-option=option:dns-server,{a(D["router"])}
dhcp-range=set:wifi,{b(D["lo"])},{b(D["hi"])},{m.netmask},{D["lease"]}
dhcp-option=tag:wifi,option:router,{b(D["router"])}
dhcp-option=tag:wifi,option:dns-server,{b(D["router"])}
log-dhcp
log-queries
local=/#/
address=/printer.home/{a(D["neighbour"])}
'''+''.join(f'host-record={h},{ip}'+(f',2001:db8:113::{ip.split(".")[-1]}' if D['v6'] else '')+'\n' for h,ip in NET.items())
if D['v6']: c+='enable-ra\ndhcp-range=fd77::,ra-only\n'
c+=''.join(l+'\n' for l in D.get('dnsmasq',[]))
open('/run/world/dnsmasq.conf','w').write(c); sh('systemctl restart world-dns')
for l in D.get('extra',[]): sh(l)
