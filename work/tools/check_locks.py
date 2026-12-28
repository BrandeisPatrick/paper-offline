# Flags edits to locked pages and to old log lines. Run by GitHub after every push (.github/workflows/locks.yml), or by hand: python3 work/tools/check_locks.py
# plan/LOCKED.txt: "SHA256  path" locks a whole file, "SHA256  path#rules" locks a checkpoint page from its Question up to its Result,
# "moved OLD NEW" carries a lock over to a new file name, the text stays the same to the letter; "retired PATH" lets a replaced page in log/old/ leave the current files (history keeps it),
# "accepted COMMIT  reason" excuses one commit that changed an old log line (never a change of LOCKED.txt itself). The file may only grow.
# Limits: it catches slips, not somebody who wants to cheat. It can't know who made a new version or an "accepted" line, so it only prints them.
import hashlib,os,re,subprocess,sys
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True,check=True).stdout.strip())
git=lambda *a: subprocess.run(['git',*a],capture_output=True)
sha=lambda b: hashlib.sha256(b).hexdigest()
LOCK='plan/LOCKED.txt'; GROW=[LOCK,'log/journal.md','log/runs.md','log/decisions.md']; PARTS=['Question','Prediction','Test','Pass rule','Result','Decision','Next']; bad=[]; notes=[]
def rules(b):
    m=re.search(rb'^## Question\n.*?(?=^## Result$)',b,re.M|re.S); return m[0] if m else b''
locked={}; gone={}; accepted=set()
for l in open(LOCK):
    w=l.split()
    if not w or w[0]=='#': continue
    if w[0]=='accepted': accepted.add(w[1]); notes.append('excused: '+l.strip()); continue
    if w[0]=='moved':
        if w[1] in locked and w[2] not in locked and not w[2].startswith('log/old/'): locked[w[2]]=locked.pop(w[1]); notes.append(l.strip())
        else: bad.append(f'{LOCK}: "{l.strip()}" fits no locked page, or the new name is taken')
        continue
    if w[0]=='retired':
        if w[1].startswith('log/old/') and w[1] in locked: gone[w[1]]=locked.pop(w[1])
        else: bad.append(f'{LOCK}: "{l.strip()}": only a replaced page in log/old/ can be retired')
        continue
    if w[1] in locked: bad.append(f'{w[1]} has a second line in {LOCK}; first carry the old version over with a "moved" line, such as plan/GOAL.md to plan/GOAL-v1.md')
    locked.setdefault(w[1],w[0])
for name,want in locked.items():
    p,part=(name.split('#')+[''])[:2]
    if not os.path.exists(p): bad.append(f'{p} is locked and gone'); continue
    b=open(p,'rb').read()
    if sha(rules(b) if part=='rules' else b)!=want: bad.append(f'{name} is locked and was changed')
for name,want in gone.items():
    past=git('log','--format=%H','--diff-filter=AM','HEAD','--',name).stdout.decode().split()
    if os.path.exists(name): bad.append(f'{name} is retired but still here')
    elif not any(sha(git('show',f'{c}:{name}').stdout)==want for c in past): bad.append(f'{name} is retired but the history does not hold it')
for d in ('plan','plan/goal','plan/design','log/old'):
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        n=f'{d}/{f}'
        if n==LOCK or os.path.isdir(n): continue
        if n not in locked: bad.append(f'{n} has no line in {LOCK}')
        if d=='plan' and re.search(r'-v\d+\.',f): notes.append(f'{n} is an earlier version, so a newer one counts: log/decisions.md must hold Pat\'s yes')
for f in sorted(os.listdir('checkpoints')):
    if f=='README.md': continue
    t=open('checkpoints/'+f).read(); m=re.search(r'^\*\*Status:\*\* (\w+)',t,re.M)
    if not m: bad.append(f'checkpoints/{f} has no readable status line ("**Status:** word")')
    elif m[1]!='proposed' and f'checkpoints/{f}#rules' not in locked: bad.append(f'checkpoints/{f} is no longer "proposed" but its rules are not locked')
    if re.findall(r'^#+ (.*)$',t,re.M)[1:]!=PARTS: bad.append(f'checkpoints/{f} must have exactly these parts: '+', '.join(PARTS))
if git('rev-parse','--is-shallow-repository').stdout.strip()==b'true': bad.append('only part of the history is here, so old log lines could not be checked')
grew=lambda old,new: new==old or new.startswith(old if old.endswith(b'\n') or not old else old+b'\n')
def holds(old,new): it=iter(new.splitlines()); return all(l in it for l in old.splitlines())       # after a merge: every old line is still there, in order
for row in git('rev-list','--reverse','--parents','HEAD').stdout.decode().splitlines():
    c,*parents=row.split(); ok=any(c.startswith(a) for a in accepted if len(a)>=7)
    for p in parents:
        for f in GROW:
            if ok and f!=LOCK: continue
            old=git('show',f'{p}:{f}'); new=git('show',f'{c}:{f}')
            if old.returncode==0 and (new.returncode or not (holds if len(parents)>1 else grew)(old.stdout,new.stdout)): bad.append(f'commit {c[:7]} changed or removed old lines of {f}')
for f in GROW:                                   # also before a commit
    old=git('show',f'HEAD:{f}')
    if old.returncode==0 and not (os.path.exists(f) and grew(old.stdout,open(f,'rb').read())): bad.append(f'old lines of {f} are changed or removed, not committed yet')
before=os.environ.get('BEFORE','').strip()
if before.strip('0') and git('merge-base','--is-ancestor',before,'HEAD').returncode: bad.append('the history was rewritten: the state before this push is no longer part of it')
for n in notes: print('NOTE:',n)
for b in bad: print('FLAG:',b)
print(f'{len(locked)} locked pages, {len(GROW)} files that may only grow:','nothing flagged' if not bad else f'{len(bad)} flagged. Undo the edit or ask Pat (AGENTS.md, "Against drift").'); sys.exit(bool(bad))
