# SKEPTIC T017: audit of C-060. Brute-force count of permutations of [n] with no 3 collinear points (i,sigma(i)),
# compared with OEIS A179040 as used in scholar_T015_perm_lowertail.py; and brute-force E[T] for small n.
import itertools, math, sys
def col(p,q,r):
    return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])==0
def count_free(n):
    cnt=0
    pts=[]
    used=[False]*n
    def rec(i):
        nonlocal cnt
        if i==n: cnt+=1; return
        for y in range(n):
            if used[y]: continue
            P=(i,y); ok=True
            for a in range(len(pts)):
                for b in range(a+1,len(pts)):
                    if col(pts[a],pts[b],P): ok=False;break
                if not ok: break
            if ok:
                used[y]=True; pts.append(P); rec(i+1); pts.pop(); used[y]=False
    rec(0); return cnt
A179040 = [1,1,2,4,18,56,272,1000,6080,33644,214024]
for n in range(1,11):
    c=count_free(n); print(n,c,A179040[n],"OK" if c==A179040[n] else "MISMATCH"); sys.stdout.flush()
# E[T] brute force over all permutations, n<=8
def ET_brute(n):
    tot=0
    for s in itertools.permutations(range(n)):
        P=[(i,s[i]) for i in range(n)]
        tot+=sum(1 for a,b,c in itertools.combinations(P,3) if col(a,b,c))
    return tot/math.factorial(n)
sys.path.insert(0,'.')
from math import gcd
def n3_distinct(n):
    tot=0
    for a in range(1,n):
        for b in range(-(n-1),n):
            if b==0 or gcd(a,abs(b))!=1: continue
            for s in range(2,n):
                if a*s>n-1 or abs(b)*s>n-1: break
                tot+=(n-a*s)*(n-abs(b)*s)*(s-1)
    return tot
for n in range(3,9):
    print("ET",n,ET_brute(n),n3_distinct(n)/(n*(n-1)*(n-2)))
