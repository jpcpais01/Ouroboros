import numpy as np, json, craftsman_T009_foam as F
from multiprocessing import Pool
def hexE(A): return 0.5*6*np.sqrt(2*A/(3*np.sqrt(3)))
def one(args):
    nw,nd,ncol,K,jit,seed,ell=args
    pts,A0,box,reg=F.build_rows(1.0,nw/nd,nw,nd,ncol=ncol,jitter=jit,seed=seed)
    Lx=box[0]
    if ell>0:
        Aw=np.sqrt(3)/2; Ad=np.sqrt(3)/2*(nw/nd)**2
        x1=ncol*np.sqrt(3)/2
        s1=1/(1+np.exp(-(pts[:,0]-x1)/ell))
        dx=(pts[:,0]-Lx+Lx/2)%Lx-Lx/2
        s2=1/(1+np.exp(-dx/ell))
        A0=Aw+(Ad-Aw)*(s1-s2)
    f=F.Foam(pts,A0,box,K=K); res=f.relax(maxiter=6000)
    n,adj=f.sides()
    Etot=f.last['E_per']+f.last['E_area']
    Eb=sum(hexE(a) for a in A0)
    return dict(nw=nw,nd=nd,ncol=ncol,K=K,ell=ell,seed=seed,Ly=box[1],n5=int((n==5).sum()),n7=int((n==7).sum()),
        oth=int(((n!=6)&(n!=5)&(n!=7)).sum()),gamma=(Etot-Eb)/2/box[1],gmax=float(np.abs(res.jac).max()),
        x=f.x.tolist(),A0=A0.tolist(),box=list(box),nsides=n.tolist())
if __name__=="__main__":
    jobs=[]
    for ncol in (3,4,6,10):
        for (nw,nd) in ((24,23),(24,21),(16,13)): jobs.append((nw,nd,ncol,100.,0.02,0,0))
    for K in (30,300,1000):
        jobs.append((16,13,6,K,0.02,0,0))
    for ell in (0.5,1,2,3,4,6):
        jobs.append((16,13,10,100.,0.02,0,ell))
    with Pool(4) as p: out=p.map(one,jobs,chunksize=1)
    json.dump(out,open('craftsman_T009_scan2.json','w'))
    for o in out: print(o['nw'],o['nd'],'ncol',o['ncol'],'K',o['K'],'ell',o['ell'],'n5',o['n5']/2,'n7',o['n7']/2,'oth',o['oth'],'gam %.4f'%o['gamma'],'g %.0e'%o['gmax'])
