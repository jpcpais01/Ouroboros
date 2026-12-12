# First-moment (thin-lineage) prediction for T_IAP from the exact Poisson descendant chain, r=1.
# E_bad(t) = max_{k0} (N_F P_bad^F + N_M P_bad^M),  P_bad = sum over retained states at k0 of
#   P(state) * max(0, (1 - qF^F qM^M) - exp(-N(uF uM+uF)))      [alive at t, not covering everybody]
import numpy as np, math, sys
from scipy.stats import poisson
from scipy.optimize import fsolve
q=fsolve(lambda v:[v[0]-math.exp(v[0]+v[1]-2),v[1]-math.exp(v[0]-1)],[0.3,0.5])
qF,qM=q
Fmax=int(sys.argv[1]) if len(sys.argv)>1 else 160
K0MAX=int(sys.argv[2]) if len(sys.argv)>2 else 70
S=np.arange(2*Fmax+1); Fv=np.arange(Fmax+1)
pm=poisson.pmf(Fv[None,:],S[:,None]); pf=poisson.pmf(Fv[None,:],Fv[:,None])
def step(P):
    G=np.zeros((Fmax+1,2*Fmax+1))
    for F in range(Fmax+1): G[F,F:F+Fmax+1]=P[F,:]
    return (G@pm).T@pf
dists={}
for name,start in (('F',(1,0)),('M',(0,1))):
    P=np.zeros((Fmax+1,Fmax+1)); P[start]=1.0
    dists[name]=[P.copy()]
    for k in range(K0MAX):
        P=step(P); P[0,0]=0.0   # drop the dead state (kept separately)
        dists[name].append(P.copy())
Fi,Mi=np.meshgrid(np.arange(Fmax+1),np.arange(Fmax+1),indexing='ij')
alive=1-qF**Fi*qM**Mi
def Ebad(N,k0,t):
    tot=0.0
    for name in 'FM':
        P=dists[name][k0]
        fF=Fi/N; fM=Mi/N
        # mean-field for t-k0-1 steps then Poisson final
        for s in range(t-k0-1):
            fF,fM=fF+fM-fF*fM, fF   # in f-variables (accurate for f small; for large f use u below)
        # careful for large f: recompute via u
        uF=1-fF; uM=1-fM
        expo=N*(uF*uM+uF)
        full=np.exp(-np.clip(expo,0,700))
        bad=np.maximum(alive-full,0)*P
        tot+=N*bad.sum()
    return tot
if __name__=="__main__":
    lp=math.log((1+5**.5)/2)
    rho=(qF+math.sqrt(qF**2+4*qF*qM))/2
    c2=1/lp+1/math.log(1/rho); print("qF,qM,rho",qF,qM,rho,"c2",c2)
    for e in (2,3,4,5,6,8,10,15,20):
        N=10.0**e
        best=0
        for t in range(5,300):
            E=max(Ebad(N,k0,t) for k0 in range(2,min(t,K0MAX),max(1,min(t,K0MAX)//12)) )
            if E>=1.0: best=t
            if t>best+25: break
        print("N=1e%d  T_IAP_pred(first moment)=%d   c2*lnN=%.2f  c1*lnN=%.2f"%(e,best+1,c2*math.log(N),math.log(N)/lp),flush=True)
