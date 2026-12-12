# IAP under the independent-sources heuristic: bad source = alive (f+m>0) but not full at time t.
import numpy as np, sys
rng=np.random.default_rng(7)
def bad_prob(N,start,R,smax=120):
    f=np.full(R,1 if start=='F' else 0,dtype=np.int64); m=np.full(R,1 if start=='M' else 0,dtype=np.int64)
    B=np.zeros(smax)
    for s in range(1,smax):
        p=1-(1-f/N)*(1-m/N); f2=rng.binomial(N,np.clip(p,0,1)); m2=rng.binomial(N,np.clip(f/N,0,1)); f,m=f2,m2
        full=(f==N)&(m==N); alive=(f+m)>0
        B[s]=(alive&~full).mean()
        if B[s]==0 and s>5: break
    return B
N=int(float(sys.argv[1])); R=int(float(sys.argv[2]))
bf=bad_prob(N,'F',R); bm=bad_prob(N,'M',R)
S=(1-bf)**N*(1-bm)**N   # P(no bad source at depth t) = P(T_IAP<=t)
ts=np.arange(len(S)); pm=np.diff(np.concatenate([[0.0],S]))
print(f"N={N} IAP mean={(ts*pm).sum():.2f}  (resolution {1/R:.0e})")
