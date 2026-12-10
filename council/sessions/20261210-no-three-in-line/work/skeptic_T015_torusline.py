# SKEPTIC T015: max over all lines of the torus Z_n^2 of |S ∩ line| for known 2n-configurations,
# against the proven bound 2*floor(sqrt(2n)) (Minkowski + "each u-line holds <= 2 points").
import sys, math, random
sys.argv=[sys.argv[0]]
from scholar_T010_flammenkamp import CONF, decode
def torus_lines(n):
    # lines {alpha x + beta y = gamma mod n} with gcd(alpha,beta,n)=1, as point sets
    seen=set()
    for al in range(n):
        for be in range(n):
            if math.gcd(math.gcd(al,be),n)!=1: continue
            for ga in range(n):
                L=frozenset((x,y) for x in range(n) for y in range(n) if (al*x+be*y-ga)%n==0)
                if len(L)==n and L not in seen: seen.add(L); yield L
for name,s in CONF.items():
    n,P=decode(s); S=set(P)
    m=max(len(S&L) for L in torus_lines(n))
    print(f"{name}: n={n} max |S ∩ torus line| = {m}   bound 2*floor(sqrt(2n)) = {2*math.isqrt(2*n)}")
