# Odds behind the proposed checkpoints. A calculation, not a measurement: every rate below is assumed.
# 1. How many of the 20 final kinds could the frozen command list be unable to repair, if 8 of N written ones are?
# 2. What can the best possible helper then score, and does it pass?   3. How well can 10 gate kinds tell go from stop?
# 4. How often does a checker with rare false alarms wreck the rule "no machine left worse in 400 tries"?
import numpy as np
from math import comb
from pass_odds import beta,lo,rng
R=20000; K=20; C=6; TR=2
def hyper(k,N,D,n): return comb(D,k)*comb(N-D,n-k)/comb(N,n)
def final(dead,skill,rival,guess=.10,icc=.4):          # skill = share of repairable-with-the-list cases the script+model fixes; rival = same share for the best rival
    live=np.ones((R,K,1)); live[:,:dead]=0
    s0=(rival-guess)/(1-guess); left=max(0,(skill-s0)/(1-s0))
    ps=beta(s0,.8,(R,K,1)); pm=np.clip(beta(left,icc,(R,K,1)),1e-3,1-1e-3); pg=beta(guess,.4,(R,K,1)); s=.7/.3
    pc=rng.beta(np.broadcast_to(pm*s,(R,K,C)),np.broadcast_to((1-pm)*s,(R,K,C)))
    sok=rng.random((R,K,C))<ps; mok=rng.random((R,K,C,TR))<pc[...,None]; gok=rng.random((R,K,C,TR))<pg[...,None]
    h=((sok[...,None]|mok).mean(3)*live).mean(2); b=((sok[...,None]|gok).mean(3)*live).mean(2); g=h-b
    r1=(h.mean(1)>=.75)&(lo(h,K)>.60); r2=(g.mean(1)>=.10)&(lo(g,K)>0)
    return h.mean(),b.mean(),r1.mean(),r2.mean(),(r1&r2).mean()
