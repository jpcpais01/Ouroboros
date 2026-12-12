# Explicit constants for Theorem L: tau_k, c0, and the thresholds t_L(N) for r=1 (and r=0.25,4).
import math
from scipy.optimize import minimize_scalar
phi=(1+5**.5)/2
tau=[1.0]
for k in range(1,60): tau.append(math.log(1+tau[-1]/phi))
print("phi^k tau_k:",[round(phi**k*tau[k],4) for k in (0,1,2,3,5,10,20,40)],"  c0=1-phi/2=%.5f"%(1-phi/2))
def tau_lam(lam,t):
    x=lam
    for _ in range(t): x=math.log(1+x/phi)
    return x
def log_bound(N,M,t,mode):
    wF=min(1,M/N*phi); wM=wF/(M/N*phi)
    Xf=phi*min(N,phi*M)   # = wF N + wM M
    assert abs(Xf-(wF*N+wM*M))<1e-9*Xf
    base=math.log(N+M)
    if mode=='c0': return base+1-(1-phi/2)*phi**(-t)*Xf
    if mode=='tau': return base+1-tau[t]*Xf
    if mode=='opt':  # optimise starting weight lam in exp(lam*w - tau_t(lam) Xf), w=max(wF,wM)=1 for worst ancestor
        f=lambda ll: math.exp(ll)*1.0 - tau_lam(math.exp(ll),t)*Xf
        r=minimize_scalar(f,bounds=(-12,4),method='bounded')
        return base+r.fun
def thresh(N,M,mode):
    t=0
    while log_bound(N,M,t,mode)<math.log(0.5): t+=1   # first t where bound >=1/2; P(T<=t')<=1/2 for t'<t
    return t
print("N   r   log_phi(N)  lower bounds t (P(T_MRCA<=t)<=1/2 for all t<value): c0 | tau | opt  ; log_phi(min(N,phi M))-log_phi ln(N+M)-3.88")
for r in (1.0,0.25,4.0):
    for N in (10**2,10**3,10**4,10**5,10**6,10**9,10**12):
        M=int(r*N)
        lp=math.log(min(N,phi*M))/math.log(phi)
        print("%8d %.2f %6.2f | %d %d %d | %.2f"%(N,r,math.log(N)/math.log(phi),thresh(N,M,'c0'),thresh(N,M,'tau'),thresh(N,M,'opt'),
              lp-math.log(math.log(N+M))/math.log(phi)+math.log(.5*phi*(1-phi/2))/math.log(phi)))
print("log_phi(c0*phi/2)=",math.log((1-phi/2)*phi/2)/math.log(phi), " log_phi(2/c0)=",math.log(2/(1-phi/2))/math.log(phi))
