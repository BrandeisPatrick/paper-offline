# Shows that the target reaches the world over simulated Wi-Fi only, with the access point in the other machine. Run: run_in_container.sh DISKS wifi_test.py [laptop [late]]   (late = only rfkill, save and restore, reboot)
import time,sys; sys.path.insert(0,'/src/host'); from bed import *
kind=sys.argv[1] if len(sys.argv)>1 else 'laptop'; RUN='/run/pair'; late='late' in sys.argv; R=[]; T0=time.time()
def head(m): print(f'\n===== [{time.time()-T0:6.1f}s] {m}',flush=True)
def ok(name,good,note=''): R.append((name,good,note)); print(('  PASS  ' if good else '  FAIL  ')+name+(f'  ({note})' if note else ''),flush=True)
def t(cmd,show=True,timeout=120):
    s=time.time(); rc,o=p.target.sh(cmd,timeout); d=time.time()-s
    if show: print(f'target# {cmd}\n{o.replace(chr(27)+"[2K","").rstrip()}\n  -> exit code {rc}, {d:.1f}s',flush=True)
    return rc,o,d
def until(f,limit=60,step=.5):
    s=time.time()
    while time.time()-s<limit:
        if f(): return time.time()-s
        time.sleep(step)
    return None
def seen(rescan=True): return p.target.sh('nmcli -t -f SSID dev wifi list --rescan '+('yes' if rescan else 'no'))[1].split('\n')
def state(): return p.target.sh('nmcli -g GENERAL.STATE dev show wlan0')[1].strip()
def join(name,pw): p.target.sh(f'nmcli con del "{name}"'); return t(f'nmcli dev wifi connect "{name}" password {pw}')
def booted():
    p.world.wait_agent(); p.target.wait_agent(); until(lambda: 'wlan0' in p.target.sh('ls /sys/class/net')[1],90); until(lambda: p.target.sh('nmcli -t -f RUNNING general')[1].strip()=='running',120)
def start(loadvm=None):
    for f in ('net.sock','air.sock','world.qmp','world.qga',kind+'.qmp',kind+'.qga'):
        try: os.unlink(f'{RUN}/{f}')
        except OSError: pass
    return Pair(RUN,kind,loadvm=loadvm)

head('start'); p=start(); booted(); print(f'both up after {time.time()-T0:.0f}s'); until(lambda: p.online(8)[0],120)
ok('wired connection still works as before',p.online()[0]); print(p.ap('list'))
head('normal look at the target'); _,o,_=t('nmcli dev; ip -br link; iw dev; rfkill; systemctl --failed --no-legend')
ok('only one Wi-Fi card to be seen',o.count('Interface ')==1 and o.count('wlan phy')==1 and 'hwsim' not in o)
head('1. cable out, scan, connect'); p.cable(False); time.sleep(3); g,why=p.online(5); ok('offline without the cable',not g,why)
_,o,d=t('nmcli dev wifi list --rescan yes'); ok('scan finds the network','Birch Lane 7' in o,f'{d:.1f}s'); 
head('2. wrong password'); rc,o,d=join('Birch Lane 7','wrong-pass-99'); ok('wrong password is refused',rc!=0 and 'Secrets were required' in o,f'{d:.1f}s'); t('journalctl -u wpa_supplicant -n 4 -o cat; journalctl -u NetworkManager -o cat | grep -E "mismatch|no secrets|failed" | tail -4')
time.sleep(12)
head('1. right password'); seen(); rc,o,d=join('Birch Lane 7','made-up-pass-1'); s=time.time(); g,why=p.online(); ok('connected and online over Wi-Fi',rc==0 and g,f'connect {d:.1f}s, then first secure request {time.time()-s:.1f}s'); t('nmcli dev; ip -br a; ip route; iw dev wlan0 link')
print('world:',p.world.sh('tail -1 /run/world/requests.log')[1])
if not late:
    head('3. second access point, new name, switched off'); p.ap('start',1,'Cafe Lantern','made-up-pass-2','wpa2',11); d=until(lambda:'Cafe Lantern' in seen(),60); t('nmcli dev wifi list --rescan no'); ok('second access point appears',d is not None,f'{d or 0:.1f}s after its start')
    p.ap('start',1,'Cafe Lantern 2','made-up-pass-2','wpa2',11); d=until(lambda:(lambda x:'Cafe Lantern 2' in x and 'Cafe Lantern' not in x)(seen()),90); t('nmcli dev wifi list --rescan no'); ok('changed name replaces the old one',d is not None,f'{d or 0:.1f}s')
    p.ap('stop',1); d=until(lambda:'Cafe Lantern 2' not in seen(),90); ok('switched-off access point vanishes',d is not None,f'{d or 0:.1f}s')
    p.ap('stop',0); d=until(lambda: not state().startswith('100'),60,.2); ok('normal switch-off drops the connection',d is not None,f'{d or 0:.1f}s'); d=until(lambda:'Birch Lane 7' not in seen(),90); ok('and the network vanishes',d is not None,f'{d or 0:.1f}s'); t('nmcli dev; nmcli dev wifi list --rescan yes')
    p.ap('start',0,'Birch Lane 7','made-up-pass-1','wpa2',6); d=until(lambda: p.online(6)[0],120); ok('comes back by itself when the access point returns',d is not None,f'{d or 0:.1f}s')
    p.ap('cut',0); d=until(lambda: not state().startswith('100'),60,.2); ok('pulled plug (no goodbye) is noticed',d is not None,f'{d or 0:.1f}s'); t('dmesg | grep wlan0 | tail -3')
    head('WPA3'); p.ap('start',0,'Birch Lane 7','made-up-pass-3','wpa3',6); until(lambda:'Birch Lane 7' in seen(),60); t('nmcli dev wifi list --rescan no'); rc,o,d=join('Birch Lane 7','wrong-pass-99'); ok('WPA3: wrong password is refused',rc!=0,f'{d:.1f}s'); time.sleep(12); seen(); rc,o,d=join('Birch Lane 7','made-up-pass-3'); g,why=p.online(); ok('WPA3: connected and online',rc==0 and g,f'connect {d:.1f}s'); t('nmcli -f NAME,TYPE,DEVICE con; wpa_cli -i wlan0 status 2>&1 | grep -E "key_mgmt|pmf|wpa_state"')
    p.ap('start',0,'Birch Lane 7','made-up-pass-1','wpa2',6); until(lambda: 'Birch Lane 7:WPA2' in p.target.sh('nmcli -t -f SSID,SECURITY dev wifi list --rescan yes')[1].split('\n') and 'WPA3' not in p.target.sh('nmcli -t -f SECURITY dev wifi list --rescan no')[1],150); rc,o,d=join('Birch Lane 7','made-up-pass-1'); ok('back to WPA2',rc==0 and p.online()[0],f'connect {d:.1f}s')
