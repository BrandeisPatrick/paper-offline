# How much processor time does one start of the target cost, for different clock settings? Usage: boot_cost.py
import sys,time,os,subprocess; sys.path.insert(0,'/src/host'); import bed
from bed import *
khz=round(float([l for l in open('/proc/cpuinfo') if 'MHz' in l][0].split(':')[1])*1000)
T=f'clocksource=tsc tsc=reliable tsc_early_khz={khz}'
V={'as now':('max','clocksource=acpi_pm tsc=unstable'),'Nehalem':('Nehalem',T),'as now 2':('max','clocksource=acpi_pm tsc=unstable'),'Nehalem 2':('Nehalem',T)}
def cpu(pid): f=open(f'/proc/{pid}/stat').read().rsplit(')',1)[1].split(); return (int(f[11])+int(f[12]))/os.sysconf('SC_CLK_TCK')
for n,c in V.items():
    bed.CPU,bed.CLOCK=c; p=Pair(f'/run/pair/{n.replace(" ","")}','laptop'); p.world.wait_agent(); p.target.wait_agent(); ok=p.wait_online(300)
    a=cpu(p.target.p.pid); o=p.target.sh('systemctl is-system-running --wait >/dev/null; cat /proc/uptime; cat /sys/devices/system/clocksource/clocksource0/current_clocksource; ps -eo time,comm --sort=-time | head -4 | tr "\\n" " "',200)[1]
    d0=p.target._ga('guest-get-time')-p.world._ga('guest-get-time'); b=cpu(p.target.p.pid); print(n,'online',ok,f'| processor time to online {a:.0f} s, to the end of the start {b:.0f} s |',o.replace('\n',' '),f'| clock against the world {d0/1e9:.2f} s',flush=True)
    t=time.time(); u=cpu(p.target.p.pid); time.sleep(40); print('    idle: ',round(100*(cpu(p.target.p.pid)-u)/(time.time()-t)),'% of a core;  clock against the world after 40 s:',round((p.target._ga('guest-get-time')-p.world._ga('guest-get-time'))/1e9,2),flush=True); p.kill()
