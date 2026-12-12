"""Offset of the first-moment threshold: t2(N) - c2 ln N - log_phi ln N  (constant?)  and slope fits."""
import json, math, numpy as np
phi=(1+5**.5)/2; lp=math.log(phi); rho=0.564540; c2=1/lp+1/math.log(1/rho)
rows=json.load(open('data/intuitionist_T016_analysis.json'))
print(" N      t2     Tmean   t2-c2lnN  log_phi lnN  t2-c2lnN-log_phi lnN   Tmean-same")
X=[];Y=[]
for r in rows:
    N=r['N']; a=r['t2']-c2*math.log(N); b=math.log(math.log(N))/lp
    Tm=r.get('Tmean',float('nan'))
    print("%-7d %.2f  %.2f   %.2f      %.2f       %.2f              %.2f"%(N,r['t2'],Tm,a,b,a-b,Tm-c2*math.log(N)-b))
    X.append(math.log(N)); Y.append(r['t2'])
X=np.array(X);Y=np.array(Y)
for lo in (0,1,2):
    p=np.polyfit(X[lo:],Y[lo:],1); print("slope of t2 vs ln N, N>=%d: %.3f (c2=%.3f)"%(rows[lo]['N'],p[0],c2))
# with log_phi ln N regressor
A=np.vstack([X,np.log(X)/lp,np.ones_like(X)]).T
print("lstsq t2 = a lnN + b log_phi lnN + c :",np.linalg.lstsq(A,Y,rcond=None)[0])
