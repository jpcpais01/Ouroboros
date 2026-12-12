# Founder-lottery heuristic for T_MRCA: the MRCA candidate is the founder (among ~N) with the best
# first-generation head start; afterwards deterministic (law-of-large-numbers) Fibonacci/doubling growth of ell=-ln(uncovered).
import numpy as np
from scipy.stats import poisson
phi=(1+5**.5)/2
def dip(N):
    # founder with n children (n~Poisson(2)); N*P(n'>=n)=1  -> n_max (continuous interpolation)
    n=np.arange(1,80); tail=poisson.sf(n-1,2.0)           # P(X>=n)
    # n* where N*tail=1, interpolate in log
    lt=np.log(tail); target=-np.log(N)
    i=np.searchsorted(-lt,-target)  # first index where lt<=target
    nn=n[i-1]+(lt[i-1]-target)/(lt[i-1]-lt[i])
    return 1+np.log2(N*np.log(N)/nn), nn
def hap(N,r=1.0):
    # founder score: S = phi*a/N + b/(r N) with female founder a~Pois(1) daughters, b~Pois(r) sons; male founder a~Pois(1/r), b=0
    K=60; pts=[]
    pa=poisson.pmf(np.arange(K),1.0); pb=poisson.pmf(np.arange(K),r); pm=poisson.pmf(np.arange(K),1/r)
    sc=[];pr=[]
    for a in range(K):
        for b in range(K):
            sc.append(phi*a+b/r); pr.append(N*pa[a]*pb[b]/(1+r)*1.0)  # N females of weight, /(..) handled below
    # number of founders: N females and rN males
    sc=np.array(sc); pr=np.array(pr)*(1+r)  # N * P (female founders)
    sc2=list(sc); pr2=list(pr)
    for a in range(K):
        sc2.append(phi*a); pr2.append(r*N*pm[a])
    sc=np.array(sc2); pr=np.array(pr2)
    o=np.argsort(-sc); sc=sc[o]; pr=pr[o]
    # pr here is expected number of founders with exactly that (a,b); fix female pr: N*pa*pb
    return sc,pr
def hap2(N,r=1.0):
    K=70
    pa=poisson.pmf(np.arange(K),1.0); pb=poisson.pmf(np.arange(K),r); pm=poisson.pmf(np.arange(K),1/r)
    S=[];P=[]
    for a in range(K):
        for b in range(K):
            S.append(phi*a+b/r); P.append(N*pa[a]*pb[b])
        S.append(phi*a); P.append(r*N*pm[a])
    S=np.array(S);P=np.array(P); o=np.argsort(-S); S=S[o];P=P[o]; cum=np.cumsum(P)
    i=np.searchsorted(cum,1.0); s_star=S[i]   # expected-one-founder level
    return s_star
def hapT(N,r=1.0):
    s=hap2(N,r)
    # ell_F(1+n) ~ phi^n (phi a + b/r)/(sqrt5 N) ; need ell_F(k)>=phi*ln(rN) at k=1+n ... plus male condition
    L=phi*np.log(max(r*N,2.0))
    n=np.log(5**.5*N*L/s)/np.log(phi)
    return 1+n
if __name__=="__main__":
    print("DIPLOID  N  lottery_T  nmax  | data (T16/T22)")
    dd={1e2:6.98,1e3:10.63,1e4:14.00,1e5:17.25,1e6:21.0}
    for N,d in dd.items():
        t,nn=dip(N); print(f"{N:8.0e} {t:7.2f} {nn:5.2f}  data {d}  diff {d-t:+.2f}   log2N+log2lnlnN={np.log2(N)+np.log2(np.log(np.log(N))):.2f}")
    print("HAPLODIPLOID r=1")
    dh={1e2:10.86,1e3:15.98,1e4:20.95,1e5:26.00,1e6:31.3}
    for N,d in dh.items():
        t=hapT(N); print(f"{N:8.0e} {t:7.2f}  data {d} diff {d-t:+.2f}  logphiN={np.log(N)/np.log(phi):.2f}")
    print("extrapolate: N, lottery_T - log_phi N, lottery_T - log_phi N - log_phi lnlnN")
    for e in [2,3,4,6,8,12,20,30,50]:
        N=10.0**e; t=hapT(N); b=np.log(N)/np.log(phi)
        print(f"1e{e}: {t:8.2f} {t-b:6.2f} {t-b-np.log(np.log(np.log(N)))/np.log(phi):6.2f}")