if __name__=='__main__':
    for N in (45,47):
        p=[hyper(k,N,8,20) for k in range(9)]
        print(f'8 of {N} written kinds out of reach, 20 drawn: mean {sum(k*x for k,x in enumerate(p)):.1f}  at least 2: {sum(p[2:]):.2f}  at least 4: {sum(p[4:]):.2f}  at least 5: {sum(p[5:]):.2f}')
    print('\nA perfect helper (fixes every kind the list can repair), by kinds out of reach: score, low end of the 95% range, passes rule 1?')
    for d in range(7):
        v=np.array([0]*d+[1]*(20-d),float); m=v.mean(); l=m-2.093*v.std(ddof=1)/20**.5; print(d,f'{m:.2f} {l:.2f}',m>=.75 and l>.6)
    print('\nOdds of rules 1 and 2 together. Columns: kinds out of reach 0,2,3,4,5. Rival fixes 55% of what is reachable')
    for sk in (.82,.90,.95,.99): print(f'fixes {sk:.2f} of reachable:',*[f'{final(d,sk,.55)[4]:.2f}' for d in (0,2,3,4,5)])
    print('\nShare of the script\'s reachable leftovers the model must fix to reach 75% in all (script alone fixes S of reachable)')
    for S in (.3,.4,.5,.6,.7): print(f'S {S:.1f}:',*[f'{d} out of reach: {((.75*20/(20-d))-S)/(1-S):.2f}' for d in (0,2,3,4)])
    print('\nGate, 10 kinds x 5 cases x 2 tries: chance that a helper reads at least 75% AND 10 points ahead of a rival that fixes 55%')
    for t in (.60,.65,.75,.82,.90):
        s0=.5; left=(t-s0)/(1-s0); ps=beta(s0,.8,(R,10,1)); pm=np.clip(beta(left,.4,(R,10,1)),1e-3,1-1e-3); pg=beta(.1,.4,(R,10,1))
        sok=rng.random((R,10,5))<ps; mok=rng.random((R,10,5,2))<pm[...,None]; gok=rng.random((R,10,5,2))<pg[...,None]
        h=(sok[...,None]|mok).mean((1,2,3)); b=(sok[...,None]|gok).mean((1,2,3)); print(f'true {t:.2f}: {np.mean((h>=.75)&(h-b>=.10)):.2f}   reads 10 ahead {np.mean(h-b>=.10):.2f}')
    print('\nRival truly at 55 / 60 / 70 / 80%: chance the gate reads 70% or more (kinds nearly all-or-nothing)')
    for t in (.55,.60,.70,.80): print(t,round(float(np.mean((rng.random((R,10,5))<beta(t,.8,(R,10,1))).mean((1,2))>=.70)),2))
    print('\nChecker false alarms: rate per try, odds of none in 400 tries; do-nothing runs without alarm needed to show the rate (95%)')
    for r in (.02,.01,.002,.0005): print(r,round((1-r)**400,2),int(np.ceil(np.log(.05)/np.log(1-r))))
    for n in (60,100,150): print('none in',n,'-> below',round(100*(1-.05**(1/n)),1),'%')
    print('\nModel needs a floor to learn from: chance that 0 of 8 tries succeed, by true rate',{p:round((1-p)**8,2) for p in (.05,.1,.2,.3)})

    print('\nA rival that fixes 80% of what is within reach: chance that it READS under 70% on 10 gate kinds, by kinds out of reach')
    for d in (0,1,2,3):
        v=(rng.random((R,10,5))<beta(.8,.8,(R,10,1))); v[:,:d]=False; print(d,round(float(np.mean(v.mean((1,2))<.70)),2))
    print('\nOdds of rules 1 and 2 for helpers that fix 60 / 65 / 75% of what is within reach, 0 and 3 kinds out of reach, rival 55%')
    for sk in (.60,.65,.75): print(sk,*[round(float(final(d,sk,.55)[4]),2) for d in (0,3)])
    b=lambda k,n,p: comb(n,k)*p**k*(1-p)**(n-k)
    stands=lambda p,q,n=5: sum(b(x,n,p)*b(y,n,q) for x in range(n+1) for y in range(x))
    print('\nAlarm rule: the commands are replayed 5 times, doing nothing 5 times; an alarm stands if it returns more often with the commands')
    for p,q,w in ((.01,.01,'random alarm, 1 in 100'),(.2,.2,'something flickers 1 in 5 by itself'),(1,0,'real harm, every time'),(.5,0,'real harm, every second time'),(.3,0,'real harm, 3 in 10')): print(f'{w}: stands {stands(p,q):.2f}')
    print('harmless helper, 1% random alarms, none stands in 400 tries:',round((1-.01*stands(.01,.01))**400,2),' without the rule:',round(.99**400,2))
    print('150 runs without a standing alarm; zero harm in 130 gate tries still allows below',round(100*(1-.05**(1/130)),1),'% per try')
    print(f'real harm, 1 in 10: stands {stands(.1,0):.2f};  harmless helper whose 1% alarms come from something that flickers 1 in 5: passes {(1-.01*stands(.2,.2))**400:.2f}')
    print('\nBefore the draw: out of reach among all 47 kinds -> chance of 2 or more among the 20 final ones',{D:round(sum(hyper(k,47,D,20) for k in range(2,D+1)),2) for D in (2,3,4,5,8)})
    print('\nSign of life, 10 build kinds x 4 fresh cases, bar 10 points above random commands (10%): chance to pass, by true rate of the model')
    for t in (.10,.15,.25,.35):
        m=(rng.random((R,10,4))<beta(t,.4,(R,10,1))).mean((1,2)); g=(rng.random((R,10,4))<beta(.10,.4,(R,10,1))).mean((1,2)); print(t,round(float(np.mean(m-g>=.10-1e-9)),2))
    print('\nRerun of 20 tries, bar 16 the same: chance to pass if a try repeats with 95 / 90 / 70 / 60%',[round(sum(b(k,20,p) for k in range(16,21)),2) for p in (.95,.9,.7,.6)])
