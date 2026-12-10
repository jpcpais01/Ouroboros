# CRAFTSMAN T002: fit the excess D(n) = -ln(T/M) - E(n) on n=8..20 and extrapolate ln T(n).
import numpy as np
from math import log, lgamma
exec(open('craftsman_T002_heuristic.py').read().split('print(" n')[0])
def lnM_asym(n): return lgamma(2*n+1)-2*n*log(2)-0.5    # Bender-Canfield / O'Neil for s=2
for n in [20,50,100,150]: print("check lnM asym", n, log(M(n)), lnM_asym(n))
def N3np(n):
    a=np.arange(1,n,dtype=np.int64); G=np.gcd.outer(a,a)-1; w=(n-a).astype(np.float64)
    return 2*float(w@G.astype(np.float64)@w)
def E(n): return (2/n)**3*N3np(n)
ns=list(range(8,21)); D=[-log(T[n-1]/M(n))-E(n) for n in ns]
for n,d in zip(ns,D): print(n, round(d,3), round(d/n,4))
x=np.array(ns,float); D=np.array(D)
g,c=np.polyfit(x,D,1); print("linear fit D ~ %.4f n + %.3f"%(g,c))
A2=np.vstack([x*np.log(x),x,np.ones_like(x)]).T; (g2a,g2b,c2),*_=np.linalg.lstsq(A2,D,rcond=None)
print("fit D ~ %.4f n ln n + %.4f n + %.3f"%(g2a,g2b,c2))
grid=list(range(20,200,5))+list(range(200,1000,25))+list(range(1000,6001,250))
vals={n:(lnM_asym(n)-E(n)) for n in grid}
for label,f in [("pure Poisson",lambda n: vals[n]),("linear corr",lambda n: vals[n]-(g*n+c)),("nlogn corr",lambda n: vals[n]-(g2a*n*log(n)+g2b*n+c2))]:
    zero=next((n for n in grid if f(n)<0),None); mx,nmx=max((f(n),n) for n in grid)
    print(label, "max lnT=%.1f at n~%d; first grid n with expected count<1: %s"%(mx,nmx,zero))
for n in [50,100,200,500,1000,2000,4000,6000]: print(n,"E/(n ln n)=%.4f  (24/pi^2=%.4f)  (E-24/pi^2 n ln n)/n=%.4f"%(E(n)/(n*log(n)),24/np.pi**2,(E(n)-24/np.pi**2*n*log(n))/n))
