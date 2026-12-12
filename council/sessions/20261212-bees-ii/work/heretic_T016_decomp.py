"""Heretic T016: from the first time X >= b (b = ln^2 N) a single female founder's chain needs
   T_rem generations to cover everybody.  Claim of the proof: T_rem = log_phi(N ln N / b) + O(1) (constant depends on r).
   Exact binomial chain, conditioned on X reaching b."""
import numpy as np, math
phi=(1+5**.5)/2; rng=np.random.default_rng(7)
def step(sF,sM,N,M):
    p=1-(1-sF/N)*(1-sM/M); return rng.binomial(N,p), rng.binomial(M,sF/N)
for r in [1.0,0.25,4.0]:
    print("r =",r)
    for e in [4,6,8,10,12]:
        N=10**e; M=int(r*N); b=math.log(N)**2; rem=[]; tries=0
        while len(rem)<60:
            tries+=1
            sF,sM=1,0; t=0
            while sF+sM/(r*phi)<b and (sF+sM)>0: sF,sM=step(sF,sM,N,M); t+=1
            if sF+sM==0: continue
            t0=0
            while (sF,sM)!=(N,M): sF,sM=step(sF,sM,N,M); t0+=1
            rem.append(t0)
        pred=math.log(N*math.log(N)/b)/math.log(phi)
        print(f"  N=1e{e}: mean T_rem={np.mean(rem):.2f} [min {min(rem)}, max {max(rem)}]  log_phi(N lnN/b)={pred:.2f}  diff={np.mean(rem)-pred:.2f}")
