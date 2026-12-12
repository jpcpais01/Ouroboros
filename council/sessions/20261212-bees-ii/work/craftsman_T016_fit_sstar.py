# Mechanism-level offset model: Delta(N) = a + b*log_phi s*(N), s* = saddle (tilt) of the tower MGF at the first-moment level x_c: BR(x_c)=ln N.
import numpy as np, json, math
from scipy.optimize import brentq
from craftsman_T016_tower import br_neglogP, phi
d=json.load(open('craftsman_T016_t1_dense.json')); e=np.array([x['e'] for x in d]); off=np.array([x['off'] for x in d])
lnN=e*math.log(10); lphi=math.log(phi)
S=[]; X=[]
for L in lnN:
    x=brentq(lambda x:br_neglogP(x)[0]-L,3.0,900.0,xtol=1e-9); X.append(x); S.append(br_neglogP(x)[1])
S=np.array(S); X=np.array(X)
np.save('craftsman_T016_sstar.npy',np.c_[e,X,S])
xphi=lnN/lphi
for lo in (4,10,20,40):
    m=e>=lo
    for name,G in (("a+b log_phi s*",np.log(S)/lphi),("a+b log_phi s* (b=1 fixed)",None)):
        if G is None:
            a=np.mean(off[m]-np.log(S[m])/lphi); r=off[m]-a-np.log(S[m])/lphi; print(f"range>=1e{lo} {name}: a={a:.4f} rms={math.sqrt((r**2).mean()):.4f}"); continue
        A=np.c_[np.ones(m.sum()),G[m],np.cos(2*np.pi*xphi[m]),np.sin(2*np.pi*xphi[m])]
        co,*_=np.linalg.lstsq(A,off[m],rcond=None); r=off[m]-A@co; print(f"range>=1e{lo} {name}: coef={np.round(co,4)} rms={math.sqrt((r**2).mean()):.4f}")
print("x_c, s* at N=1e4,1e20,1e100:",[(X[i],S[i]) for i in (np.argmin(abs(e-4)),np.argmin(abs(e-20)),np.argmin(abs(e-100)))])
