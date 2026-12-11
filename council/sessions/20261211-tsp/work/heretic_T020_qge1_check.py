"""HERETIC T020: check of Lemma q>=1.  For a Hamiltonian cycle H on n vertices and terminals s,t on it,
z = H - 1/2(s a1 + s bk + t am + t b1) + 1/2(a1 bk + am b1)   (a1,bk = H-neighbours of s; am,b1 = H-neighbours of t)
(or z = H - st if s,t adjacent) is a point of the s-t path LP: deg 1 at s,t, 2 elsewhere,
z(delta S) >= 1 for s-t separating S, >= 2 otherwise.  Exact (Fractions), all n<=11, all positions of t."""
from fractions import Fraction as Fr
import itertools
bad=0;tot=0
for n in range(3,12):
    for j in range(1,n//2+1):          # s=0, t=j on the cycle 0..n-1
        w={}
        def add(a,b,v):
            if a==b: return
            k=(min(a,b),max(a,b)); w[k]=w.get(k,Fr(0))+v
        for i in range(n): add(i,(i+1)%n,Fr(1))
        s,t=0,j
        if j==1 : add(0,1,Fr(-1))
        elif n-j==1: add(0,j,Fr(-1))
        else:
            a1,bk,am,b1=1,n-1,j-1,j+1
            for v in (a1,bk): add(s,v,Fr(-1,2))
            for v in (am,b1): add(t,v,Fr(-1,2))
            add(a1,bk,Fr(1,2)); add(am,b1,Fr(1,2))
        assert all(v>=0 for v in w.values())
        deg=[sum(v for (a,b),v in w.items() if i in (a,b)) for i in range(n)]
        ok=all(deg[i]==(1 if i in (s,t) else 2) for i in range(n))
        for mask in range(1,2**n-1):
            if not mask&1: continue   # S contains s=0 (complement symmetric)... but need also sets without s,t
            cut=sum(v for (a,b),v in w.items() if ((mask>>a)&1)!=((mask>>b)&1))
            need=1 if not (mask>>t)&1 else 2
            if cut<need: ok=False
        tot+=1; bad+=(not ok)
print("instances",tot,"violations",bad)
