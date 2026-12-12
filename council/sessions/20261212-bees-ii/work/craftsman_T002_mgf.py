# Rigorous (Chernoff) lower bound for T_MRCA:  P(T<=tau) <= (1+r)N * exp( min_theta [ Z0*g^tau(theta) - theta*phi*N ] )
# Z = F + c M, c = 1/(r*phi);  one-step: E[e^{theta Z'} | F,M] <= exp(g(theta) Z),
# g(theta)=max( (e^t-1)+r(e^{ct}-1), phi (e^t-1) ).  Full coverage <=> Z_tau >= N(1+rc)=phi N.
import math, numpy as np
phi=(1+5**.5)/2
def g(t,r=1.0):
    c=1/(r*phi)
    return max((math.exp(t)-1)+r*(math.exp(c*t)-1), phi*(math.exp(t)-1))
def logbound(N,tau,r=1.0):
    c=1/(r*phi)
    best=0.0
    # theta_tau on a log grid; iterate backwards; abort if explodes
    for lt in np.linspace(math.log(1e-14),math.log(2.0),400):
        t=math.exp(lt); th=t; ok=True
        for _ in range(tau):
            th=g(th,r)
            if th>600: ok=False;break
        if not ok: continue
        val=th*1.0-t*phi*N     # Z0<=1
        best=min(best,val)
    return best
for r in (1.0,0.5,2.0):
  print("r=",r,"max over theta of g-components check:",[ (t, (math.exp(t)-1)+r*(math.exp(t/(r*phi))-1) - phi*(math.exp(t)-1)) for t in (0.01,1.0)])
  for e in (2,3,4,5,6,8,10):
    N=10.0**e
    # smallest tau with  log(2N)+logbound >= log(0.5)
    tau=1
    while math.log((1+r)*N)+logbound(N,tau,r) < math.log(0.5): tau+=1
    print("  N=1e%d  rigorous: P(T_MRCA<=%d)<=0.5 fails first at tau=%d  => P(T<=%d)<=0.5;  log_phi N=%.2f  log_phi(N/lnN)=%.2f"%(e,tau-1,tau,tau-1,math.log(N)/math.log(phi),math.log(N/math.log(N))/math.log(phi)))
