# VISIONARY T029: Pareto tail of w(y)=y d(B(y))/kappa over 3∤y in dyadic windows, larger range (A=2^25, X=2^31).
import numpy as np, math, sys
kap=2/math.log(4/3)
d=np.fromfile(sys.argv[1],dtype=np.uint64).astype(np.float64)/(float(sys.argv[2])/2)
ts=(2,4,8,16,32,64,128,256)
print(" j   t^2 N(w>t)/Y  for t=",ts,"   E[w^2]  Y*sum d^2  max w/Y^.5   (Y counts all y in window)")
for j in range(14,25):
    Y=2**j; y=np.arange(Y,2*Y); w=y*d[Y:2*Y]/kap
    print("%2d "%j+" ".join("%.3f"%(t*t*(w>t).sum()/Y) for t in ts)+"   %.2f  %.1f  %.3f"%((w**2).mean(), Y*(d[Y:2*Y]**2).sum(), w.max()/Y**.5))
