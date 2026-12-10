# VISIONARY T029: distributional Green law. Compare the empirical law of w(y)=y d(B(y))/kappa over y in [2^j,2^(j+1))
# with the Haar law of the 3-adic density f_15 (Kolmogorov distance, quantiles).
import numpy as np, math, sys
kap=2/math.log(4/3)
d=np.fromfile(sys.argv[1],dtype=np.uint64).astype(np.float64)/(float(sys.argv[2])/2)
f=np.sort(np.load('visionary_idea_fn_15.npy'))
qs=[.5,.7,.9,.99,.999]
print("Haar f15 quantiles", " ".join("%.3f"%np.quantile(f,q) for q in qs))
for j in (15,17,19,21):
    Y=2**j; w=np.sort(np.arange(Y,2*Y)*d[Y:2*Y]/kap)
    grid=np.concatenate([w,f]); grid=np.unique(np.quantile(grid,np.linspace(0,1,4001)))
    Fw=np.searchsorted(w,grid,side='right')/len(w); Ff=np.searchsorted(f,grid,side='right')/len(f)
    print("j=%d KS=%.4f  quantiles"%(j,np.abs(Fw-Ff).max())," ".join("%.3f"%np.quantile(w,q) for q in qs))
