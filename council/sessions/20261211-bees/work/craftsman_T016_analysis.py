import json,numpy as np,glob
phi=(1+5**.5)/2
def load(f):
    d=json.load(open(f)); N=np.array(sorted(map(int,d))); 
    return N,[np.array(d[str(n)]['mrca'],float) for n in N],[np.array(d[str(n)]['iap'],float) for n in N]
def wfit(N,ys,sel,extra=None):
    x=np.log(N[sel]); m=np.array([y.mean() for y in ys])[sel]; s=np.maximum(np.array([y.std(ddof=1)/np.sqrt(len(y)) for y in ys])[sel],0.05)
    cols=[x,np.ones_like(x)]+([extra(N[sel])] if extra else [])
    A=np.array(cols).T/s[:,None]; b=m/s
    c,res,_,_=np.linalg.lstsq(A,b,rcond=None); cov=np.linalg.inv(A.T@A)
    chi2=((A@c-b)**2).sum(); return c,np.sqrt(np.diag(cov)),chi2,sel.sum()-len(c)
if __name__=='__main__':
    for name,f,c1,c2 in [('haplo r=1','data/t16_haplo_r1.json',1/np.log(phi),3.8271),('diploid','data/t16_dip.json',1/np.log(2),2.5532)]:
        N,M,I=load(f); print(name,'N=',N)
        for lab,ys,cth in [('MRCA',M,c1),('IAP',I,c2)]:
            for lo in [1e2,1e3,1e4]:
                sel=N>=lo
                if sel.sum()<3: continue
                c,e,chi,dof=wfit(N,ys,sel); print(f' {lab} N>={lo:g}: slope {c[0]:.3f}+-{e[0]:.3f} (theory {cth:.3f}) icpt {c[1]:.2f} chi2/dof {chi:.1f}/{dof}')
            # slope with theory-fixed + loglog term
            sel=N>=300
            c,e,chi,dof=wfit(N,ys,sel,extra=lambda n:np.log(np.log(n))); print(f' {lab} N>=300, T=a lnN+b+c lnlnN: a={c[0]:.3f}+-{e[0]:.3f} c={c[2]:.2f}+-{e[2]:.2f} chi2/dof {chi:.1f}/{dof}')
