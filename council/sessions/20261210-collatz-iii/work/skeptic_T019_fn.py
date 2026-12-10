# f_n(c): fraction of residues N mod 2^n with N, N+c NOT balanced-merged by time n
# (equal value AND equal odd count at some k<=n), for the map T_d(x) = (3x+d)/2 (odd), x/2 (even).
# Computed on true integers N in [2^n*K, 2^n*(K+1)) for two different blocks K to confirm
# it is a function of N mod 2^n only, and compared between d=+1 and d=-1.
import sys
def T(x,d): return (3*x+d)//2 if x&1 else x//2
def merged(N,c,n,d):
    a,b,ma,mb=N,N+c,0,0
    for k in range(n+1):
        if a==b and ma==mb: return True
        ma+=a&1; mb+=b&1; a=T(a,d); b=T(b,d)
    return False
def f(n,c,d,K):
    M=1<<n; base=M*K
    return sum(not merged(base+r,c,n,d) for r in range(M))/M
out=[]
for n in (8,10,12,14):
    for c in (1,2,3,5,7,12):
        p1=f(n,c,+1,7); p1b=f(n,c,+1,123); m1=f(n,c,-1,7); m1b=f(n,c,-1,123)
        out.append((n,c,p1,p1b,m1,m1b))
        print(f"n={n:2d} c={c:2d}  3x+1: {p1:.6f} {p1b:.6f}   3x-1: {m1:.6f} {m1b:.6f}  {'EQUAL' if p1==p1b==m1==m1b else 'DIFF'}")
