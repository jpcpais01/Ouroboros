"""T022: X-chromosome genealogy of a diploid XY population (N females, N males; each individual picks mother uniformly
among females and father uniformly among males; X passes: female <- mother AND father, male <- mother only).
Exact X-genealogy MRCA (first t with an X-ancestor of ALL present individuals, verified by exact forward pass).
Stops at MRCA (no IAP). Present generation = all 2N individuals (X-genealogy of every individual's X)."""
import numpy as np, sys, json, time
from multiprocessing import Pool
from craftsman_T016_pedigree import reduce_or
def run(args):
    N,K,seed=args; rng=np.random.default_rng(seed); K=min(K,2*N); W=(K+63)//64; R=N
    Mf=np.zeros((N,W),np.uint64); Mm=np.zeros((R,W),np.uint64)
    samp=rng.choice(N+R,size=min(K,N+R),replace=False); full=np.zeros(W,np.uint64)
    for b,s in enumerate(samp):
        (Mf if s<N else Mm)[s if s<N else s-N,b//64]|=np.uint64(1)<<np.uint64(b%64); full[b//64]|=np.uint64(1)<<np.uint64(b%64)
    ped=[];t=0
    while True:
        t+=1
        mf=rng.integers(0,N,N).astype(np.int32); pf=rng.integers(0,R,N).astype(np.int32); mm=rng.integers(0,N,R).astype(np.int32)
        ped.append((mf,pf,mm))
        Mf,Mm=reduce_or(np.concatenate([mf,mm]),np.concatenate([Mf,Mm]),N),reduce_or(pf,Mf,R)
        fF=(Mf==full).all(1); fM=(Mm==full).all(1)
        if fF.any() or fM.any():
            c=[('f',i) for i in np.flatnonzero(fF)[:2000]]+[('m',i) for i in np.flatnonzero(fM)[:2000]]
            for sx,i in c:
                Df=np.zeros(N,bool);Dm=np.zeros(R,bool);(Df if sx=='f' else Dm)[i]=True
                for g in range(t-1,-1,-1):
                    a,b,m=ped[g]; Df,Dm=Df[a]|Dm[b],Df[m]
                if Df.all() and Dm.all(): return t
if __name__=='__main__':
    plan=[(100,300),(300,300),(1000,200),(3000,120),(10000,60),(30000,32),(100000,16)]
    res={}
    with Pool(4) as p:
        for N,reps in plan:
            t0=time.time(); o=p.map(run,[(N,2048,777000+N+s) for s in range(reps)]); res[N]=o
            print(N,reps,'X-MRCA %.2f +- %.2f'%(np.mean(o),np.std(o)/np.sqrt(reps)),'(%.0fs)'%(time.time()-t0),flush=True)
            json.dump(res,open('data/t22_xmrca.json','w'))
