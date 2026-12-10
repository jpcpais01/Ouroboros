"""VISIONARY T027: is the q=3 twin death (C-067) already a CAP-SET death?
Every F_3-affine line {a, a+v, a+2v} of AG(2k,3) = (F_3^k)^2 is contained in an F_3(t)-line of the twin box B_k
(differences v, 2v are F_3-proportional).  So a twin no-three set is a cap of AG(2k,3).  Here: SAT for
  exactly 2 points per row (g fixed) and per column (f fixed)  +  no affine F_3-line (cap)      [mode cap]
  + optionally <=2 on each 'constant-slope' full line g = c f + d, c in F_3                        [mode capfull]
Usage: python3 -I visionary_T027_q3cap.py k mode timeout_s"""
import sys, itertools, threading
import numpy as np
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
k=int(sys.argv[1]); mode=sys.argv[2]; TO=float(sys.argv[3])
n=3**k; N=n*n
vec=np.array(list(itertools.product(range(3),repeat=k)))      # index -> F_3^k vector
idx={tuple(v):i for i,v in enumerate(vec)}
def pid(f,g): return f*n+g
pool=IDPool(start_from=N+1); cl=[]
def var(f,g): return pid(f,g)+1
for g in range(n):
    cl+=CardEnc.equals([var(f,g) for f in range(n)],2,vpool=pool,encoding=EncType.seqcounter).clauses
for f in range(n):
    cl+=CardEnc.equals([var(f,g) for g in range(n)],2,vpool=pool,encoding=EncType.seqcounter).clauses
# cap: for every unordered pair {a,b}, c=-a-b ; each line counted 3 times -> dedupe
pts=[(f,g) for f in range(n) for g in range(n)]
lines=set()
for (f1,g1),(f2,g2) in itertools.combinations(pts,2):
    f3=idx[tuple((-vec[f1]-vec[f2])%3)]; g3=idx[tuple((-vec[g1]-vec[g2])%3)]
    lines.add(tuple(sorted([pid(f1,g1),pid(f2,g2),pid(f3,g3)])))
for L in lines: cl.append([-(p+1) for p in L])
nfull=0
if mode=='capfull':
    for c in range(3):
        for d in range(n):
            L=[var(f, idx[tuple((c*vec[f]+vec[d])%3)]) for f in range(n)]
            cl+=CardEnc.atmost(L,2,vpool=pool,encoding=EncType.seqcounter).clauses; nfull+=1
s=Cadical153(bootstrap_with=cl)
timer=threading.Timer(TO,s.interrupt); timer.start()
r=s.solve_limited(expect_interrupt=True); timer.cancel()
print(f"q=3 k={k} n={n} mode={mode}: AG lines {len(lines)}, extra full lines {nfull}, result",
      {True:'SAT',False:'UNSAT',None:'TIMEOUT'}[r])
if r:
    m=set(x for x in s.get_model() if 0<x<=N); S=[((x-1)//n,(x-1)%n) for x in m]; print("points (f,g):",sorted(S))