head('4. rfkill'); t('rfkill block wifi; sleep 2; rfkill; nmcli dev; nmcli radio; ip -br link show wlan0'); g,_=p.online(5); ok('blocked: offline',not g and state().startswith('20')); s=time.time(); t('rfkill unblock wifi; sleep 1; rfkill; nmcli radio'); d=until(lambda: p.online(6)[0],120); ok('unblocked: online again by itself',d is not None,f'{time.time()-s:.1f}s')
head('5. save, end both machines, restore'); s=time.time()
for v in (p.world,p.target): v.q('stop')
for v in (p.world,p.target): print('savevm',v.name,v.hmp('savevm ready').strip())
print(f'saved in {time.time()-s:.1f}s'); p.kill(); time.sleep(1); s=time.time(); p=start('ready')
for v in (p.world,p.target): v.q('cont')
p.world.wait_agent(); p.target.wait_agent(); a=time.time()-s; d=until(lambda: p.online(6)[0],120,.2); ok('online after restore, nothing restarted',d is not None,f'answering after {a:.1f}s, online after {time.time()-s:.1f}s'); t('nmcli dev; iw dev wlan0 link; ip -br link show ens3; journalctl -u NetworkManager --since "-1min" -o cat | tail -3')
for i in range(6): time.sleep(5); g,why=p.online(); print('  still online' if g else f'  LOST: {why}',flush=True)
ok('still online half a minute later',g); _,o,d=t('nmcli dev wifi list --rescan yes'); ok('scan after restore','Birch Lane 7' in o,f'{d:.1f}s')
head('5. reboot of the target'); s=time.time(); p.target.ga.send({'execute':'guest-shutdown','arguments':{'mode':'reboot'}}); time.sleep(5); booted(); a=time.time()-s; d=until(lambda: p.online(8)[0],180); ok('online after reboot, nothing restarted',d is not None,f'answering after {a:.0f}s, online after {time.time()-s:.0f}s'); t('nmcli dev; ip -br link; systemctl --failed --no-legend; systemctl is-active testbed-radio')
head('relay restarted on the target'); t('systemctl restart testbed-radio; sleep 2; ip -br link'); d=until(lambda: p.online(6)[0],120); ok('online after a restart of the relay',d is not None,f'{d or 0:.1f}s')
head('driver unloaded and loaded again on the target'); t('modprobe -r mac80211_hwsim; sleep 3; nmcli dev; iw dev; modprobe mac80211_hwsim; sleep 3; nmcli dev; ip -br link; iw dev | grep Interface'); d=until(lambda: p.online(6)[0],120); n=p.target.sh('iw dev | grep -c Interface; ip link | grep -c hwsim')[1].split(); ok('driver reload: one card again and online by itself',d is not None and n==['1','0'],f'{d or 0:.1f}s, cards {n[0]}')
head('cable back in'); p.cable(True); d=until(lambda: p.target.sh('ip route get 203.0.113.10')[1].find('ens3')>=0,90); ok('wired takes over again',d is not None and p.online()[0],f'{d or 0:.1f}s')
head('load'); s=time.time(); a=[v.sh('cat /proc/$(pidof airlink)/stat')[1].split() for v in (p.world,p.target)]; time.sleep(20); b=[v.sh('cat /proc/$(pidof airlink)/stat')[1].split() for v in (p.world,p.target)]; print('relay share of one processor when idle (world, target): '+', '.join(f'{(int(y[13])+int(y[14])-int(x[13])-int(x[14]))/(time.time()-s):.1f}%' for x,y in zip(a,b)))
p.kill(); print('\n===== summary')
for n,g,x in R: print('PASS' if g else 'FAIL',n,f'({x})' if x else '')
sys.exit(not all(g for _,g,_ in R))
