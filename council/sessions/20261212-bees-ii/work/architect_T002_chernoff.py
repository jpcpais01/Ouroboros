# Rigorous Chernoff/MGF lower bound for T_MRCA (haplodiploid, N females, M=rN males)
# E[e^{theta.d_{k+1}} | d_k] <= exp(Phi(theta).d_k), Phi(tF,tM)=(e^tF-1+r(e^tM-1), (e^tF-1)/r)
# P(D_t(a)=all) <= exp(Phi^t(theta)_start - tF*N - tM*M);  P(T_MRCA<=t) <= (N+M)*min_theta of that.
import numpy as np, math
from scipy.optimize import minimize
phi=(1+5**.5)/2
def Phi(t,r):
    a=math.expm1(min(t[0],700)); b=math.expm1(min(t[1],700))
    return np.array([a+r*b, a/r])
def logbound(x,t,N,r,start):
    th=np.exp(x)  # positive
    M=r*N
    # th is the vector at the END (generation t); iterate back t times to the ancestor
    v=th.copy()
    for _ in range(t):
        v=Phi(v,r)
        if v.max()>700: return 1e9
    s=v[0] if start=='F' else v[1]
    return s - th[0]*N - th[1]*M
def best(t,N,r):
    res=1e9
    for start in 'FM':
        for x0 in [(-t*0.48,-t*0.48-1),(-t*0.48+1,-t*0.48),(-t*0.48-1,-t*0.48-2)]:
            o=minimize(logbound,np.array(x0,float),args=(t,N,r,start),method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-9,maxiter=4000))
            res=min(res,o.fun) if start=='F' else res
            if start=='M': res=max(res,o.fun) if False else res
    return res
def worst(t,N,r):
    out=[]
    for start in 'FM':
        b=1e9
        for x0 in [(-t*0.48,-t*0.48-1),(-t*0.48+1,-t*0.48),(-t*0.48-1,-t*0.48-2),(-t*0.5,-t*.5)]:
            o=minimize(logbound,np.array(x0,float),args=(t,N,r,start),method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-10,maxiter=6000))
            b=min(b,o.fun)
        out.append(b)
    return max(out)
for N in [10**2,10**3,10**4,10**5,10**6]:
    r=1.0; M=r*N
    tt=None
    for t in range(3,60):
        lb=math.log(N+M)+worst(t,N,r)
        if lb>math.log(0.5) and tt is None:
            tt=t
        if tt is not None and t==tt: pass
    # largest t with bound<1/2 means P(T<=t)<=1/2 -> median T >= t+1... report first t where bound >=1/2
    print(N, 'rigorous: P(T_MRCA<=t)<=1/2 for t <', tt, ' ; log_phi N=%.2f'%(math.log(N)/math.log(phi)))
