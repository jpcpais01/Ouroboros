import numpy as np, json
from scipy.optimize import fsolve
phi=(1+5**.5)/2
def c2(r):
    f=lambda q:[np.exp((q[0]-1)+r*(q[1]-1))-q[0], np.exp((q[0]-1)/r)-q[1]]
    q=fsolve(f,[.3,.5],xtol=1e-14)
    J=np.array([[q[0],r*q[0]],[q[1]/r,0]])   # dF_i/ds_j at q (F->F: qF; F->M: r*qF ; M->F: qM/r)
    rho=max(abs(np.linalg.eigvals(J)))
    return q,rho,1/np.log(phi)+1/np.log(1/rho)
for r in [0.1,0.25,0.5,1,2,4,10]:
    q,rho,c=c2(r); print('r=%g q=%s rho=%.5f c2=%.4f'%(r,np.round(q,5),rho,c))
# Perron root of mean matrix
for r in [.1,1,7]: print('mean-matrix root r=%g'%r, max(np.linalg.eigvals(np.array([[1,r],[1/r,0]]))).real, phi)
# diploid
q=fsolve(lambda q:np.exp(2*(q-1))-q,.2)[0]; print('dip q',q,'c2 (log2 units)',(1/np.log(2)+1/np.log(1/(2*q)))/ (1/np.log(2)))
# excess fits
for name,f,c1 in [('haplo','data/t16_haplo_r1_K2048.json',1/np.log(phi)),('dip','data/t16_dip_K2048.json',1/np.log(2))]:
    d=json.load(open(f)); Ns=np.array(sorted(map(int,d))); m=np.array([np.mean(d[str(n)]['mrca']) for n in Ns])
    ex=m-c1*np.log(Ns); 
    for lab,x in [('lnlnlnN',np.log(np.log(np.log(Ns)))),('lnlnN',np.log(np.log(Ns)))]:
        A=np.vstack([x,np.ones_like(x)]).T; co=np.linalg.lstsq(A,ex,rcond=None)[0]; res=ex-A@co
        print(name,lab,'coef',co.round(3),'rms',np.sqrt((res**2).mean()).round(3), 'predicted coef(lnlnln)=',round(c1,3))
    print(name,'N',Ns,'excess',ex.round(2))
