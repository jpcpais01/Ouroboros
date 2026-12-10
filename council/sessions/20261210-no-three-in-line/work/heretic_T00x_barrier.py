# HERETIC idea round: "short-slope barrier".
# For prime p, choose a with v != a*u (mod p) for all primitive (u,v), |u|,|v|<=K.
# P = {(x, a x mod p)} U {(x, a x + c mod p)}, c != 0: exactly 2 per row and column.
# Check: (1) <=2 points on every line whose primitive direction has max(|u|,|v|)<=K;
#        (2) report the smallest direction height carrying a collinear triple.
import sys, math
from collections import defaultdict
def primes(lo,hi):
    return [q for q in range(max(2,lo),hi) if all(q%r for r in range(2,int(q**.5)+1))]
def dirs(K):
    D=[]
    for u in range(0,K+1):
        for v in range(-K,K+1):
            if (u,v)==(0,0) or math.gcd(u,abs(v))!=1: continue
            if u==0 and v<0: continue
            D.append((u,v))
    return D
def best_a(p):
    # largest K such that some a avoids all directions of height <=K; return (K,a)
    best=(0,None)
    for a in range(1,p):
        K=1
        while True:
            bad=any(u%p and (v-a*u)%p==0 for (u,v) in dirs(K))
            if bad: break
            K+=1
            if K>p: break
        if K-1>best[0]: best=(K-1,a)
    return best
def triple_heights(P):
    # for each line with >=3 points, record height of its primitive direction
    S=set(P); hs=[]
    pts=sorted(P)
    lines=defaultdict(set)
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            (x1,y1),(x2,y2)=pts[i],pts[j]
            u,v=x2-x1,y2-y1; g=math.gcd(abs(u),abs(v)); u//=g; v//=g
            if u<0 or (u==0 and v<0): u,v=-u,-v
            lines[(u,v,v*x1-u*y1)].update([pts[i],pts[j]])
    return sorted(max(abs(k[0]),abs(k[1])) for k,s in lines.items() if len(s)>=3)
for p in primes(int(sys.argv[1]),int(sys.argv[2])):
    K,a=best_a(p)
    res=None
    for c in range(1,p):
        P=[(x,(a*x)%p) for x in range(p)]+[(x,(a*x+c)%p) for x in range(p)]
        hs=triple_heights(P)
        if res is None or (hs[0] if hs else 10**9)>res[1]: res=(c,hs[0] if hs else None,len(hs))
        if not hs: break
    print(f"p={p:3d} K={K:2d} a={a:3d} sqrt(p/2)={math.sqrt(p/2):5.2f} best c={res[0]}: min triple-line height={res[1]} (#bad lines {res[2]})")
