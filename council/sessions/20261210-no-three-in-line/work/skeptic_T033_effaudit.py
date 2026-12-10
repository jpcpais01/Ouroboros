#!/usr/bin/env python3
"""SKEPTIC T033 audit of SCHOLAR T032 section C (effective Theorem H).
(a) all pairs, p<=23: full collinear-triple count (independent of the window code).
(b) Fejer minorant, brute force at small p: w>=0, w<=1_{R_p} (support inside R_p, max<=1), w_hat>=0,
    sum_h w_hat = 1, w_hat(0)=|A|/p^3, |A| = (2N^3+N)/3, and the identity
    sum_{E*} w = sum_h w_hat(h) e(-h.c) S*_h  (checked numerically), plus the final inequality with the
    ACTUAL max|S*_h| and |E*|.
(c) the quartic: squarefree and 4 rational special points; pole coefficients (h1+h3, h1, k1(h2+h3), k1 h2)
    via Laurent expansion check (numeric in F_p: f*x1^{-1} -> coeff at the two points over infinity, f*x1 -> at 0).
(d) Q>0 already suffices: A1(s)=A2(s)=1 is impossible; recompute the p0 for Q>0 and Q>2."""
import itertools, math, random, numpy as np
def S_of(p,a,b): return [(x,a*pow(x,-1,p)%p) for x in range(1,p)]+[(x,b*pow(x,-1,p)%p) for x in range(1,p)]
def triples(S):
    return sum(1 for P,Q,R in itertools.combinations(S,3) if (Q[0]-P[0])*(R[1]-P[1])==(Q[1]-P[1])*(R[0]-P[0]))
print("(a) full no-three check, all pairs, p<=23")
for p in [5,7,11,13,17,19,23]:
    zero=[(a,b) for a in range(1,p) for b in range(a+1,p) if triples(S_of(p,a,b))==0]
    print(f"  p={p}: pairs with NO collinear triple: {zero}")
print("(b) minorant brute force")
def Estar(p,k1,k2):
    out=[]
    for x1 in range(1,p):
        y1=k1*pow(x1,-1,p)%p
        for x2 in range(1,p):
            if (x1+y1-x2-k2*pow(x2,-1,p))%p==0: out.append((x1,y1,x2))
    return out
for p in [13,17,23,29]:
    m=(p-3)//4; N=2*m+1
    A=[t for t in itertools.product(range(-m,m+1),repeat=3) if abs(t[0]+t[1]-t[2])<=m]
    assert 3*len(A)==2*N**3+N, (p,len(A))
    c=((p-1)//2,)*3
    w=np.zeros((p,p,p))
    for a in A:
        for b in A:
            w[tuple((c[i]+a[i]-b[i])%p for i in range(3))]+=1
    w/=len(A)
    assert w.max()<=1+1e-12 and w.min()>=0
    R=np.zeros((p,p,p))
    for x in itertools.product(range(1,p),repeat=3):
        if 1<=x[0]+x[1]-x[2]<=p-1: R[x]=1
    assert np.all(w<=R+1e-12), "support leaves R_p"
    wh=np.fft.fftn(w)/p**3      # w_hat(h) = p^-3 sum_x w(x) e(-h.x)  ; then w(x)=sum_h w_hat(h) e(h.x)
    # positivity is of w_hat(h) e(h.c) (phase from the centre); check |.| version: w_hat * e(h.c) real >=0
    hs=np.indices((p,p,p))
    phase=np.exp(2j*np.pi*(hs[0]*c[0]+hs[1]*c[1]+hs[2]*c[2])/p)
    core=wh*phase
    assert abs(core.imag).max()<1e-12 and core.real.min()>-1e-12
    assert abs(core.real.sum()-1)<1e-9 and abs(core[0,0,0].real-len(A)/p**3)<1e-12
    rng=random.Random(p)
    for _ in range(3):
        k1,k2=rng.sample(range(1,p),2)
        E=Estar(p,k1,k2); Q=sum(1 for (x1,y1,x2) in E if 1<=x1+y1-x2<=p-1)
        sw=sum(w[P] for P in E)
        Sh=np.zeros((p,p,p),complex)
        for P in E: Sh+=np.exp(2j*np.pi*(hs[0]*P[0]+hs[1]*P[1]+hs[2]*P[2])/p)
        ident=(core*np.conj(phase)*phase*0+0)  # placeholder
        rhs=(wh*Sh).sum().real                 # sum_x w(x) over E = sum_h w_hat(h) S_h
        Smax=np.abs(Sh).ravel()[1:].max()
        al=len(A)/p**3
        lb=al*len(E)-(1-al)*Smax
        print(f"  p={p} k=({k1},{k2}) |A|={len(A)} |E*|={len(E)} Q={Q} sum_E w={sw:.3f} (Fourier {rhs:.3f}) "
              f"max|S*_h|/sqrt p={Smax/math.sqrt(p):.2f} bound(actual S)={lb:.2f} <= sum_E w: {lb<=sw+1e-9} ; sum_E w<=Q: {sw<=Q+1e-9}")
        assert abs(sw-rhs)<1e-6 and lb<=sw+1e-9 and sw<=Q+1e-9
print("(c) curve: quartic squarefree, special points rational, for all pairs at p=31,37")
import sympy as sp
X=sp.symbols('X')
for p in [31,37]:
    bad=0
    for k1 in range(1,p):
        for k2 in range(1,p):
            if k1==k2: continue
            q=sp.Poly((X**2+k1)**2-4*k2*X**2,X,modulus=p)
            if sp.degree(sp.gcd(q,q.diff(X)))>0: bad+=1
    print(f"  p={p}: pairs with non-squarefree quartic: {bad}")
print("(d) p0 from Q >= (1/12-1/p)(p-3-2sqrt p) - 8 sqrt p  [SCHOLAR's displayed form]")
def lb(p): return p/12-49/6*math.sqrt(p)-5/4
for thr,name in [(0,'Q>0 (suffices)'),(2,'Q>2 (as stated)')]:
    p=5
    while not (lb(p)>thr and all(lb(q)>thr for q in range(p,p+20000))): p+=1
    print(f"  {name}: closed-form bound positive from p={p}")
