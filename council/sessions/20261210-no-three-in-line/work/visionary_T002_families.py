# Which line families alone kill fully-symmetric configs? Only lines whose normal (A,B) has max(|A|,|B|)<=h
# (plus optionally all lines through the centre) are checked.  Count surviving star matchings.
import sys
from math import gcd
def line(p,q):
    A=q[1]-p[1]; B=p[0]-q[0]; g=gcd(A,B); A//=g; B//=g
    if A<0 or (A==0 and B<0): A,B=-A,-B
    return (A,B,A*p[0]+B*p[1])
def star(a,b):
    return list({(sx*a,sy*b) for sx in(1,-1) for sy in(1,-1)}|{(sx*b,sy*a) for sx in(1,-1) for sy in(1,-1)})
def count(n,h,origin,cap=10**6):
    O=list(range(1,n,2)); m=len(O); cnt=[0]
    def ok(l): return max(abs(l[0]),abs(l[1]))<=h or (origin and l[2]==0)
    def add(pts,new,L):
        L=set(L); pts=list(pts)
        for p in new:
            seen=set()
            for q in pts:
                l=line(p,q)
                if not ok(l): continue
                if l in L or l in seen: return None
                seen.add(l)
            L|=seen; pts.append(p)
        return pts,L
    def rec(free,pts,L,loops):
        if cnt[0]>=cap: return
        if not free: cnt[0]+=1; return
        a=free[0]; cands=free[1:]
        if m%2==1 and loops==0: cands=[a]+cands
        for b in cands:
            r=add(pts,star(a,b),L)
            if r is None: continue
            rec([x for x in free if x!=a and x!=b],r[0],r[1],loops+(a==b))
    rec(O,[],set(),0); return cnt[0]
h=int(sys.argv[1]); origin=sys.argv[2]=='1'; N=int(sys.argv[3])
print("h=",h,"origin=",origin)
for n in range(2,N+1,2): print(n,count(n,h,origin),flush=True)
