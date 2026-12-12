# Is the MRCA the founder with the biggest head start?  Diploid Chang model, exact pedigree, N small.
import numpy as np, sys
rng=np.random.default_rng(1)
def run(N,G):
    P=[rng.integers(0,N,size=(N,2)) for _ in range(G)]   # P[g][i]=parents (in gen g-1 index space) of individual i of gen g (g=1..G)
    D=np.eye(N,dtype=bool)                               # descendants (in present) of individuals of gen G
    res=None
    for t in range(1,G):
        g=G-t                                            # generation index of depth t; children are in gen g+1 with parents P[g]
        Dn=np.zeros((N,N),dtype=bool)
        par=P[g]
        for c in range(N):
            Dn[par[c,0]]|=D[c]; Dn[par[c,1]]|=D[c]
        D=Dn
        full=D.all(axis=1)
        if full.any():
            xs=np.nonzero(full)[0]
            cc=np.bincount(par.ravel(),minlength=N)      # children counts (parent slots) of gen g individuals
            # rank of best universal individual by child count
            best=max(cc[xs]); rank=(cc>best).sum()
            return t,len(xs),best,cc.max(),rank,cc[xs].tolist()
    return None
for N in [300,1000,3000]:
    out=[run(N,40) for _ in range(30 if N<3000 else 12)]
    T=np.array([o[0] for o in out]); nu=np.array([o[1] for o in out])
    print(N,"T mean",T.mean(),"log2N",np.log2(N),"mean #universal at T",nu.mean())
    print("  best universal's child count / max child count in its generation:",[ (o[2],o[3]) for o in out][:12])
    print("  rank of best universal founder by #children (0=top):",np.bincount([min(o[4],9) for o in out]))
    print("  universals have child counts:",[o[5] for o in out][:6])
