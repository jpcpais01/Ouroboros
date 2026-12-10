# VISIONARY T002: fully D4-symmetric 2n configurations (n even) <-> "star matchings".
# Doubled centered coords: grid points = odd integers in [-(n-1), n-1]^2.
# A D4-symmetric 2n-config = union of stars {(+-a,+-b),(+-b,+-a)} over a perfect matching
# of O={1,3,...,n-1} (one loop {a,a} allowed iff |O| odd). Count those with no 3 collinear.
import sys
from math import gcd
def line(p,q):
    A=q[1]-p[1]; B=p[0]-q[0]; g=gcd(A,B); A//=g; B//=g
    if A<0 or (A==0 and B<0): A,B=-A,-B
    return (A,B,A*p[0]+B*p[1])
def star(a,b):
    s={(sx*a,sy*b) for sx in(1,-1) for sy in(1,-1)}|{(sx*b,sy*a) for sx in(1,-1) for sy in(1,-1)}
    return list(s)
def solve(n,maxsol=10**9):
    O=list(range(1,n,2)); m=len(O); sols=[]
    def add(pts,new,L):
        L=set(L); pts=list(pts)
        for p in new:
            seen=set()
            for q in pts:
                l=line(p,q)
                if l in L or l in seen: return None
                seen.add(l)
            L|=seen; pts.append(p)
        return pts,L
    def rec(free,pts,L,loops,M):
        if len(sols)>=maxsol: return
        if not free: sols.append(list(M)); return
        a=free[0]
        cands=[b for b in free[1:]]
        if m%2==1 and loops==0: cands=[a]+cands
        for b in cands:
            r=add(pts,star(a,b),L)
            if r is None: continue
            nf=[x for x in free if x!=a and x!=b]
            rec(nf,r[0],r[1],loops+(a==b),M+[(a,b)])
    rec(O,[],set(),0,[])
    return sols
for n in range(2,int(sys.argv[1])+1,2):
    s=solve(n)
    print(n,len(s),s[:2],flush=True)
