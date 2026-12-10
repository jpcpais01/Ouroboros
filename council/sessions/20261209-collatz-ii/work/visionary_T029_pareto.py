# VISIONARY T029: Pareto tail and pair-coalescence (second moment) of integer basin weights w(y)=y d(B(y))/kappa,
# per dyadic window [Y,2Y); compared with the 3-adic density f_n (||f_n||_2^2 and Haar tail).
import numpy as np, sys, math
kap=2/math.log(4/3)
def load(fn,X):
    V=np.fromfile(fn,dtype=np.uint64).astype(np.float64)
    return V/(X/2)
for fn,X in [(sys.argv[1],float(sys.argv[2]))]+([(sys.argv[3],float(sys.argv[4]))] if len(sys.argv)>3 else []):
    d=load(fn,X); A=len(d); y=np.arange(A,dtype=np.float64)
    print("file",fn,"X=%g"%X,"d(4616)=%.4f"%d[4616])
    print(" j  E[w]  E[w^2]  Y*sum d^2/(kap^2/2)  t^2 N(w>t)/Y for t=2,4,8,16,32,64   max w  max w/Y^.5")
    for j in range(8,22):
        Y=2**j; w=y[Y:2*Y]*d[Y:2*Y]/kap
        tails=[t*t*(w>t).sum()/Y for t in (2,4,8,16,32,64)]
        s2=Y*(d[Y:2*Y]**2).sum()
        print("%2d %.3f %.3f %.3f  "%(j,w.mean(),(w**2).mean(),s2/(kap**2/2))+" ".join("%.3f"%t for t in tails)+"   %.1f %.3f"%(w.max(),w.max()/Y**.5))
