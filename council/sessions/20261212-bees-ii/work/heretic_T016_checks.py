"""Heretic T016 checks for the upper-bound proof (all r).
 (1) exact one-step identity E X' = phi X - sF sM / M  (X = sF + sM/(r phi))
 (2) two-type Poisson coupling: max |log LR| over states/outcomes below b vs C b^2/N
 (3) dense phase: time from constant density to full cover vs log_phi ln N
 (4) Phase III: K candidates in the SAME layers (real overlaps): P(all fail) vs q^K
"""
import numpy as np, math, sys
from scipy.stats import binom, poisson
phi=(1+5**.5)/2
rng=np.random.default_rng(16)

def check1():
    worst=0
    for N,M in [(50,50),(40,160),(160,40),(7,3)]:
        r=M/N
        for sF in range(0,N+1,max(1,N//7)):
            for sM in range(0,M+1,max(1,M//7)):
                p=1-(1-sF/N)*(1-sM/M)
                EX=N*p+ (M*sF/N)/(r*phi)
                X=sF+sM/(r*phi)
                worst=max(worst,abs(EX-(phi*X-sF*sM/M)))
    print("(1) max |E X' - (phi X - sF sM/M)| =",worst)

def check2():
    for N,r,b in [(10**4,1,30),(10**5,1,60),(10**5,.25,60),(10**5,4,60)]:
        M=int(r*N); worst=0
        for sF in range(0,b,5):
            for sM in range(0,b,5):
                p=1-(1-sF/N)*(1-sM/M); lamF=sF+sM/r; lamM=r*sF
                for y in range(0,b,3):
                    lr=binom.logpmf(y,N,p)-poisson.logpmf(y,lamF) if lamF>0 or y>0 else 0
                    if np.isfinite(lr): worst=max(worst,abs(lr))
                    lm=binom.logpmf(y,M,sF/N)-poisson.logpmf(y,lamM) if lamM>0 or y>0 else 0
                    if np.isfinite(lm): worst=max(worst,abs(lm))
        print(f"(2) N={N} r={r} b={b}: max|logLR| per step = {worst:.2e}; b^2/N = {b*b/N:.2e}; ratio {worst/(b*b/N):.2f}")

def chain_step(sF,sM,N,M):
    p=1-(1-sF/N)*(1-sM/M)
    return rng.binomial(N,p), rng.binomial(M,sF/N)

def check3():
    # time from (f,m)=(0.1,0.1) to everyone, exact chain
    for r in [1,.25,4]:
        print(f"(3) r={r}:  N, mean dense time, log_phi ln N, diff")
        for e in [3,4,6,9,12,15]:
            N=10**e; M=int(r*N); ts=[]
            for _ in range(40):
                sF,sM=int(.1*N),int(.1*M); t=0
                while (sF,sM)!=(N,M):
                    sF,sM=chain_step(sF,sM,N,M); t+=1
                ts.append(t)
            print(f"   N=1e{e}: {np.mean(ts):.2f} (min {min(ts)}, max {max(ts)})  log_phi lnN={math.log(math.log(N))/math.log(phi):.2f}  diff={np.mean(ts)-math.log(math.log(N))/math.log(phi):.2f}")

def check4(N=3000,K_list=(1,2,4,8),m=6,b=14,reps=3000):
    M=N; fails={K:0 for K in K_list}
    Kmax=max(K_list)
    for _ in range(reps):
        # candidates = first Kmax females; membership arrays
        SF=np.zeros((Kmax,N),bool); SM=np.zeros((Kmax,M),bool)
        for j in range(Kmax): SF[j,j]=True
        reach=np.zeros(Kmax,bool)
        for k in range(m):
            mo=rng.integers(0,N,N); fa=rng.integers(0,M,N); so=rng.integers(0,N,M)
            nSF=SF[:,mo]|SM[:,fa]; nSM=SF[:,so]
            SF,SM=nSF,nSM
            size=SF.sum(1)+SM.sum(1)
            reach|=size>=b
        for K in K_list:
            if not reach[:K].any(): fails[K]+=1
    q=fails[1]/reps
    print(f"(4) N={N} m={m} b={b}: P(1 cand fails)={q:.3f}")
    for K in K_list: print(f"    K={K}: P(all fail)={fails[K]/reps:.4f}   q^K={q**K:.4f}")

if __name__=="__main__":
    check1(); check2(); check3(); check4()

# extra run used in the write-up
def run_extra():
    check4(N=20000,K_list=(1,2,4,8,16),m=7,b=20,reps=6000)
