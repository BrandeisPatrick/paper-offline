import time,sys; sys.path.insert(0,'/src/host'); from bed import *
kind=sys.argv[1]; t0=time.time(); T=lambda m: print(f'{time.time()-t0:7.1f}s  {m}',flush=True)
p=Pair('/run/pair',kind); T('both started'); p.world.wait_agent(); T('world answers'); p.target.wait_agent(); T('target answers')
for i in range(100):
    ok,why=p.online(8)
    if ok: break
    time.sleep(.5)
T(f'online={ok} {"" if ok else why}')
print(p.target.sh('systemctl is-system-running; systemctl --failed --no-legend; systemd-analyze 2>&1|head -3; ip -br a; free -m|sed -n 2p; ls -la /dev/serial/by-id 2>/dev/null; date')[1])
print('world:',p.world.sh('systemctl --failed --no-legend; free -m|sed -n 2p; cat /run/world/requests.log|tail -2')[1])
if not ok: print(p.target.sh('nmcli dev; nmcli con; journalctl -b --no-pager -p warning | tail -20; resolvectl status | head -20')[1]); print(p.world.sh('ip -br a; tail -20 /run/world/dnsmasq.log; journalctl -b --no-pager|tail -20')[1])
t=time.time(); p.target.sh('echo hi'); print(f'one trivial command: {time.time()-t:.2f}s')
t=time.time()
for v in (p.world,p.target): v.q('stop')
for v in (p.world,p.target): print('savevm',v.name,v.hmp('savevm ready').strip())
print(f'save both: {time.time()-t:.1f}s'); p.kill(); time.sleep(1)
import os; print({f:round(os.path.getsize('/run/pair/'+f)/1e6) for f in os.listdir('/run/pair') if f.endswith('qcow2')},'MB')
t=time.time(); 
for f in ('net.sock','world.qmp','world.qga',kind+'.qmp',kind+'.qga'):
    try: os.unlink('/run/pair/'+f)
    except OSError: pass
p=Pair('/run/pair',kind,loadvm='ready'); 
for v in (p.world,p.target):
    try: v.q('cont')
    except Exception as e: print(e)
p.world.wait_agent(); p.target.wait_agent(); print(f'restored and answering: {time.time()-t:.1f}s'); print('online after restore:',p.online(),f'{time.time()-t:.1f}s')
t=time.time(); p.target.sh('systemctl reboot',5) if False else p.target.ga.send({'execute':'guest-shutdown','arguments':{'mode':'reboot'}}); time.sleep(3); p.target.wait_agent()
for i in range(100):
    ok,why=p.online(8)
    if ok: break
    time.sleep(.5)
print(f'reboot to online again: {time.time()-t:.1f}s ok={ok}'); p.kill()
