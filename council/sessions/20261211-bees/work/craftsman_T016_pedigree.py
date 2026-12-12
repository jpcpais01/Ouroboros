"""Exact haplodiploid Wright-Fisher pedigree: MRCA and IAP generations.
Model: N females, R=round(r N) males per generation. Female: mother uniform among N females, father uniform among R males.
Male: mother uniform among N females (no father). Present = generation 0. Look back t generations.
MRCA_t = first t with some gen-t individual that is an ancestor of ALL present individuals (verified exactly by forward pass).
IAP_t  = first t with every gen-t individual that has any present descendant being an ancestor of all present individuals.
  (all-ancestor test uses K sampled present individuals as bit masks: IAP_K <= IAP, sensitivity to K is reported.)
Also diploid mode (dip=True): N monoecious individuals, two parents uniform each (Chang/Rohde model) as validation.
"""
import numpy as np, sys, json, time
from multiprocessing import Pool

def reduce_or(tgt, src, n):
    """out[j] = OR of src[i] for tgt[i]==j ; src is (m,W) uint64"""
    out = np.zeros((n, src.shape[1]), np.uint64)
    if len(tgt)==0: return out
    o = np.argsort(tgt, kind='stable'); ts = tgt[o]
    starts = np.flatnonzero(np.r_[True, ts[1:]!=ts[:-1]])
    red = np.bitwise_or.reduceat(src[o], starts, axis=0)
    out[ts[starts]] = red
    return out

def run_haplo(args):
    N, r, K, seed = args
    rng = np.random.default_rng(seed)
    R = max(1,int(round(r*N))); W = (K+63)//64
    tot = N+R
    # masks
    Mf = np.zeros((N,W),np.uint64); Mm = np.zeros((R,W),np.uint64)
    samp = rng.choice(tot, size=min(K,tot), replace=False)
    for b,s in enumerate(samp):
        (Mf if s<N else Mm)[s if s<N else s-N, b//64] |= np.uint64(1)<<np.uint64(b%64)
    full = np.zeros(W,np.uint64)
    for b in range(len(samp)): full[b//64] |= np.uint64(1)<<np.uint64(b%64)
    Uf = np.ones(N,bool); Um = np.ones(R,bool)
    ped = []   # (mf, pf, mm) for gen g -> g+1
    t_mrca=None; t_iap=None; t=0
    while t_iap is None:
        t += 1
        mf = rng.integers(0,N,N).astype(np.int32)   # mother of each female
        pf = rng.integers(0,R,N).astype(np.int32)   # father of each female
        mm = rng.integers(0,N,R).astype(np.int32)   # mother of each male
        ped.append((mf,pf,mm))
        # females of gen t-1 and males -> mothers (females), females -> fathers (males)
        tgtF = np.concatenate([mf,mm]); 
        nMf = reduce_or(tgtF, np.concatenate([Mf,Mm]), N)
        nMm = reduce_or(pf, Mf, R)
        nUf = np.zeros(N,bool); nUf[tgtF[np.concatenate([Uf,Um])]] = True
        nUm = np.zeros(R,bool); nUm[pf[Uf]] = True
        Mf,Mm,Uf,Um = nMf,nMm,nUf,nUm
        fullF = (Mf==full).all(1); fullM = (Mm==full).all(1)
        if t_mrca is None and (fullF.any() or fullM.any()):
            # exact verification of candidates
            cands = [('f',i) for i in np.flatnonzero(fullF)[:400]]+[('m',i) for i in np.flatnonzero(fullM)[:400]]
            for sx,i in cands:
                Df = np.zeros(N,bool); Dm = np.zeros(R,bool)
                (Df if sx=='f' else Dm)[i]=True
                for g in range(t-1,-1,-1):
                    mfg,pfg,mmg = ped[g]
                    Df,Dm = Df[mfg]|Dm[pfg], Df[mmg]
                if Df.all() and Dm.all(): t_mrca=t; break
        bad = (Uf&~fullF).sum()+(Um&~fullM).sum()
        if bad==0: t_iap=t
        if t>2000: break
    if t_mrca is None: t_mrca=t_iap
    return N, t_mrca, t_iap

def run_dip(args):
    N, r, K, seed = args
    rng = np.random.default_rng(seed); W=(K+63)//64
    M = np.zeros((N,W),np.uint64)
    samp = rng.choice(N,size=min(K,N),replace=False)
    full=np.zeros(W,np.uint64)
    for b,s in enumerate(samp):
        M[s,b//64] |= np.uint64(1)<<np.uint64(b%64); full[b//64] |= np.uint64(1)<<np.uint64(b%64)
    U=np.ones(N,bool); ped=[]; t=0; t_mrca=None; t_iap=None
    while t_iap is None:
        t+=1
        p1=rng.integers(0,N,N).astype(np.int32); p2=rng.integers(0,N,N).astype(np.int32)
        ped.append((p1,p2))
        M = reduce_or(np.concatenate([p1,p2]), np.concatenate([M,M]), N)
        nU=np.zeros(N,bool); nU[p1[U]]=True; nU[p2[U]]=True; U=nU
        fl=(M==full).all(1)
        if t_mrca is None and fl.any():
            for i in np.flatnonzero(fl)[:400]:
                D=np.zeros(N,bool); D[i]=True
                for g in range(t-1,-1,-1):
                    D = D[ped[g][0]]|D[ped[g][1]]
                if D.all(): t_mrca=t;break
        if (U&~fl).sum()==0: t_iap=t
    return N,t_mrca,t_iap

if __name__=='__main__':
    mode=sys.argv[1]; r=float(sys.argv[2]); K=int(sys.argv[3]); out=sys.argv[4]
    plan=[(int(a),int(b)) for a,b in (x.split(':') for x in sys.argv[5:])]   # N:reps
    fn = run_haplo if mode=='haplo' else run_dip
    res={}
    with Pool(4) as p:
        for N,reps in plan:
            t0=time.time()
            out_=p.map(fn,[(N,r,K,1000*N+s) for s in range(reps)])
            m=[o[1] for o in out_]; i=[o[2] for o in out_]
            res[N]={'mrca':m,'iap':i}
            print(mode,r,K,N,reps,'MRCA %.2f +- %.2f  IAP %.2f +- %.2f  (%.0fs)'%(np.mean(m),np.std(m)/np.sqrt(reps),np.mean(i),np.std(i)/np.sqrt(reps),time.time()-t0),flush=True)
            json.dump(res,open(out,'w'))
