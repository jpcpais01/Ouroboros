"""VISIONARY T036: audit a k=3 set S (list of (f,g) codes, base-3 digits) against: rows/cols/diag families,
cap (affine F_3-lines), the 4th constant-slope family, and ALL F_3(t)-lines (via det(Q-P,R-P)=0 in F_3[t])."""
import sys, itertools, numpy as np
S=[tuple(map(int,x)) for x in np.load(sys.argv[1])]; k=int(sys.argv[2]); n=3**k
def poly(c): return [(c//3**i)%3 for i in range(k)]
def sub(a,b): return [(x-y)%3 for x,y in zip(a,b)]
def mul(a,b):
    r=[0]*(2*k-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%3
    return r
P=[(poly(f),poly(g)) for f,g in S]
def coll(A,B,C):
    u=(sub(B[0],A[0]),sub(B[1],A[1])); v=(sub(C[0],A[0]),sub(C[1],A[1]))
    return all(x==y for x,y in zip(mul(u[0],v[1]),mul(u[1],v[0])))
def isAP(A,B,C): return all((a+b+c)%3==0 for a,b,c in zip(A[0]+A[1],B[0]+B[1],C[0]+C[1]))
from collections import Counter
fam={c:Counter() for c in 'i012'}
for (f,g),(pf,pg) in zip(S,P):
    fam['i'][f]+=1; fam['0'][g]+=1
    for c in (1,2):
        d=tuple((y-c*x)%3 for x,y in zip(pf,pg)); fam[str(c)][d]+=1
for c in 'i012': print("family",c,"max per coset",max(fam[c].values()),"cosets",len(fam[c]))
ap=sum(isAP(*t) for t in itertools.combinations(P,3)); col=sum(coll(*t) for t in itertools.combinations(P,3))
print(f"|S|={len(S)}  affine-F3 3-APs={ap}  F_3(t)-collinear triples={col}")
