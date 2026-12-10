"""VISIONARY T036: k=2 (V=F_3^2, V^2=AG(4,3)).  (a) max cap with <=2 points on every coset of the
three subspaces A={(x,0)}, B={(0,y)}, C={(x,x)} (rows, columns, diagonals y-x=d);
(b) min number of 3-term APs (affine F_3-lines inside S) over 2-plexes (exactly 2 per coset of A,B,C)."""
import itertools, numpy as np
from pysat.formula import WCNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.examples.rc2 import RC2
k=2; n=9
vec=np.array(list(itertools.product(range(3),repeat=k))); idx={tuple(v):i for i,v in enumerate(vec)}
def var(f,g): return f*n+g+1
fams=[]
for d in range(n):
    fams.append([var(d,g) for g in range(n)]); fams.append([var(f,d) for f in range(n)])
    fams.append([var(f, idx[tuple((vec[f]+vec[d])%3)]) for f in range(n)])
pts=[(f,g) for f in range(n) for g in range(n)]; lines=set()
for (f1,g1),(f2,g2) in itertools.combinations(pts,2):
    f3=idx[tuple((-vec[f1]-vec[f2])%3)]; g3=idx[tuple((-vec[g1]-vec[g2])%3)]
    lines.add(tuple(sorted([var(f1,g1),var(f2,g2),var(f3,g3)])))
lines=sorted(lines)
# (a)
pool=IDPool(start_from=n*n+1); w=WCNF()
for L in fams:
    for c in CardEnc.atmost(L,2,vpool=pool,encoding=EncType.seqcounter).clauses: w.append(c)
for L in lines: w.append([-p for p in L])
for p in range(1,n*n+1): w.append([p],weight=1)
r=RC2(w); m=r.compute(); print("(a) max cap with <=2 per A,B,C coset:", sum(1 for x in m if 0<x<=n*n and x>0))
# (b)
pool=IDPool(start_from=n*n+1); w=WCNF(); y={}
for L in fams:
    for c in CardEnc.equals(L,2,vpool=pool,encoding=EncType.seqcounter).clauses: w.append(c)
for L in lines:
    t=pool.id(('l',)+L); w.append([-p for p in L]+[t]); w.append([-t],weight=1)
r=RC2(w); m=r.compute(); S=[x for x in m if 0<x<=n*n]
print("(b) min #AP-lines inside a 2-plex:", r.cost, " example S:", sorted(((x-1)//n,(x-1)%n) for x in S))
