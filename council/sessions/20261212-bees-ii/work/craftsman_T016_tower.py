# Craftsman T016 (C2): tower MGF of the Poisson two-type martingale limit W (r=1) and its Legendre / Bahadur-Rao tail.
# a_F(phi s)=e^{a_F(s)}-1+e^{a_M(s)}-1 ; a_M(phi s)=e^{a_F(s)}-1 ; a_F(s)~s, a_M(s)~s/phi (E_F W=1, E_M W=1/phi).
import numpy as np
from scipy.optimize import brentq
phi=(1+5**.5)/2
def a_of(s,k=60):
    """returns (aF,aM) at s (array ok); start at s/phi^k with second-order corrected seed"""
    s0=np.asarray(s,float)/phi**k
    A=s0.copy(); B=s0/phi
    for _ in range(k):
        eA=np.expm1(A); eB=np.expm1(B)
        A,B=eA+eB,eA
    return A,B
def derivs(s,h=1e-3):
    f=lambda u:a_of(u)[0]
    a0=f(s);ap=f(s*(1+h));am=f(s*(1-h))
    d1=(ap-am)/(2*s*h); d2=(ap-2*a0+am)/(s*h)**2
    return a0,d1,d2
def legendre(x):
    def g(s):
        with np.errstate(all='ignore'):
            v=derivs(s)[1]
        return 1e300 if not np.isfinite(v) else v-x
    s=brentq(g,1e-6,2.5,xtol=1e-13)
    a0,d1,d2=derivs(s)
    return s,s*x-a0,d2
def br_neglogP(x):
    s,L,v=legendre(x)
    return L+np.log(s*np.sqrt(2*np.pi*v)),s,L
if __name__=="__main__":
    exact={2:1.74,3:2.65,5:4.55,8:7.82,10:10.06,12:12.5,15:16.13,20:22.56}
    for x in [2,3,5,8,10,15,20,40,80,160,320,1000]:
        n,s,L=br_neglogP(x)
        print(f"x={x:5d} s*={s:.4f} Lambda*={L:.3f} BR -lnP={n:.3f}  exact={exact.get(x,float('nan'))}  Lambda*/x={L/x:.4f}")
