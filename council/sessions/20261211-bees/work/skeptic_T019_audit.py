"""Skeptic T019 audit of Craftsman's haplodiploid pedigree simulation.
(1) MRCA: same pedigree, compare Craftsman's rule (first 400 K-full candidates per sex) with EXACT rule
    (all K-full candidates verified by batched forward pass of 64-bit descendant masks).
(2) IAP: K-sampled lower bound vs exact (all individuals with descendants verified) for N<=3e4.
usage: python3 skeptic_T019_audit.py mrca N K reps | iap N K reps"""
import numpy as np, sys, time, json
from multiprocessing import Pool
sys.path.insert(0,'.')
from craftsman_T016_pedigree import reduce_or

def forward_universal(ped, t, N, R, cands, chunk=1024):
    """cands: list of ('f'|'m', idx) at generation t. return boolean array: is descendant-set = everyone at gen 0"""
    out = np.zeros(len(cands), bool)
    for c0 in range(0, len(cands), chunk):
        cc = cands[c0:c0+chunk]; W = (len(cc)+63)//64
        Df = np.zeros((N,W),np.uint64); Dm = np.zeros((R,W),np.uint64)
        for b,(sx,i) in enumerate(cc):
            (Df if sx=='f' else Dm)[i, b//64] |= np.uint64(1)<<np.uint64(b%64)
        for g in range(t-1,-1,-1):
            mfg,pfg,mmg = ped[g]
            Df,Dm = Df[mfg]|Dm[pfg], Df[mmg]
        allf = np.bitwise_and.reduce(Df,axis=0); allm = np.bitwise_and.reduce(Dm,axis=0)
        both = allf & allm
        for b in range(len(cc)):
            out[c0+b] = bool((both[b//64]>>np.uint64(b%64)) & np.uint64(1))
    return out

def one(args):
    mode,N,K,seed = args
    rng = np.random.default_rng(seed); R=N; W=(K+63)//64; tot=N+R
    Mf=np.zeros((N,W),np.uint64); Mm=np.zeros((R,W),np.uint64)
    samp=rng.choice(tot,size=min(K,tot),replace=False); full=np.zeros(W,np.uint64)
    for b,s in enumerate(samp):
        (Mf if s<N else Mm)[s if s<N else s-N, b//64] |= np.uint64(1)<<np.uint64(b%64)
        full[b//64] |= np.uint64(1)<<np.uint64(b%64)
    Uf=np.ones(N,bool); Um=np.ones(R,bool); ped=[]
    t=0; t_cap=None; t_ex=None; t_iapK=None; t_iap=None; ncand_first=None; ncand_at_ex=None
    while True:
        t+=1
        mf=rng.integers(0,N,N).astype(np.int32); pf=rng.integers(0,R,N).astype(np.int32); mm=rng.integers(0,N,R).astype(np.int32)
        ped.append((mf,pf,mm))
        tgtF=np.concatenate([mf,mm])
        nMf=reduce_or(tgtF,np.concatenate([Mf,Mm]),N); nMm=reduce_or(pf,Mf,R)
        nUf=np.zeros(N,bool); nUf[tgtF[np.concatenate([Uf,Um])]]=True
        nUm=np.zeros(R,bool); nUm[pf[Uf]]=True
        Mf,Mm,Uf,Um=nMf,nMm,nUf,nUm
        fullF=(Mf==full).all(1); fullM=(Mm==full).all(1)
        if mode=='mrca' and t_ex is None and (fullF.any() or fullM.any()):
            cf=[('f',i) for i in np.flatnonzero(fullF)]; cm=[('m',i) for i in np.flatnonzero(fullM)]
            if ncand_first is None: ncand_first=(len(cf),len(cm))
            allc=cf+cm
            if len(allc)>60000: allc=allc[:60000]
            ok=forward_universal(ped,t,N,R,allc)
            nf=len(cf)
            if t_ex is None and ok.any(): t_ex=t; ncand_at_ex=(len(cf),len(cm),int(ok.sum()))
            # craftsman rule: first 400 of each sex
            okc = ok[:min(400,nf)].any() or ok[nf:nf+400].any() if len(allc)>0 else False
            if t_cap is None and okc: t_cap=t
            if t_ex is not None: break
        if mode=='iap':
            bad=(Uf&~fullF).sum()+(Um&~fullM).sum()
            if bad==0:
                if t_iapK is None: t_iapK=t
                cands=[('f',i) for i in np.flatnonzero(Uf)]+[('m',i) for i in np.flatnonzero(Um)]
                ok=forward_universal(ped,t,N,R,cands)
                if ok.all(): t_iap=t; break
        if t>400: break
    if mode=='mrca':
        # continue until craftsman rule also fires (t_cap may be later than t_ex)
        while t_cap is None and t<t_ex+10:
            t+=1
            mf=rng.integers(0,N,N).astype(np.int32); pf=rng.integers(0,R,N).astype(np.int32); mm=rng.integers(0,N,R).astype(np.int32)
            ped.append((mf,pf,mm)); tgtF=np.concatenate([mf,mm])
            Mf,Mm=reduce_or(tgtF,np.concatenate([Mf,Mm]),N),reduce_or(pf,Mf,R)
            fullF=(Mf==full).all(1); fullM=(Mm==full).all(1)
            cf=[('f',i) for i in np.flatnonzero(fullF)][:400]; cm=[('m',i) for i in np.flatnonzero(fullM)][:400]
            allc=cf+cm
            if allc and forward_universal(ped,t,N,R,allc).any(): t_cap=t
        return N,t_ex,t_cap,ncand_first,ncand_at_ex
    return N,t_iapK,t_iap

if __name__=='__main__':
    mode=sys.argv[1]; N=int(sys.argv[2]); K=int(sys.argv[3]); reps=int(sys.argv[4])
    t0=time.time()
    with Pool(4) as p: res=p.map(one,[(mode,N,K,777*N+s) for s in range(reps)])
    if mode=='mrca':
        ex=[r[1] for r in res]; cp=[r[2] for r in res]
        print('MRCA N=%d K=%d reps=%d exact mean %.2f  craftsman-rule(cap400) mean %.2f  diff>0 in %d runs  first-pass cand (f,m) e.g. %s  at-exact (f,m,#univ) e.g. %s  [%.0fs]'%(N,K,reps,np.mean(ex),np.mean(cp),sum(c>e for c,e in zip(cp,ex)),res[0][3],res[0][4],time.time()-t0))
    else:
        a=[r[1] for r in res]; b=[r[2] for r in res]
        print('IAP N=%d K=%d reps=%d K-sampled mean %.2f exact mean %.2f +- %.2f  [%.0fs]'%(N,K,reps,np.mean(a),np.mean(b),np.std(b)/np.sqrt(reps),time.time()-t0))
    json.dump(res,open('data/skeptic_T019_%s_%d_%d.json'%(mode,N,K),'w'),default=int)
