"""VISIONARY T002: parameter-free test of the elliptic-umbilic normal form  a z + 3 b conj(z)^2 + c eps = 0
for the eights at masses (1,1,m3), eps = m3 - 1.   Constants from the asymmetric (m3>1) branch only:
   (sigma_1 - sigma_2)^2 = A (eps + eps_c),   A = 0.67971, eps_c = 1.2107e-4   (visionary_T002_masslaw.out)
Predictions with u = 4 eps_c:
   Simo-type symmetric branch  : (sigma_3 - 5/6)^2 = (A/36) (sqrt(u - 12 eps) + sqrt(u))^2 , sigma_3 < 5/6
   Moore-type symmetric branch : (sigma_3 - 5/6)^2 = (A/36) (sqrt(u - 12 eps) - sqrt(u))^2 , sign of sigma_3-5/6 = -sign(eps)
   fold (Moore meets Simo) at eps = u/12 = eps_c/3 = +4.04e-5 ; no symmetric eight beyond."""
import numpy as np
exec(open('visionary_T002_masslaw.py').read().split("out={}")[0])
A=0.67971; ec=1.2107e-4; u=4*ec
def pred(eps,sgn):
    d=u-12*eps
    return None if d<0 else np.sqrt(A/36)*(np.sqrt(d)+sgn*np.sqrt(u))
def go(seq,y,tag):
    for m3 in seq:
        m=np.array([1,1,m3]); y,res=newton(y,T,m); (E,L,Ts,sh,vk,vu)=obs(y,T,m); eps=m3-1
        pm=pred(eps,-1); ps=pred(eps,+1)
        print("%s m3=%.5f  sigma_3-5/6=%+.6f  sigma_1-sigma_2=%+.2e  T*=%.9f  res=%.0e | predicted |.|: Moore %s  Simo %s"%(tag,m3,sh[2]-5/6,sh[0]-sh[1],Ts,res,"none" if pm is None else "%.6f"%abs(pm),"none" if ps is None else "%.6f"%ps),flush=True)
    return y
go([0.9999,0.9998,0.9996,0.9993,0.9990],y0.copy(),"from Moore, m3<1:")
go([1.00001,1.00002,1.00003,1.000035,1.00004,1.00005,1.00007],y0.copy(),"from Moore, m3>1:")
