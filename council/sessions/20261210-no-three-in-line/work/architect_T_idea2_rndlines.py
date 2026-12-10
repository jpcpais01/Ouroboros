"""ARCHITECT idea round 2: fair random baseline for the dispersion test. For random 2-regular S (two random
permutations, sigma(y)!=tau(y)), t_lines(g) = number of non-axis lines through g (g not in S) with >=2 points of S
(lines, not pairs, as for solutions where every line has <=2). Prints mean, Var/mean, P(t=0), Poisson e^-mu."""
import random, math, sys
sys.path.insert(0,".")
from collections import defaultdict
from architect_T_idea2_saturation import dirkey, random2reg
rng=random.Random(11)
def tl(n,P):
    Ps=set(P); ts=[]
    for gx in range(n):
        for gy in range(n):
            if (gx,gy) in Ps: continue
            d=defaultdict(int)
            for x,y in P:
                if x!=gx and y!=gy: d[dirkey(x-gx,y-gy)]+=1
            ts.append(sum(1 for c in d.values() if c>=2))
    mu=sum(ts)/len(ts); v=sum((t-mu)**2 for t in ts)/len(ts)
    return mu,v/mu,sum(1 for t in ts if t==0)/len(ts)
print(" n | rnd(lines): mu  Var/mu  P(t=0)  Poisson")
for n in [12,20,28,40,52]:
    r=[tl(n,random2reg(n,rng)) for _ in range(6)]
    mu=sum(x[0] for x in r)/6; print(f"{n:3d} | {mu:6.2f} {sum(x[1] for x in r)/6:6.3f} {sum(x[2] for x in r)/6:8.4f} {math.exp(-mu):8.4f}",flush=True)
