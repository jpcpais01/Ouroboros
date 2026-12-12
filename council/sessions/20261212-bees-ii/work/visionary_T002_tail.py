# Importance-sampled one-source cover time for the haplodiploid r=1 pedigree, N up to 1e10.
# First generation counts drawn from a mixture of tilted Poissons (weights corrected); later generations exact binomials.
# Then T_MRCA's survival: P(T>t)=(1-pF(t))^N (1-pM(t))^N  (independent sources; validated at N<=1e4 against pedigrees, see T002).
import numpy as np, sys
from scipy.stats import poisson
rng=np.random.default_rng(5)
Ls=np.array([1,3,6,10,16,26,40])
def pcover(N,start,R,smax=90,diploid=False):
    # returns array w[t]= estimate of P(T<=t)
    idx=rng.integers(0,len(Ls),R); L=Ls[idx].astype(float)
    # first generation: from source F: f1~Poi(1) (daughters), m1~Poi(1) (sons); from source M: f1~Poi(1), m1=0
    lam_f=1.0; lam_m=1.0 if start=='F' else 0.0
    if diploid: lam_f=2.0
    f=rng.poisson(L); m=rng.poisson(L) if (start=='F' and not diploid) else (f if diploid else np.zeros(R,int))
    def mixpmf(k,lam0):
        # density of k under the mixture of Poi(L_i)
        return poisson.pmf(k[:,None],Ls[None,:]).mean(1)
    # weights: target Poisson(1) pmf / mixture pmf (for each independent coordinate)
    if diploid:
        w=poisson.pmf(f,2.0)/mixpmf(f,0)
    else:
        w=poisson.pmf(f,1.0)/mixpmf(f,0)
        if start=='F': w=w*poisson.pmf(m,1.0)/mixpmf(m,0)
    # one coordinate sampled from L-mixture must use the SAME L for both coords: use joint mixture density instead
    if not diploid:
        if start=='F':
            joint=(poisson.pmf(f[:,None],Ls[None,:])*poisson.pmf(m[:,None],Ls[None,:])).mean(1)
            w=poisson.pmf(f,1.0)*poisson.pmf(m,1.0)/joint
        else:
            joint=poisson.pmf(f[:,None],Ls[None,:]).mean(1); w=poisson.pmf(f,1.0)/joint
    else:
        m=f; joint=poisson.pmf(f[:,None],Ls[None,:]).mean(1); w=poisson.pmf(f,2.0)/joint
    # mixture on L was uniform so 'L' sample is already part of joint mixture: ok
    P=np.zeros(smax)
    f=np.minimum(f,N); m=np.minimum(m,N)
    cover=np.zeros(R,bool)
    for s in range(2,smax):
        if diploid:
            p=1-(1-f/N)**2; f=rng.binomial(N,np.clip(p,0,1)); m=f
        else:
            p=1-(1-f/N)*(1-m/N); f2=rng.binomial(N,np.clip(p,0,1)); m2=rng.binomial(N,np.clip(f/N,0,1)); f,m=f2,m2
        full=(f==N)&(m==N)
        P[s]=(w*full).mean()
        if full.all(): P[s+1:]=(w).mean(); break
    return P
if __name__=="__main__":
    N=float(sys.argv[1]); N=int(N); R=int(float(sys.argv[2])); dip=(len(sys.argv)>3 and sys.argv[3]=='dip')
    if dip:
        pf=pcover(N,'F',R,diploid=True); pm=pf
    else:
        pf=pcover(N,'F',R); pm=pcover(N,'M',R)
    S=(1-np.clip(pf,0,1))**N*(1-np.clip(pm,0,1))**N
    ts=np.arange(len(S)); pmass=-np.diff(np.concatenate([[1.0],S]))
    mean=(ts*pmass).sum()
    print(f"N={N:.0e} mean T_MRCA={mean:.2f}  logphiN={np.log(N)/np.log((1+5**.5)/2):.2f} offset={mean-np.log(N)/np.log((1+5**.5)/2):.2f}  window:",[(t,round(float(S[t]),3)) for t in ts if 0.01<S[t]<0.99])
