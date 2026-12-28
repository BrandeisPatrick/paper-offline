# What changes by itself on a healthy machine: over 90 seconds, over a restart, and after a restore?
import sys,time; sys.path.insert(0,'/src/host'); from bed import *
kind=sys.argv[1]; t0=time.time(); T=lambda m: print(f'[{time.time()-t0:6.1f}s] {m}',flush=True)
p=Pair('/run/pair',kind); p.world.wait_agent(); p.target.wait_agent(); T('agents'); T(f'online {p.wait_online()}'); time.sleep(20)
def show(n,a,b):
    for part in('settings','live'):
        d=diff(a,b,part); print(f'== {n}, {part}: {len(d)}')
        for k,(x,y) in list(d.items())[:40]:
            if isinstance(x,dict) and isinstance(y,dict): x,y={i:x.get(i) for i in x|y if x.get(i)!=y.get(i)},{i:y.get(i) for i in x|y if x.get(i)!=y.get(i)}
            elif isinstance(x,list) and isinstance(y,list): x,y=[i for i in x if i not in y],[i for i in y if i not in x]
            print('  ',k[:90],'|',str(x)[:170],'->',str(y)[:170])
t=time.time(); a=photo(p.target); T(f'photo took {time.time()-t:.1f}s, {len(a["settings"])} settings'); time.sleep(90); b=photo(p.target); show('90 s',a,b)
p.save('x'); time.sleep(3); p.load('x'); T('restored'); T(f'online {p.wait_online(20)}'); c=photo(p.target); show('restore',b,c)
p.restart(); T('restarted'); T(f'online {p.wait_online()}'); time.sleep(20); d=photo(p.target); show('restart',c,d)
print(p.target.sh('chronyc -n sources; chronyc tracking | grep -E "Ref|Leap|System"; journalctl --no-pager | grep -ciE "guest-exec|qemu-ga"; journalctl --no-pager -p warning | cut -c1-160 | tail -15; systemd-analyze blame | head -8')[1]); p.kill()
