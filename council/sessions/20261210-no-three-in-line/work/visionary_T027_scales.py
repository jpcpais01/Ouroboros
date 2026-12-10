"""VISIONARY T027: is the secant field a cascade?  Split sigma(x) (non-horizontal secants through x, x not in S) by the
dyadic scale j of the NEARER of the two points (L_inf distance to x in [2^j, 2^{j+1})) [mode dist], or of the
primitive direction height |v|_inf of the secant [mode height] (then both points give the same value).  Measure the correlation matrix
of sigma_j over cells, and compare the exponential moment W_c = mean_x exp(-c sigma(x)) with the 'independent scales'
prediction prod_j mean_x exp(-c sigma_j(x)).  ratio = W/prod < 1 means coldness at different scales is anti-correlated.
Usage: python3 visionary_T027_scales.py known_solutions [dist|height]"""
import sys, math, random
import numpy as np
MODE=sys.argv[2] if len(sys.argv)>2 else "dist"
from visionary_T027_coldcells import decode, rand2reg
def scales(n,P):
    A=np.array(P); ax=A[:,0]; ay=A[:,1]
    X,Y=np.meshgrid(np.arange(n),np.arange(n),indexing='xy'); X=X.ravel(); Y=Y.ravel()
    dx=ax[None,:]-X[:,None]; dy=ay[None,:]-Y[:,None]
    g=np.gcd(np.abs(dx),np.abs(dy)); g[g==0]=1; ux=dx//g; uy=dy//g
    s=np.where(uy<0,-1,1); ux*=s; uy*=s
    key=np.where(dy==0,-1-np.arange(len(P))[None,:],(ux+n)*(2*n+1)+uy)
    dist=np.maximum(np.abs(ux),np.abs(uy)) if MODE=="height" else np.maximum(np.abs(dx),np.abs(dy))
    inS=np.zeros(n*n,bool); inS[ay*n+ax]=True
    o=np.argsort(key,axis=1); ks=np.take_along_axis(key,o,1); ds=np.take_along_axis(dist,o,1)
    dup=(ks[:,1:]==ks[:,:-1])&(ks[:,1:]>=0)
    near=np.minimum(ds[:,1:],ds[:,:-1]); J=int(math.log2(n))+1
    sj=np.zeros((n*n,J))
    ci,cj=np.nonzero(dup); jj=np.floor(np.log2(np.maximum(near[ci,cj],1))).astype(int)
    np.add.at(sj,(ci,jj),1)
    return sj[~inS]
if __name__=="__main__":
    by={}
    for l in open(sys.argv[1],encoding='latin-1').read().split():
        n,P=decode(l); by.setdefault(n,[]).append(P)
    prng=random.Random(5)
    for n in [20,32,40,52]:
        for kind,sets in (("sol",prng.sample(by[n],min(4,len(by[n])))),("rnd",[rand2reg(n,prng) for _ in range(4)])):
            C=[];R={0.0959:[],0.2756:[]}; means=[]
            for P in sets:
                sj=scales(n,P); sig=sj.sum(1); means.append(sj.mean(0))
                cc=np.corrcoef(sj[:,1:].T); off=cc[np.triu_indices_from(cc,1)]; C.append(np.nanmean(off))
                for c in R:
                    W=np.exp(-c*sig).mean(); prod=np.prod(np.exp(-c*sj).mean(0)); R[c].append(W/prod)
            print(f"n={n} {kind}: mean sigma_j by scale {np.round(np.mean(means,0),2)}; mean off-diag corr(scales>=1) {np.mean(C):+.3f}; "
                  f"W/prod_j: c=0.096 {np.mean(R[0.0959]):.3f}, c=0.276 {np.mean(R[0.2756]):.3f}",flush=True)
