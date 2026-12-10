"""VISIONARY T036: k=2. Is there a cap in AG(4,3)=(F_3^2)^2 of size >= m with <=2 points on every coset of
A (rows), B (columns), C (diagonals y-x=d)?  usage: python3 -I visionary_T036_cap17.py m"""
import sys, itertools, numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
m=int(sys.argv[1]); k=2; n=9
vec=np.array(list(itertools.product(range(3),repeat=k))); idx={tuple(v):i for i,v in enumerate(vec)}
def var(f,g): return f*n+g+1
pool=IDPool(start_from=n*n+1); cl=[]
for d in range(n):
    for L in ([var(d,g) for g in range(n)],[var(f,d) for f in range(n)],[var(f, idx[tuple((vec[f]+vec[d])%3)]) for f in range(n)]):
        cl+=CardEnc.atmost(L,2,vpool=pool,encoding=EncType.seqcounter).clauses
pts=[(f,g) for f in range(n) for g in range(n)]; lines=set()
for (f1,g1),(f2,g2) in itertools.combinations(pts,2):
    f3=idx[tuple((-vec[f1]-vec[f2])%3)]; g3=idx[tuple((-vec[g1]-vec[g2])%3)]
    lines.add(tuple(sorted([var(f1,g1),var(f2,g2),var(f3,g3)])))
for L in lines: cl.append([-p for p in L])
cl+=CardEnc.atleast(list(range(1,n*n+1)),m,vpool=pool,encoding=EncType.seqcounter).clauses
s=Cadical153(bootstrap_with=cl); r=s.solve()
print(f"cap with <=2 per A,B,C coset, size>={m}:", 'SAT' if r else 'UNSAT')
if r: print(sorted(((x-1)//n,(x-1)%n) for x in s.get_model() if 0<x<=n*n))
