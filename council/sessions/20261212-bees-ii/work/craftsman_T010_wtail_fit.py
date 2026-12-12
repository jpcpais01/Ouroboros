import numpy as np
phi=(1+5**.5)/2
R=np.load('craftsman_T010_wtail_K2500.npy')   # k=1..10 x xs
xs=np.array([2,3,5,8,10,12,15,20,25,30,40,50,60]); K=2500
ext=[]
for j,x in enumerate(xs):
    ks=[k for k in range(1,11) if x*phi**k < 0.8*1.39*K]   # reach safe
    k3=ks[-3:]
    p=[R[k-1][j] for k in k3]
    # Aitken on P_k
    d1=p[1]-p[0]; d2=p[2]-p[1]
    if d1!=0 and d2!=0 and d2/d1<1:
        pinf=p[2]+d2*(d2/d1)/(1-d2/d1)
        ratio=d2/d1
    else: pinf=p[2]; ratio=np.nan
    ext.append((x,k3,p[2],pinf,ratio))
    print(f"x={x:3d} ks={k3} P_k={p[2]:.4e} Aitken P_inf={pinf:.4e} ratio={ratio:.3f}  -lnP/x={-np.log(pinf)/x:.4f}")
x=np.array([e[0] for e in ext],float); c=-np.log(np.array([e[3] for e in ext]))
# fits on x>=5
m=x>=5
for name,basis in [("c x ln x + d x",lambda x:np.c_[x*np.log(x),x]),
                   ("c x ln x + d x + e",lambda x:np.c_[x*np.log(x),x,np.ones_like(x)]),
                   ("a x + b x lnln... (x ln ln x)",lambda x:np.c_[x*np.log(np.log(x)),x,np.ones_like(x)]),
                   ("a x + b",lambda x:np.c_[x,np.ones_like(x)]),
                   ("a x^g",None)]:
    if basis is None:
        # power law fit in log space
        A=np.c_[np.log(x[m]),np.ones(m.sum())]; co,res,_,_=np.linalg.lstsq(A,np.log(c[m]),rcond=None)
        pred=np.exp(A@co); print(name,"exponent",co[0],"coef",np.exp(co[1]),"max rel err",np.max(np.abs(pred/c[m]-1)))
        continue
    A=basis(x[m]); co,res,_,_=np.linalg.lstsq(A,c[m],rcond=None); pred=A@co
    print(name,"coef",co,"max rel err",np.max(np.abs(pred/c[m]-1)))
# local slope  dc/dx between neighbours
print("local slope s=d(-lnP)/dx and s/ln x:")
for i in range(len(x)-1):
    xm=(x[i]+x[i+1])/2; s=(c[i+1]-c[i])/(x[i+1]-x[i]); print(f" x~{xm:5.1f}  s={s:.4f}  s/ln(xm)={s/np.log(xm):.4f}")
