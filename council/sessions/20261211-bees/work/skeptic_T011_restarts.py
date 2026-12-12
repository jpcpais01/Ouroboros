import sys, numpy as np
sys.path.insert(0,'.')
import craftsman_T009_foam as F
from multiprocessing import Pool
def hexE(A): return 0.5*6*np.sqrt(2*A/(3*np.sqrt(3)))
def run(a):
    nw,nd,jit,seed,mode=a
    pts,A0,box,reg=F.build_rows(1.0,nw/nd,nw,nd,ncol=6,jitter=jit,seed=seed)
    if mode=='shuffle':   # redistribute sites uniformly at random inside each strip (keeps region cell counts), fully disordered
        rng=np.random.default_rng(seed); x0=0
        for tag,ncol_ in ((0,6),(1,6)):
            m=reg==tag; a_=1.0 if tag==0 else nw/nd; w=ncol_*np.sqrt(3)/2*a_
            pts[m,0]=x0+rng.random(m.sum())*w; pts[m,1]=rng.random(m.sum())*box[1]; x0+=w
    f=F.Foam(pts,A0,box,K=100.); res=f.relax(maxiter=20000)
    n,adj=f.sides(); Etot=f.last['E_per']+f.last['E_area']; Eb=sum(hexE(x) for x in A0)
    return dict(nw=nw,nd=nd,mode=mode,jit=jit,seed=seed,n5=int((n==5).sum())/2,n7=int((n==7).sum())/2,
        oth=int(((n!=6)&(n!=5)&(n!=7)).sum()),g=(Etot-Eb)/2/box[1],gmax=float(abs(res.jac).max()))
if __name__=="__main__":
    jobs=[]
    for (nw,nd) in ((16,13),(12,10)):
        for s in range(8): jobs.append((nw,nd,0.3,s,'jit'))
        for s in range(8): jobs.append((nw,nd,0.0,s,'shuffle'))
    with Pool(4) as p: out=p.map(run,jobs)
    for o in out: print(o)
