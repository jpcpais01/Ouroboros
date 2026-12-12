"""EXACT haplodiploid pedigree simulation of T_IAP (all N+M present individuals tracked as bits: no sampling bias).
Records, per replicate, the whole curve #bad(t) (individuals at depth t with some but not all present descendants),
so that  mean_rep #bad(t)  can be compared with the exact first moment E#bad(t)=N P_F+M P_M  from the chain
(unbiased identity), and  P(T_IAP>t)  with  min(1,E#bad(t)).
Model as Session I / Pedigree.lean: female: mother uniform in N females, father uniform in M males; male: mother only.
usage: python3 intuitionist_T016_pedsim.py N r reps out.json
"""
import numpy as np, sys, json, time
from multiprocessing import Pool
def reduce_or(tgt, src, n):
    out = np.zeros((n, src.shape[1]), np.uint64)
    o = np.argsort(tgt, kind='stable'); ts = tgt[o]
    starts = np.flatnonzero(np.r_[True, ts[1:]!=ts[:-1]])
    out[ts[starts]] = np.bitwise_or.reduceat(src[o], starts, axis=0)
    return out
def run(args):
    N, r, seed = args
    rng=np.random.default_rng(seed); M=max(1,int(round(r*N))); tot=N+M; W=(tot+63)//64
    Mf=np.zeros((N,W),np.uint64); Mm=np.zeros((M,W),np.uint64)
    full=np.zeros(W,np.uint64)
    for b in range(tot):
        full[b//64] |= np.uint64(1)<<np.uint64(b%64)
        (Mf if b<N else Mm)[b if b<N else b-N, b//64] |= np.uint64(1)<<np.uint64(b%64)
    Uf=np.ones(N,bool); Um=np.ones(M,bool); curve=[]; t=0
    while True:
        t+=1
        mf=rng.integers(0,N,N); pf=rng.integers(0,M,N); mm=rng.integers(0,N,M)
        tgtF=np.concatenate([mf,mm])
        nMf=reduce_or(tgtF,np.concatenate([Mf,Mm]),N); nMm=reduce_or(pf,Mf,M)
        nUf=np.zeros(N,bool); nUf[tgtF[np.concatenate([Uf,Um])]]=True
        nUm=np.zeros(M,bool); nUm[pf[Uf]]=True
        Mf,Mm,Uf,Um=nMf,nMm,nUf,nUm
        fullF=(Mf==full).all(1); fullM=(Mm==full).all(1)
        bad=int((Uf&~fullF).sum()+(Um&~fullM).sum()); curve.append(bad)
        if bad==0 and t>1: break
    return curve
if __name__=='__main__':
    N=int(sys.argv[1]); r=float(sys.argv[2]); reps=int(sys.argv[3]); out=sys.argv[4]
    t0=time.time()
    with Pool(int(sys.argv[5]) if len(sys.argv)>5 else 4) as p: cs=p.map(run,[(N,r,10**6*N+s) for s in range(reps)])
    T=[next(i+1 for i,b in enumerate(c) if b==0 and i>0) if True else 0 for c in cs]
    # T_IAP = first t with bad==0 (monotone, M2)
    T=[min(i+1 for i,b in enumerate(c) if b==0) for c in cs]
    L=max(len(c) for c in cs); A=np.zeros((reps,L))
    for i,c in enumerate(cs): A[i,:len(c)]=c
    json.dump({'N':N,'r':r,'T':T,'meanbad':A.mean(0).tolist()},open(out,'w'))
    print("N",N,"reps",reps,"T_IAP mean %.2f +- %.2f  median %.1f  min %d max %d  (%.0fs)"%(np.mean(T),np.std(T)/np.sqrt(reps),np.median(T),min(T),max(T),time.time()-t0))
