# Skeptic T017: (1) Heretic Lemma D worst-case recursion; (2) Intuitionist Lemma W step 2: c_1 independent of lambda; (3) shift in G(c)
import numpy as np, math, itertools
phi=(1+5**.5)/2; ln2=math.log(2)
# (1) Lemma D: ν_F'=min(ν_F+ν_M-ln2,Λ), ν_M'=ν_F-ln2 (equality = worst case by monotonicity); also random start >=3 and also ν_M(0)>ν_F(0)
worst=0; viol=0
rng=np.random.default_rng(1)
for Lam in [5,8,12,20,40,80,160,1000]:
    V=phi**3*ln2
    k1b=math.ceil(math.log(phi**2*Lam/V,phi))+1
    for trial in range(300):
        nF,nM=rng.uniform(3,Lam),rng.uniform(3,Lam)
        nF=min(nF,Lam); nM=min(nM,Lam)
        k=0
        while True:
            if nF>=Lam-1e-12 and nM>=Lam-ln2-1e-12: break
            nF,nM=min(nF+nM-ln2,Lam),nF-ln2; k+=1
            if k>500: viol+=1;break
        # lemma says reached by k1+1 with k1<=k1b
        worst=max(worst,k-(k1b+1))
print("LemmaD: violations",viol,"max(k - (k1bound+1)) =",worst)
# (2) Lemma W step2: y_{n+1}=1-exp(-L y_n), y_0=1-e^{-lam}; n* first with h.y>theta0; check min coordinate of y_{n*+2} over b
def run(r,delta,bs):
    L=np.array([[1,r],[1/r,0]]); h=np.array([1,r/phi]); ell=max(1+r,1/r); hmin=h.min()
    th0=2*delta*hmin/(phi*ell)
    out=[]
    for b in bs:
        lam=1/b; y=np.full(2,1-math.exp(-lam)); n=0
        while h@y<=th0:
            y=1-np.exp(-L@y); n+=1
        ns=n
        y2=1-np.exp(-L@(1-np.exp(-L@y)*0+0)) if False else None
        yy=1-np.exp(-L@y); yy=1-np.exp(-L@yy)
        out.append((b,ns,yy.min(), ns-math.log(b,phi-delta)))
    return out
for r in [0.25,1,4]:
    o=run(r,0.05,[2,10,1e2,1e3,1e4,1e6,1e9,1e12])
    print("r",r,"min c1(b)=%.4f"%min(x[2] for x in o),"max(n*-log_{phi-d} b)=%.3f"%max(x[3] for x in o))
# (3) G(c): perturbed recursion with shift (eta,eta) vs (2eta,eta)
eta=0.1
def test(shift):
    # worst-case equality dynamics l_F'=l_F+l_M-eta, l_M'=l_F-eta ; lt=l-shift obeys unperturbed?
    import numpy as np
    lF,lM=1.0,1.0
    sF,sM=shift
    ok=True
    for _ in range(10):
        lF2,lM2=lF+lM-eta,lF-eta
        # unperturbed on tilde
        tF,tM=lF-sF,lM-sM
        if (lF2-sF)<(tF+tM)-1e-12 or (lM2-sM)<tF-1e-12: ok=False
        lF,lM=lF2,lM2
    return ok
print("shift (eta,eta) obeys unperturbed recursion:",test((eta,eta)),"; shift (2eta,eta):",test((2*eta,eta)))
