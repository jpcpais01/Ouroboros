# Offset fits: Delta(N)=t1(N)-log_phi N for N=10^e, e in [4,100] (dense curve, step 0.2 in log10), r=1.
import numpy as np, json, math
phi=(1+5**.5)/2; lphi=math.log(phi)
d=json.load(open('craftsman_T016_t1_dense.json'))
e=np.array([x['e'] for x in d]); off=np.array([x['off'] for x in d]); ok=np.isfinite(off)
print("nan count",(~ok).sum())
lnN=e*math.log(10); xphi=lnN/lphi
forms={"const a":lambda L:np.zeros_like(L)[:,None][:,:0],
 "a+b lnln N":lambda L:np.log(L)[:,None],
 "a+b lnlnln N":lambda L:np.log(np.log(L))[:,None],
 "a-b/ln N":lambda L:(-1/L)[:,None],
 "a+b lnln N + c (lnln N)^2":lambda L:np.c_[np.log(L),np.log(L)**2],
 "a+b ln N^{1/2}... (sqrt)":lambda L:np.sqrt(L)[:,None],
}
res={}
for lo in (4,10,20,40):
    m=ok&(e>=lo)
    print(f"--- fit range 10^{lo}..10^100, {m.sum()} points")
    for name,g in forms.items():
        for per in (False,True):
            B=[np.ones(m.sum())]
            G=g(lnN[m]); B+= [G[:,i] for i in range(G.shape[1])]
            if per: B+=[np.cos(2*np.pi*xphi[m]),np.sin(2*np.pi*xphi[m])]
            A=np.array(B).T; co,*_=np.linalg.lstsq(A,off[m],rcond=None); r=off[m]-A@co
            rms=math.sqrt((r**2).mean()); k=A.shape[1]; aic=m.sum()*math.log((r**2).mean())+2*k
            print(f"{name:28s} periodic={per!s:5s} rms={rms:.4f} AIC={aic:8.1f} coef={np.round(co,4)}")
            res[(lo,name,per)]=(rms,aic,co.tolist())
# extrapolation: value at 10^100,10^200,10^1000 of the best 2-param forms (fit range 10^10..10^100, with periodic)
