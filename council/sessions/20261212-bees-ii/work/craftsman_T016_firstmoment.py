# Craftsman T016 (C2): first-moment curve t1(N) in log space.  r=1 (N females, N males).
# S(t)=N*(P_F(t)+P_M(t)),  P_x(t)=P(descendants of one founder of type x cover everybody at generation t),
# P_x(t)= int f_x(w) C(t,w) dw :  f_x = saddle-point (Bahadur-Rao) density of the Poisson martingale limit W (tower MGF),
#   C(t,w) = exp(-cost) : deterministic mean-field (exact binomial mean map) from density delta at generation k_s(w), then
#   the exact last two steps (uncovered counts A_F(t-1) ~ Bin(N,uF uM), A_M(t-1)=N uF) in log space.
import numpy as np, math, sys
from scipy.special import gammaln, logsumexp
from craftsman_T016_tower import a_of, phi
from scipy.optimize import brentq
def derivs_type(s,typ,h=1e-3):
    f=lambda u:a_of(u)[typ]
    a0=f(s);ap=f(s*(1+h));am=f(s*(1-h))
    return a0,(ap-am)/(2*s*h),(ap-2*a0+am)/(s*h)**2
def legendre_table(wgrid,typ):
    out=[]
    for x in wgrid:
        def g(s):
            with np.errstate(all='ignore'):
                v=derivs_type(s,typ)[1]
            return 1e300 if not np.isfinite(v) else v-x
        try: s=brentq(g,1e-6,2.5,xtol=1e-13)
        except ValueError: out.append((np.nan,)*4); continue
        a0,d1,d2=derivs_type(s,typ)
        out.append((s,s*x-a0,d2,-(s*x-a0)-0.5*np.log(2*np.pi*d2)))   # s, Lambda*, sigma^2, ln density
    return np.array(out)
def lncover(N,t,w,delta_lo=0.003):
    """ln C(t,w) for arrays w (positive).  mean-field in uncovered logs; returns -inf when hopeless"""
    res=np.full(w.shape,-np.inf)
    # integer start generation k_s(w): density of females delta=w*phi^{k}*phi/(sqrt5*N) in [delta_lo, phi*delta_lo)
    # k = ceil(log_phi(delta_lo*sqrt5*N/(phi*w)))
    ks=np.ceil(np.log(delta_lo*np.sqrt(5)*N/(phi*w))/np.log(phi)).astype(int)
    for i,(wi,k0) in enumerate(zip(w,ks)):
        if k0>t-2: continue
        fF=wi*phi**(k0+1)/(np.sqrt(5)*N); fM=wi*phi**k0/(np.sqrt(5)*N)
        k=k0; useu=False
        while k<t-2:
            if not useu:
                fF,fM=1-(1-fF)*(1-fM),fF
                k+=1
                if fF>0.3:
                    lF=math.log1p(-fF); lM=math.log1p(-fM); useu=True
            else:
                lF,lM=lF+lM,lF; k+=1
        if not useu:
            lF=math.log1p(-fF); lM=math.log1p(-fM)
        # state at generation t-2: uncovered fractions exp(lF), exp(lM)
        m1=N*math.exp(lF+lM)            # mean of A_F(t-1) (Bin(N,uF uM))
        if m1>1500 or m1!=m1: continue
        Am=N*math.exp(lF)               # A_M(t-1) ~ N uF(t-2) (treated deterministic)
        amax=int(min(N,m1+14*math.sqrt(m1+1)+60))
        a=np.arange(0,amax+1)
        # P(A_F=a)~Bin(N,p1): use Poisson when p1 tiny, binomial otherwise
        p1=math.exp(lF+lM)
        if N<=1e5:
            lb=gammaln(N+1)-gammaln(a+1)-gammaln(N-a+1)+a*math.log(max(p1,1e-300))+(N-a)*math.log1p(-min(p1,1-1e-16))
        else:   # gammaln(N+1)-gammaln(N-a+1) cancels catastrophically for large N: use ln[N!/((N-a)!N^a)] = sum ln(1-j/N)
            a_=a.astype(float)
            lb=a_*(math.log(N)+(lF+lM))-gammaln(a+1)+(-a_*(a_-1)/(2*N)-a_*(a_-1)*(2*a_-1)/(12*N**2))+(N-a_)*math.log1p(-p1)
        # given A_F=a,A_M=Am : full cover prob = (1-a*Am/N^2)^N (1-a/N)^N  (a daughters-uncovered chances; sons)
        with np.errstate(all='ignore'):
            lc=N*np.log1p(-a*Am/N**2)+N*np.log1p(-a/N)
        v=lb+lc
        res[i]=logsumexp(v[np.isfinite(v)])
    return res
def lnP(N,t,tab,wgrid,delta_lo=0.003):
    ok=np.isfinite(tab[:,3])
    lc=lncover(N,t,wgrid[ok],delta_lo)
    integrand=tab[ok,3]+lc+np.log(wgrid[ok])          # d ln w measure
    m=np.isfinite(integrand)
    if not m.any(): return -np.inf
    dl=np.log(wgrid[1]/wgrid[0])
    return logsumexp(integrand[m])+np.log(dl)
def t1_of(N,tabF,tabM,wgrid,delta_lo=0.003,verbose=False,tmin=None):
    lt=np.log(N); pts=[]
    t0=int(max(3,math.log(N)/math.log(phi)*0.7)) if tmin is None else tmin
    for t in range(t0,t0+80):
        lS=lt+np.logaddexp(lnP(N,t,tabF,wgrid,delta_lo),lnP(N,t,tabM,wgrid,delta_lo))
        pts.append((t,lS))
        if verbose: print(N,t,lS,flush=True)
        if lS>0: break
    (ta,la),(tb,lb)=pts[-2],pts[-1]
    return ta+(0-la)/(lb-la),pts
if __name__=="__main__":
    wgrid=np.exp(np.linspace(np.log(1.0),np.log(700.0),1400))
    tabF=legendre_table(wgrid,0); tabM=legendre_table(wgrid,1)
    np.save('craftsman_T016_tabF.npy',np.c_[wgrid,tabF]); np.save('craftsman_T016_tabM.npy',np.c_[wgrid,tabM])
    for N in [1e4,1e5,1e6,1e9]:
        for d in (0.001,0.003,0.01):
            t1,_=t1_of(N,tabF,tabM,wgrid,d)
            print(f"N={N:.0e} delta_lo={d} t1={t1:.3f} offset={t1-math.log(N)/math.log(phi):.3f}",flush=True)
