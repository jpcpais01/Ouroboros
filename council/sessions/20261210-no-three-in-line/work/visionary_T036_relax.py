"""VISIONARY T036: which constraints kill the F_3[t] twin at n=9 (k=2)?
Relaxed families on V^2, V=F_3^k:  D_c-cosets (c in {inf,0,1,2}): x=const, y=const, y=x+d, y=-x+d.
Options: dirs = subset of {inf,0,1,2} with 'exactly 2' per coset; cap = no affine F_3-line.
Usage: python3 -I visionary_T036_relax.py k dirs cap(0/1) timeout [out.npy] [sym: neg,swap]"""
import sys, itertools, threading
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
k=int(sys.argv[1]); dirs=sys.argv[2]; cap=int(sys.argv[3]); TO=float(sys.argv[4])
n=3**k; N=n*n
vec=np.array(list(itertools.product(range(3),repeat=k))); idx={tuple(v):i for i,v in enumerate(vec)}
def var(f,g): return f*n+g+1
pool=IDPool(start_from=N+1); cl=[]
def fam(c):
    out=[]
    for d in range(n):
        if c=='i': out.append([var(d,g) for g in range(n)])
        elif c=='0': out.append([var(f,d) for f in range(n)])
        else:
            cc=int(c); out.append([var(f, idx[tuple((cc*vec[f]+vec[d])%3)]) for f in range(n)])
    return out
for c in dirs:
    for L in fam(c): cl+=CardEnc.equals(L,2,vpool=pool,encoding=EncType.seqcounter).clauses
if cap:
    pts=[(f,g) for f in range(n) for g in range(n)]; lines=set()
    for (f1,g1),(f2,g2) in itertools.combinations(pts,2):
        f3=idx[tuple((-vec[f1]-vec[f2])%3)]; g3=idx[tuple((-vec[g1]-vec[g2])%3)]
        lines.add(tuple(sorted([var(f1,g1),var(f2,g2),var(f3,g3)])))
    for L in lines: cl.append([-p for p in L])
sym=sys.argv[6] if len(sys.argv)>6 else ''
neg=lambda c: idx[tuple((-vec[c])%3)]
for f in range(n):
    for g in range(n):
        if 'neg' in sym: cl+=[[-var(f,g),var(neg(f),neg(g))]]
        if 'swap' in sym: cl+=[[-var(f,g),var(g,f)]]
s=Cadical153(bootstrap_with=cl); timer=threading.Timer(TO,s.interrupt); timer.start()
r=s.solve_limited(expect_interrupt=True); timer.cancel()
print(f"k={k} dirs={dirs} cap={cap}:",{True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r])
if r:
    m=[x for x in s.get_model() if 0<x<=N]; S=sorted(((x-1)//n,(x-1)%n) for x in m); print("S=",S)
    if len(sys.argv)>5: np.save(sys.argv[5],np.array(S))
