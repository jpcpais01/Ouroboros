# One-source forward chain for the haplodiploid (r=1) pedigree: exact Markov chain on (f,m)
# f' ~ Bin(N, 1-(1-f/N)(1-m/N)), m' ~ Bin(N, f/N).  T(a)=first s with (f,m)=(N,N).
# Heuristic: P(T_MRCA > t) ~ (1-pF(t))^N (1-pM(t))^N  (independent sources).  Compare to exact-pedigree table.
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def cover_times(N,start,R,smax=80,diploid=False):
    f=np.full(R,1 if start=='F' else 0,dtype=np.int64); m=np.full(R,1 if start=='M' else 0,dtype=np.int64)
    T=np.full(R,smax,dtype=np.int64); done=np.zeros(R,bool)
    for s in range(1,smax):
        if diploid:
            p=1-(1-f/N)**2
            f=rng.binomial(N,np.clip(p,0,1)); m=f
        else:
            p=1-(1-f/N)*(1-m/N)
            f2=rng.binomial(N,np.clip(p,0,1)); m2=rng.binomial(N,np.clip(f/N,0,1)); f,m=f2,m2
        full=(f==N)&(m==N)&(~done)
        T[full]=s; done|=full
        if done.all(): break
    return T
if __name__=="__main__":
    N=int(sys.argv[1]); R=int(float(sys.argv[3])) if len(sys.argv)>3 else 10**6
    t0=time.time()
    TF=np.concatenate([cover_times(N,'F',R//10) for _ in range(10)]); TM=np.concatenate([cover_times(N,'M',R//10) for _ in range(10)])
    # survival function of T_MRCA under independence: P(T>t)=(1-pF(t))^N (1-pM(t))^N
    ts=np.arange(0,80)
    pF=np.array([(TF<=t).mean() for t in ts]); pM=np.array([(TM<=t).mean() for t in ts])
    S=(1-pF)**N*(1-pM)**N
    # median and mean of T_MRCA
    pm=np.diff(np.concatenate([[1.0],S]))*-1  # P(T=t)
    mean=(ts*pm).sum(); med=ts[np.searchsorted(-S,-0.5)]
    print(f"N={N} R={R} resolution 1/R={1/R:.1e} 1/N={1/N:.1e}  mean T_MRCA(pred)={mean:.2f} median={med}  min TF={TF.min()} medTF={np.median(TF)}  {time.time()-t0:.0f}s")
    print(" S(t) near threshold:",[(int(t),round(float(S[t]),3)) for t in ts if 0.001<S[t]<0.999])
