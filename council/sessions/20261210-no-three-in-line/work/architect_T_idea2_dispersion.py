"""ARCHITECT idea round 2: dispersion index Var(t)/E(t) of the non-axis secant multiplicity t(g), g not in S,
for database 2n solutions vs random 2-regular sets (same n). Poisson = 1; < 1 means shadows under-dispersed
(board covered more evenly than Poisson), the hypothesis behind the coverage strategy for Lemma X.
Usage: python3 -I architect_T_idea2_dispersion.py known_solutions"""
import sys, random
from collections import defaultdict
sys.path.insert(0,'.')
from architect_T_idea2_saturation import decode, tail_stats, random2reg
rng=random.Random(7)
by=defaultdict(list)
for l in open(sys.argv[1],encoding='latin-1').read().split():
    n,P=decode(l); by[n].append(P)
def disp(n,P):
    mu,_,cp=tail_stats(n,P); ts=[len(v) for v in cp.values()]
    v=sum((t-mu)**2 for t in ts)/len(ts); return mu,v/mu
print(" n | sol: mu  Var/mu (mean over cfgs) | rnd: mu  Var/mu")
for n in [12,16,20,24,28,32,36,40,52]:
    S=rng.sample(by[n],min(6,len(by[n])))
    a=[disp(n,P) for P in S]; b=[disp(n,random2reg(n,rng)) for _ in range(6)]
    f=lambda L,i: sum(x[i] for x in L)/len(L)
    print(f"{n:3d} | {f(a,0):6.2f} {f(a,1):6.3f} ({len(a)}) | {f(b,0):6.2f} {f(b,1):6.3f}",flush=True)
