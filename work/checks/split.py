# Draws which kinds of fault go to build, gate and final. DESIGN.md section 7. Usage: split.py CATALOGUE.json SEED_HEX > split.json
# CATALOGUE: list of {id, family, person, facts:[close to the cause], repairs:[pattern+setting], twin: id or null}. Only kinds that passed every check.
import json,random,sys,itertools
def differs(a,b):
    """Truly different: another repair, and less than half of the facts shared."""
    A,B=set(a['facts']),set(b['facts']); share=len(A&B)/max(1,len(A|B))
    return share<.5 and (a['person'] or b['person'] or not set(a['repairs'])&set(b['repairs']))
def draw(cat,seed,need=((10,10,20),(3,3,10)),tries=20000):
    r=random.Random(seed); rep=[k for k in cat if not k['person']]; per=[k for k in cat if k['person']]; fam=sorted({k['family'] for k in rep}); why={}
    if len(rep)<sum(need[0]) or len(per)<sum(need[1]): return None,f'too few kinds: {len(rep)} repairable and {len(per)} person-needed'
    for t in range(tries):
        R=rep[:]; r.shuffle(R); R=R[:sum(need[0])]; P=per[:]; r.shuffle(P); P=P[:sum(need[1])]; only=set(r.sample(fam,min(3,len(fam)))); own=[k for k in R if k['family'] in only]; rest=[k for k in R if k['family'] not in only]
        if len(own)<10 or len(own)>need[0][2]: why['families']=why.get('families',0)+1; continue
        n=need[0][2]-len(own); fin=own+rest[:n]; build=rest[n:n+need[0][0]]; gate=rest[n+need[0][0]:]
        if len(build)<need[0][0] or len(gate)<need[0][1]: why['sizes']=why.get('sizes',0)+1; continue
        mine=[k for k in P if k['family'] in only]; others=[k for k in P if k['family'] not in only]      # a family kept for the final test keeps its person-needed kinds there too
        if len(mine)>need[1][2] or len(others)<need[1][0]+need[1][1]: why['person-needed families']=why.get('person-needed families',0)+1; continue
        pb,pg,pf=others[:need[1][0]],others[need[1][0]:need[1][0]+need[1][1]],mine+others[need[1][0]+need[1][1]:]
        if any(not differs(f,b) for f in fin for b in build) or any(not differs(f,b) for f in pf for b in pb): why['too alike']=why.get('too alike',0)+1; continue
        return dict(build=[k['id'] for k in build+pb],gate=[k['id'] for k in gate+pg],final=[k['id'] for k in fin+pf],families_only_in_final=sorted(only),kinds_from_them=len(own),draws_needed=t+1),None
    return None,f'no draw meets the rules: {why}'
if __name__=='__main__':
    if sys.argv[1]=='--try':
        # made-up signatures: how alike may kinds be before no draw works?
        g=random.Random(1); sizes=dict(A=8,B=5,C=6,D=7,E=6,F=3,G=4,H=7,I=2)
        for shared in (0,.1,.2,.3,.4):
            ok=0; n=0
            for s in range(20):
                cat=[]; i=0
                for f,m in sizes.items():
                    for j in range(m):
                        near=j and g.random()<shared; cat.append(dict(id=f'{f}{j}',family=f,person=False,facts=cat[-1]['facts'] if near else [f'{f}{j}a',f'{f}{j}b',f'{f}x'],repairs=cat[-1]['repairs'] if near else [f'{f}{j}r'],twin=None))
                cat+=[dict(id=f'P{j}',family='ACCDDEEEFGHHPPPPPBC'[j],person=True,facts=[f'p{j}'],repairs=[],twin=None) for j in range(19)]
                d,w=draw(cat,s,tries=3000); ok+=d is not None; F={k['id']:k['family'] for k in cat}
                assert not d or not {F[i] for i in d['build']+d['gate']}&set(d['families_only_in_final']),'leak'; n+=d['draws_needed'] if d else 0
            print(f'neighbours that are alike: {shared:.0%}   split found in {ok} of 20, on average after {n//max(ok,1)} draws')
    else:
        d,w=draw(json.load(open(sys.argv[1])),sys.argv[2]); print(json.dumps(d,indent=1)) if d else sys.exit(w)
