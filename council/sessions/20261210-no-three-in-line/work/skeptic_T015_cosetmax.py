# SKEPTIC T015: exact max size of a no-three-in-line subset of a torus line (affine graph y = a x + b mod n,
# all a, b), versus the proven bound 2*(|u1|+|u2|) <= 2*floor(sqrt(2n)), u = shortest (l1) nonzero vector of
# the lattice {(x,y): y = a x mod n}.
import itertools, math, sys
def col(p,q,r): return (q[0]-p[0])*(r[1]-p[1])==(q[1]-p[1])*(r[0]-p[0])
def maxsub(P):
    best=[0]; P=list(P); N=len(P)
    bad=[[set() for _ in range(N)] for _ in range(N)]
    for i,j,k in itertools.combinations(range(N),3):
        if col(P[i],P[j],P[k]): bad[i][j].add(k); bad[i][k].add(j); bad[j][k].add(i)
    def rec(i,ch,forb):
        if len(ch)+(N-i)<=best[0]: return
        if i==N: best[0]=max(best[0],len(ch)); return
        if i not in forb:
            nf=set(forb)
            for c in ch: nf|=bad[min(c,i)][max(c,i)]
            rec(i+1,ch+[i],nf)
        rec(i+1,ch,forb)
    rec(0,[],set()); return best[0]
def l1short(n,a):
    return min(abs(t)+abs(s) for t in range(0,n+1) for s in range(-n,n+1) if (t or s) and (s-a*t)%n==0)
for n in range(5,int(sys.argv[1])+1):
    worst=0; arg=None; bmax=0
    for a in range(n):
        u=l1short(n,a); 
        for b in range(n):
            m=maxsub([(x,(a*x+b)%n) for x in range(n)])
            assert m<=2*u, (n,a,b,m,u)
            if m>worst: worst=m; arg=(a,b,u)
    print(f"n={n}: max over torus lines y=ax+b of max no-3-in-line subset = {worst} at (a,b,|u|_1)={arg};  2*floor(sqrt(2n))={2*math.isqrt(2*n)}",flush=True)
