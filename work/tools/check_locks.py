# Flags edits to locked pages and to old log lines. Run by GitHub after every push (.github/workflows/locks.yml), or by hand: python3 work/tools/check_locks.py
# plan/LOCKED.txt: "SHA256  path" locks a whole file, "SHA256  path#rules" locks a checkpoint page from its Question up to its Result,
# "accepted COMMIT  reason" excuses one commit that changed an old log line. The file itself may only grow.
import hashlib,os,re,subprocess,sys
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True,check=True).stdout.strip())
git=lambda *a: subprocess.run(['git',*a],capture_output=True)
sha=lambda b: hashlib.sha256(b).hexdigest()
LOCK='plan/LOCKED.txt'; GROW=[LOCK,'log/journal.md','log/runs.md','log/decisions.md']; bad=[]
def rules(b):
    m=re.search(rb'^## Question\n.*?(?=^## Result$)',b,re.M|re.S); return m[0] if m else b''
locked={}; accepted=set()
for l in open(LOCK):
    w=l.split()
    if not w or w[0]=='#': continue
    if w[0]=='accepted': accepted.add(w[1]); continue
    if w[1] in locked: bad.append(f'{w[1]} has a second line in {LOCK}; a changed page needs a new file name, such as -v2')
    locked.setdefault(w[1],w[0])
for name,want in locked.items():
    p,part=(name.split('#')+[''])[:2]
    if not os.path.exists(p): bad.append(f'{p} is locked and gone'); continue
    b=open(p,'rb').read()
    if sha(rules(b) if part=='rules' else b)!=want: bad.append(f'{name} is locked and was changed')
for d in ('plan/goal','plan/design'):
    for f in sorted(os.listdir(d)):
        if f'{d}/{f}' not in locked: bad.append(f'{d}/{f} has no line in {LOCK}')
for f in sorted(os.listdir('checkpoints')):
    m=re.search(r'^\*\*Status:\*\* *(\w+)',open('checkpoints/'+f).read(),re.M)
    if m and m[1].lower()!='proposed' and f'checkpoints/{f}#rules' not in locked: bad.append(f'checkpoints/{f} is no longer "proposed" but its rules are not locked')
if git('rev-parse','--is-shallow-repository').stdout.strip()==b'true': bad.append('only part of the history is here, so old log lines could not be checked')
def grew(old,new): return new.startswith(old if old.endswith(b'\n') or not old else old+b'\n') or new==old
for c in git('log','--reverse','--no-merges','--format=%H','--',*GROW).stdout.decode().split():
    if any(c.startswith(a) for a in accepted if len(a)>=7): continue
    for f in GROW:
        old=git('show',f'{c}^:{f}'); new=git('show',f'{c}:{f}')
        if old.returncode==0 and (new.returncode or not grew(old.stdout,new.stdout)): bad.append(f'commit {c[:7]} changed or removed old lines of {f}')
for f in GROW:                                   # also before a commit, and after a merge
    old=git('show',f'HEAD:{f}')
    if old.returncode==0 and not (os.path.exists(f) and grew(old.stdout,open(f,'rb').read())): bad.append(f'old lines of {f} are changed or removed, not committed yet')
for b in bad: print('FLAG:',b)
print(f'{len(locked)} locked pages, {len(GROW)} files that may only grow:','nothing flagged' if not bad else f'{len(bad)} flagged. Undo the edit or ask Pat (AGENTS.md, "Against drift").'); sys.exit(bool(bad))
