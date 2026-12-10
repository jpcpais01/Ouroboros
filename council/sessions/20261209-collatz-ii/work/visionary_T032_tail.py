# VISIONARY T032: the exponent 2. (a) 3-adic: Haar tail t^2 P(f_n>t), size-biased tail t*mu(f_n>=t), L2 norm vs n.
# (b) integers: same statistics for w(y)=y d(B(y))/kappa on y in [2^j,2^(j+1)) (exact visit counts, X=2^31).
import numpy as np, math, sys
kap=2/math.log(4/3)
ts=(2,4,8,16,32,64,128,256)
print("(a) 3-adic f_n (Haar on Z/3^n):")
print(" n  ||f||2^2  incr   t^2*Haar(f>t) t=",ts,"   t*mu(f>=t) (mu=f dx)")
prev=None
for n in range(6,16):
    f=np.load('visionary_idea_fn_%d.npy'%n).astype(np.float64)
    l2=(f*f).mean()
    hz=" ".join("%.3f"%(t*t*(f>t).mean()) for t in ts)
    sb=" ".join("%.3f"%(t*(f*(f>=t)).mean()) for t in ts)
    print("%2d %.4f %s  %s   %s"%(n,l2,"%.4f"%(l2-prev) if prev is not None else "  -   ",hz,sb)); prev=l2
print("lower bound (proven): t*mu(g>=t) >= 1/6 = 0.167 for t>=1/2")
if len(sys.argv)>1:
    d=np.fromfile(sys.argv[1],dtype=np.uint64).astype(np.float64)/(float(sys.argv[2])/2)
    print("(b) integers, w=y d(B(y))/kappa, window [2^j,2^(j+1)), X=%g"%float(sys.argv[2]))
    print(" j  Y*sum d^2/kap^2 = E[w^2]   t*(sum_{w>=t} d)/(sum d) t=",ts)
    for j in range(12,25):
        Y=2**j; y=np.arange(Y,2*Y); dd=d[Y:2*Y]; w=y*dd/kap
        sb=" ".join("%.3f"%(t*dd[w>=t].sum()/dd.sum()) for t in ts)
        print("%2d %.2f   sum d = %.3f   %s"%(j,(w*w).mean(),dd.sum(),sb))
