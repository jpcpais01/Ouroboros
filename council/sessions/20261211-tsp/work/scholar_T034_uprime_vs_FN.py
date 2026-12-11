# SCHOLAR T034: a point of the VISIONARY's class U' (T030) whose support contains the prism as a subgraph.
# So Theorem U' is not a corollary of Fonlupt-Naddef (GTSP(G)=subtour(G) iff no prism/pyramid/Theta minor).
# Exact arithmetic for feasibility and tight sets; float LP (HiGHS) only for hull membership, then an exact check of the law.
from fractions import Fraction as Fr
from itertools import combinations, permutations
import numpy as np
from scipy.optimize import linprog
V = ['u','p','q1','q2','P','Q1','Q2']           # S1={p,q1,q2}, S2={P,Q1,Q2}; children of S1: {p}, {q1,q2}
h, q = Fr(1,2), Fr(1,4)
x = {('u','p'):h, ('u','q1'):q, ('u','q2'):q, ('u','P'):h, ('u','Q1'):q, ('u','Q2'):q,
     ('p','q1'):h, ('p','q2'):h, ('q1','q2'):Fr(1), ('P','Q1'):h, ('P','Q2'):h, ('Q1','Q2'):Fr(1),
     ('p','P'):h, ('q1','Q1'):q, ('q2','Q2'):q}
def w(a,b): return x.get((a,b), x.get((b,a), Fr(0)))
def cut(S): return sum(w(a,b) for a in S for b in V if b not in S)
assert all(cut([v])==2 for v in V)
tight=[]; mn=None
for k in range(2,len(V)-1):
    for S in combinations(V,k):
        c=cut(S); mn=c if mn is None else min(mn,c)
        if c==2 and 'u' not in S: tight.append(S)
print("degrees 2: ok; min cut over proper sets:", mn, " tight sets avoiding u:", tight)
# prism subgraph: triangles p q1 q2 and P Q1 Q2, matching pP, q1Q1, q2Q2
prism=[('p','q1'),('p','q2'),('q1','q2'),('P','Q1'),('P','Q2'),('Q1','Q2'),('p','P'),('q1','Q1'),('q2','Q2')]
print("prism is a subgraph of supp(x):", all(w(a,b)>0 for a,b in prism))
# Hamiltonian cycles of the support
E=list(x.keys()); idx={e:i for i,e in enumerate(E)}
def eid(a,b): return idx.get((a,b), idx.get((b,a)))
cycles=set()
for perm in permutations(V[1:]):
    cyc=['u']+list(perm)
    es=[eid(cyc[i],cyc[(i+1)%7]) for i in range(7)]
    if None in es: continue
    cycles.add(frozenset(es))
cycles=sorted(cycles, key=sorted)
A=np.zeros((len(E),len(cycles)))
for j,c in enumerate(cycles):
    for i in c: A[i,j]=1
b=np.array([float(x[e]) for e in E])
res=linprog(np.zeros(len(cycles)), A_eq=np.vstack([A,np.ones(len(cycles))]), b_eq=np.append(b,1.0), bounds=(0,None), method='highs')
print("Hamiltonian cycles in support:", len(cycles), " LP status:", res.status, res.message)
if res.status==0:
    lam=[Fr(v).limit_denominator(64) for v in res.x]
    ok = sum(lam)==1 and all(sum(lam[j] for j,c in enumerate(cycles) if i in c)==x[E[i]] for i in range(len(E)))
    print("exact law (denominators <=64) reproduces x:", ok)
    for j,l in enumerate(lam):
        if l>0: print("  ", l, sorted(E[i] for i in cycles[j]))
