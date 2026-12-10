# Fourier analysis in u=log2 X of the normalized counting functions R_a(u)=N_a(2^u)/2^u
import numpy as np, sys
d=np.loadtxt('craftsman_T00x_ripple_U31.out')
u=d[:,0];X=d[:,1];N=d[:,2:]
names=[4616,1532,1730,1100,1171,1054,1069,5]
u0=float(sys.argv[1]) if len(sys.argv)>1 else 20.0
m=(u>=u0)
uu=u[m]
lam=np.log2(3)
print("window u in [%.1f,31], %d points"%(u0,m.sum()))
print("q   ||q log2 3||  " + " ".join("%10d"%a for a in names))
res={}
for r,a in enumerate(names):
    R=N[m,r]/X[m]
    # detrend with a quadratic in u, relative units
    p=np.polyfit(uu,R,2); rel=R/np.polyval(p,uu)-1
    res[a]=rel
for q in range(1,61):
    th=abs(q*lam-round(q*lam))
    amps=[]
    for a in names:
        rel=res[a]; c=2*np.trapezoid(rel*np.exp(-2j*np.pi*q*uu),uu)/(uu[-1]-uu[0])
        amps.append(abs(c))
    print("%2d  %.4f   "%(q,th)+" ".join("%10.2e"%x for x in amps))
