import numpy as np, json, sys, itertools, craftsman_T009_foam as F
from multiprocessing import Pool
def one(args):
    nw,nd,ncol,K,jit,seed=args
    a_w=1.0; a_d=nw/nd
    pts,A0,box,reg=F.build_rows(a_w,a_d,nw,nd,ncol=ncol,jitter=jit,seed=seed)
    f=F.Foam(pts,A0,box,K=K); res=f.relax(maxiter=8000)
    n,adj=f.sides()
    Ly=box[1]
    Eb=sum(0.5*6*np.sqrt(2*A/(3*np.sqrt(3))) for A in A0)
    Etot=f.last['E_per']+f.last['E_area']
    n5=int((n==5).sum()); n7=int((n==7).sum()); oth=int(((n!=6)&(n!=5)&(n!=7)).sum())
    # adjacency of 5 and 7
    pairs=0
    for i in np.where(n==5)[0]:
        if any(n[j]==7 for j in adj[i]): pairs+=1
    return dict(nw=nw,nd=nd,ncol=ncol,K=K,jit=jit,seed=seed,r=nw/nd,Ly=Ly,N=len(n),n5=n5,n7=n7,oth=oth,
                gamma=(Etot-Eb)/2/Ly, gamma_per=(f.last['E_per']-Eb)/2/Ly, areaE=f.last['E_area']/2/Ly,
                gmax=float(np.abs(res.jac).max()), x=f.x.tolist(), A0=A0.tolist(), box=list(box), nsides=n.tolist())
if __name__=="__main__":
    jobs=[]
    for M in (12,18,24):
        for nd in range(M,M//2-1,-1):
            for seed,jit in ((0,0.02),(1,0.08),(2,0.15)):
                jobs.append((M,nd,6,100.,jit,seed))
    for k in range(1,7):
        for seed,jit in ((0,0.02),(1,0.08)):
            jobs.append((36,36-k,6,100.,jit,seed))
    with Pool(4) as p: out=p.map(one,jobs,chunksize=1)
    json.dump(out,open('craftsman_T009_scan.json','w'))
    for o in out:
        if o['seed']==0: print(o['nw'],o['nd'],'r=%.3f'%o['r'],'k=',o['nw']-o['nd'],'n5/seam',o['n5']/2,'n7',o['n7']/2,'oth',o['oth'],'gamma %.4f'%o['gamma'],'g',o['gmax'])
