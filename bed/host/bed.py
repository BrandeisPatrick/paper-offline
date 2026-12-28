# Controls one pair of emulated machines from inside the container. Talks over the QEMU guest agent, never over the tested network.
import json,socket,subprocess,time,base64,os,secrets
class Sock:
    def __init__(s,path,timeout=60):
        end=time.time()+timeout
        while True:
            try: s.s=socket.socket(socket.AF_UNIX); s.s.connect(path); break
            except OSError:
                if time.time()>end: raise
                time.sleep(.1)
        s.buf=b''
    def send(s,o): s.s.sendall(json.dumps(o).encode()+b'\n')
    def line(s,timeout):
        end=time.time()+timeout
        while b'\n' not in s.buf:
            left=end-time.time()
            if left<=0: raise TimeoutError
            s.s.settimeout(left)
            try: d=s.s.recv(65536)
            except socket.timeout: raise TimeoutError
            if not d: raise ConnectionError('closed')
            s.buf+=d
        l,s.buf=s.buf.split(b'\n',1); return l
class VM:
    def __init__(s,name,disk,run,net,mem,extra_args=(),cmdline='',kernel='/bed/vmlinuz',loadvm=None,smp=2):
        s.name=name; s.run=run; s.log=f'{run}/{name}.console'
        nic='e1000' if name!='world' else 'virtio-net-pci'
        a=['qemu-system-x86_64','-accel','tcg,thread=multi,tb-size=512','-cpu','max','-smp',str(smp),'-m',str(mem),'-nodefaults','-no-user-config','-display','none','-machine','pc',
           '-kernel',kernel,'-append',f'root=/dev/vda rw console=ttyS0 quiet systemd.show_status=0 random.trust_cpu=on mitigations=off tsc=reliable {cmdline}',
           '-drive',f'file={disk},if=none,id=d0,cache=unsafe,discard=unmap','-device','virtio-blk-pci,drive=d0,addr=0x5',
           '-netdev',net,'-device',f'{nic},netdev=n0,id=nic0,addr=0x3,mac={"52:54:00:77:00:01" if name=="world" else "52:54:00:12:34:56"}',
           '-device','virtio-serial-pci,addr=0x6','-chardev',f'socket,path={run}/{name}.qga,server=on,wait=off,id=qga','-device','virtserialport,chardev=qga,name=org.qemu.guest_agent.0',
           '-qmp',f'unix:{run}/{name}.qmp,server=on,wait=off','-serial',f'file:{s.log}','-device','virtio-rng-pci,addr=0x7','-rtc','base=2026-12-28T12:00:00,clock=vm',*extra_args]
        if loadvm: a+=['-loadvm',loadvm]
        s.p=subprocess.Popen(a,stderr=open(f'{run}/{name}.err','w')); s.qmp=Sock(f'{run}/{name}.qmp'); s.qmp.line(60); s.q('qmp_capabilities'); s.ga=Sock(f'{run}/{name}.qga')
    def q(s,cmd,timeout=600,**k):
        s.qmp.send({'execute':cmd,**({'arguments':k} if k else {})})
        while True:
            r=json.loads(s.qmp.line(timeout))
            if 'return' in r: return r['return']
            if 'error' in r: raise RuntimeError(r['error'])
    def hmp(s,c): return s.q('human-monitor-command',**{'command-line':c})
    def _ga(s,cmd,args=None,timeout=60):
        s.ga.send({'execute':cmd,**({'arguments':args} if args else {})})
        while True:
            l=s.ga.line(timeout).lstrip(b'\xff')
            if not l.strip(): continue
            r=json.loads(l)
            if 'return' in r: return r['return']
            raise RuntimeError(r)
    def wait_agent(s,timeout=600):
        end=time.time()+timeout
        while time.time()<end:
            n=secrets.randbits(31)
            try:
                s.ga.send({'execute':'guest-sync','arguments':{'id':n}}); t=time.time()+1.5
                while time.time()<t:
                    l=s.ga.line(max(.05,t-time.time())).lstrip(b'\xff')
                    if l.strip() and json.loads(l).get('return')==n: return True
            except (TimeoutError,ValueError): pass
            if s.p.poll() is not None: raise RuntimeError(f'{s.name} died: '+open(f'{s.run}/{s.name}.err').read()[-800:])
        raise TimeoutError(f'{s.name}: no agent')
    def sh(s,cmd,timeout=120,stdin=None):
        """Runs a shell command as root. Returns (exit code, output). For the harness only; the model never gets this."""
        a={'path':'/bin/sh','arg':['-c',cmd],'capture-output':True}
        if stdin is not None: a['input-data']=base64.b64encode(stdin.encode()).decode()
        pid=s._ga('guest-exec',a)['pid']; end=time.time()+timeout; d=.05
        while time.time()<end:
            r=s._ga('guest-exec-status',{'pid':pid})
            if r['exited']: return r.get('exitcode',-1),(base64.b64decode(r.get('out-data',''))+base64.b64decode(r.get('err-data',''))).decode('utf-8','replace')
            time.sleep(d); d=min(d*1.5,1)
        return 124,'(timeout)'
    def kill(s):
        if s.p.poll() is None: s.p.kill(); s.p.wait()
class Pair:
    def __init__(s,run,target='laptop',loadvm=None,mem=1024):
        os.makedirs(run,exist_ok=True); s.run=run
        for n in ('world',target):
            if not os.path.exists(f'{run}/{n}.qcow2'): subprocess.run(['qemu-img','create','-q','-f','qcow2','-b',f'/bed/{n}.qcow2','-F','qcow2',f'{run}/{n}.qcow2'],check=True)
        s.world=VM('world',f'{run}/world.qcow2',run,f'stream,id=n0,server=on,addr.type=unix,addr.path={run}/net.sock',384,cmdline='net.ifnames=0 systemd.unit=world.target',loadvm=loadvm,smp=1)
        s.target=VM(target,f'{run}/{target}.qcow2',run,f'stream,id=n0,server=off,reconnect=1,addr.type=unix,addr.path={run}/net.sock',mem,loadvm=loadvm)
    def set_code(s):
        c=secrets.token_hex(16); s.world.sh(f'mkdir -p /run/world; echo {c} > /run/world/code'); return c
    def online(s,timeout=25):
        """Check 1 of 5: a fresh code only the outside server knows, fetched over a secure connection and logged outside."""
        c=s.set_code(); n=secrets.token_hex(8)
        rc,out=s.target.sh(f'curl -sS --max-time {timeout} https://api.bigmodel.test/code/{n}',timeout+15)
        rl,log=s.world.sh(f'grep -c \'"tls": true.*"/code/{n}"\' /run/world/requests.log'); return rc==0 and out.strip()==c and log.strip()=='1', out.strip()[:200]
    def kill(s): s.target.kill(); s.world.kill()
