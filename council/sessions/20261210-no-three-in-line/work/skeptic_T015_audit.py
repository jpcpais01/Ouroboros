# SKEPTIC T015: independent audit of (i) VISIONARY T014 exact E[T] = r(n) N3(n) in the uniform 2-regular model,
# (ii) CRAFTSMAN T012 P2: Phi(S) >= B_Phi(n) for every 2-regular S.  Exhaustive over all 2-regular n x n 0/1 matrices.
import itertools, math, sys
from math import comb, gcd
def BPhi(n):
    from sympy import totient
    def LB(d):
        t=0
        for s in range(d):
            R=2*len(range(s,n,d)); q,r=divmod(R,d); t+=r*comb(q+1,2)+(d-r)*comb(q,2)
        return t
    return sum(int(totient(d))*max(0,LB(d)-2*n) for d in range(2,n))
def N3(n): return 2*sum((gcd(a,b)-1)*(n-a)*(n-b) for a in range(1,n) for b in range(1,n))
def ET(n):
    D=comb(2*n,3)-2*n*(2*n-2)+2*n; return D/(comb(n,3)**2*6)*N3(n)
def mats(n):
    # rows: choose 2-subsets, column sums exactly 2
    pairs=list(itertools.combinations(range(n),2))
    cnt=[0]*n; rows=[]
    def rec(i):
        if i==n:
            yield list(rows); return
        rem=n-i
        for (a,b) in pairs:
            if cnt[a]<2 and cnt[b]<2:
                cnt[a]+=1;cnt[b]+=1;rows.append((a,b))
                # feasibility: each column needs 2-cnt more, total must equal 2*(rem-1)
                if all(2-c<=rem-1 for c in cnt):
                    yield from rec(i+1)
                rows.pop();cnt[a]-=1;cnt[b]-=1
    yield from rec(0)
def stats(rows):
    P=[(x,y) for y,(a,b) in enumerate(rows) for x in (a,b)]
    T=0
    for p,q,r in itertools.combinations(P,3):
        if (q[0]-p[0])*(r[1]-p[1])==(q[1]-p[1])*(r[0]-p[0]): T+=1
    Phi=0
    for p,q in itertools.combinations(P,2):
        dx,dy=abs(p[0]-q[0]),abs(p[1]-q[1])
        if dx and dy: Phi+=gcd(dx,dy)-1
    return T,Phi
if __name__=='__main__':
  for n in range(4,int(sys.argv[1])+1):
      M=0;sT=0;minPhi=10**9;Z=0;minPhiSol=10**9;viol=0;B=BPhi(n)
      for rows in mats(n):
          T,Phi=stats(rows);M+=1;sT+=T;minPhi=min(minPhi,Phi)
          if Phi<B: viol+=1
          if T==0: Z+=1;minPhiSol=min(minPhiSol,Phi)
      print(f"n={n} M={M} Z={Z} meanT={sT/M:.6f} formula={ET(n):.6f} B_Phi={B} min_Phi(2reg)={minPhi} min_Phi(sol)={minPhiSol} violations={viol}",flush=True)
