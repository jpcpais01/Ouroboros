"""SKEPTIC T016:
(1) Direct check of Bugeaud-Kim Thm 3.4 (rep(s) <= sqrt10-3/2 = 1.66228 for every Sturmian s): r(n) = n + min{s+P : maximal
    periodic window [s,s+L) of period P with L-P >= n}; report min_{n in [nlo,nhi]} r(n)/n for random slopes/intercepts.
(2) Theorem S for dx+1 (d=5): T(x)=x/2 or (5x+1)/2 on Z_(2). Criterion n > (log2 d -1)(i+P) + log2(b(|x|+2)) at the first
    repeat of a length-n factor (i<i'=i+P) must give x_i = r_W = c_W/(2^P-d^m), c_W = sum d^(m-1-l) 2^(k_l)."""
import numpy as np, math, random
from fractions import Fraction as Fr
def word(a,r,N):
    k=np.arange(N+1); z=np.floor(k*a+r); return (z[1:]-z[:-1]).astype(np.int8)
def rep_profile(u,nlo,nhi):
    N=len(u); g=np.full(N+1,10**9)
    for q in range(1,N//2+1):
        eq=(u[:-q]==u[q:]).astype(np.int8)
        d=np.diff(np.concatenate([[0],eq,[0]])); st=np.nonzero(d==1)[0]; en=np.nonzero(d==-1)[0]
        for s,e in zip(st,en):
            n=e-s   # L-P
            if s+q < g[n]: g[n]=s+q
    g=np.minimum.accumulate(g[::-1])[::-1]       # g(n)=min over windows with L-P>=n
    ns=np.arange(nlo,nhi+1); r=ns+g[ns]
    assert (r<N).all()
    return (r/ns).min()
random.seed(3)
a_bk=(10**.5-2)/3; phi=(1+5**.5)/2
cases=[("BK word",a_bk,(1/3-a_bk)%1),("golden,rho=0",1/phi**2,0.0),("theta,rho=0",math.log(2)/math.log(3),0.0)]
cases+= [(f"random {j}",random.random(),random.random()) for j in range(25)]
worst=0
for name,a,r in cases:
    v=rep_profile(word(a,r,9000),400,2600); worst=max(worst,v)
    print(f"{name:14s} alpha={a:.5f} rho={r:.5f}: min_(400<=n<=2600) r(n)/n = {v:.5f}",flush=True)
print("max over cases of min r(n)/n:",round(worst,5)," Bugeaud-Kim bound sqrt10-3/2 =",10**.5-1.5)
# (2) Theorem S for 5x+1
d=5; Ld=math.log2(d)
def T5(x): return x/2 if x.numerator%2==0 else (d*x+1)/2
fires=bad=0
for t in range(300):
    b=random.choice(range(1,300,2)); x=Fr(random.randint(-10**6,10**6),b); b=x.denominator
    v=[];xs=[];y=x
    for _ in range(260): xs.append(y); v.append(y.numerator%2); y=T5(y)
    for n in range(1,120):
        seen={}; hit=None
        for k in range(len(v)-n+1):
            f=tuple(v[k:k+n])
            if f in seen: hit=(seen[f],k); break
            seen[f]=k
        if hit is None: break
        i,ip=hit; P=ip-i
        if n > (Ld-1)*ip + math.log2(b*(abs(float(x))+2)):
            fires+=1; W=v[i:ip]; ones=[k for k,c in enumerate(W) if c]; m=len(ones)
            c=sum(d**(m-1-l)*2**k for l,k in enumerate(ones)); D=2**P-d**m
            if xs[i]!=Fr(c,D): bad+=1
print(f"5x+1 Theorem S: criterion fired {fires} times, wrong {bad}")
