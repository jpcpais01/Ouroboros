# Skeptic T031: exact enumeration of all 2^r coin prefixes at j=20, r=26 (argmax), independent check of the
# renewal identity Phi_j(2^r)=E[e(c_r/3^j) phi(j-K_r)] and of Craftsman's coherent share C=E[e(c_r/3^j);K_r>=j].
import numpy as np, math
j=20; r=26; M=3**j; AM=64
# phi(m)=Phi_m(1) and Phi_j(2^r) by direct band recursion over s in [-AM*j, r]
lo=-AM*j; hi=r; F=np.ones(hi-lo+1,complex)
phis={0:1.0}
for k in range(1,j+1):
    Mk=3**k; P=2*3**(k-1); n=hi-lo+1
    ph=np.empty(n); v=pow(2,lo%P,Mk)
    for i in range(n): ph[i]=v/Mk; v=(2*v)%Mk
    E=np.exp(2j*np.pi*ph); G=np.zeros(n,complex)
    for a in range(1,AM+1):
        G[a:]+=2.0**-a*E[:n-a]*F[:n-a]
    F=G; phis[k]=F[0-lo]
Phi=F[r-lo]
h=13
def enum(nb):
    # all words of nb bits: K and c' with c'=sum over ones 3^(i-1) 2^(nb-pos)
    K=np.zeros(1,np.int64); c=np.zeros(1,object)
    Ks=[0]; cs=[0]
    for b in range(nb):
        Ks=[x for x in Ks for _ in (0,1)]; 
        cs=[cc*2 + (bit*3**Kk) for cc,Kk in zip([y for y in cs for _ in (0,1)],[x for x in Ks]) for bit in ()] if False else None
        break
    return None
# simpler: build arrays with python ints mod M
def words(nb):
    Ks=np.zeros(1,np.int64); cs=np.zeros(1,np.int64)
    p3=np.array([pow(3,k,M) for k in range(nb+1)],np.int64)
    for b in range(nb):
        K0=Ks; c0=(2*cs)%M
        Ks=np.concatenate([K0,K0+1]); cs=np.concatenate([c0,(c0+p3[K0])%M])
    return Ks,cs
Kp,cp=words(h); Ks,cs=words(r-h)
p3=np.array([pow(3,k,M) for k in range(r+1)],np.int64)
two=pow(2,r-h,M)
tot=0j; C=0j
phiarr=np.array([phis[max(j-K,0)] if j-K>0 else 1.0 for K in range(r+1)])
for i in range(len(Kp)):
    c=((cp[i]*two)%M + (p3[Kp[i]]*cs)%M)%M
    K=Kp[i]+Ks
    e=np.exp(2j*np.pi*c/M)
    tot+=np.sum(e*phiarr[K]); C+=np.sum(e[K>=j])
tot/=2**r; C/=2**r
from math import comb
P=sum(comb(r,k) for k in range(j,r+1))/2**r
print(f"Phi_j(2^r) band = {Phi:.10e} |.|={abs(Phi):.6e}")
print(f"RHS enumeration = {tot:.10e}  diff={abs(tot-Phi):.2e}")
print(f"C={C:.6e} |C|j/P={abs(C)*j/P:.3f}  |Phi|j/P={abs(Phi)*j/P:.2f}  |R|/|C|={abs(Phi-C)/abs(C):.1f}  P={P:.3e}")
