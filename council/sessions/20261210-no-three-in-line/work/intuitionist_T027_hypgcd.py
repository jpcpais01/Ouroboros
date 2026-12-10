# Max non-axis gcd for single modular hyperbolas H_k and for hyperbola pairs H_k1 u H_k2 on {1..p-1}^2.
import numpy as np, sys, random
from math import isqrt, sqrt
def H(p,k): return [(x, (k*pow(x,-1,p))%p) for x in range(1,p)]
def maxgcd(P):
    P=np.array(P); dx=np.abs(P[:,0][:,None]-P[:,0][None,:]); dy=np.abs(P[:,1][:,None]-P[:,1][None,:])
    g=np.gcd(dx,dy); g[(dx==0)|(dy==0)]=0; return int(g.max())
random.seed(2)
for p in map(int, sys.argv[1:]):
    singles=[maxgcd(H(p,k)) for k in random.sample(range(1,p),6)]
    pairs=[]
    for _ in range(6):
        k1,k2=random.sample(range(1,p),2); pairs.append(maxgcd(H(p,k1)+H(p,k2)))
    print(f"p={p} sqrt(2n)={sqrt(2*(p-1)):.1f} single H_k maxgcd={singles} pair maxgcd={pairs}")
