import numpy as np, time, craftsman_T009_foam as F
def run(n_w,n_d,ncol=8,K=100.,jit=0.02,seed=0):
    a_w=1.0; a_d=n_w/n_d
    pts,A0,box,reg=F.build_rows(a_w,a_d,n_w,n_d,ncol=ncol,jitter=jit,seed=seed)
    f=F.Foam(pts,A0,box,K=K)
    t=time.time(); res=f.relax(maxiter=6000)
    n,adj=f.sides()
    return f,reg,n,res,time.time()-t
if __name__=="__main__":
    for (nw,nd) in [(12,10),(16,13),(12,12)]:
        f,reg,n,res,dt=run(nw,nd)
        print(nw,nd,'E_per',f.last['E_per'],'E_area',f.last['E_area'],'iters',res.nit,'g',np.abs(res.jac).max(),'t%.1f'%dt)
        print(' n5',(n==5).sum(),'n7',(n==7).sum(),'other',((n!=6)&(n!=5)&(n!=7)).sum(),'sum(6-n)',(6-n).sum(),'N',len(n))
