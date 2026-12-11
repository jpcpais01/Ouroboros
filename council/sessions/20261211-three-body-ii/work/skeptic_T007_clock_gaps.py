"""SKEPTIC opening idea round: (1) Phi_min(m) = min over shapes of (Q-U/I)/U^3;
(2) syzygy-free intervals of L=0, E=-1 equal-mass solutions vs the proven bound 3*pi and the
    Lagrange homothetic lifetime 3*pi/sqrt(2).  Numerical evidence only."""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
rng=np.random.default_rng(20261211)
def shape_funcs(m,p):
    # triangle q0=0,q1=(1,0),q2=p ; returns Q,U,I
    q=np.array([[0,0],[1,0],[p[0],p[1]]],float); M=m.sum()
    q=q-(m[:,None]*q).sum(0)/M
    I=(m*(q**2).sum(1)).sum(); U=0;Q=0
    for i in range(3):
        for j in range(i+1,3):
            r=np.linalg.norm(q[i]-q[j]); U+=m[i]*m[j]/r; Q+=(m[i]+m[j])/r**3
    return Q,U,I
def Phi(m,p):
    Q,U,I=shape_funcs(m,p); return (Q-U/I)/U**3
SKIP1 = len(sys.argv)>1 and sys.argv[1]=="--dyn"
print("(1) Phi_min(m): minimum over shapes (grid + local refinement)")
for m in [np.array([1.,1,1]),np.array([1.,1,.5]),np.array([1.,1,.1]),np.array([1.,1,.01]),np.array([1.,2,3]),np.array([1.,.1,.01]),np.array([1.,1,10]),np.array([1.,1,100])]:
    best=(np.inf,None)
    # shape sphere via p in the plane (stereographic-like): sample log-radial grid
    for rr in np.exp(np.linspace(-6,6,241)):
        for th in np.linspace(0,np.pi,181):
            for c in ([0,0],[1,0]):
                p=[c[0]+rr*np.cos(th),c[1]+rr*np.sin(th)]
                if abs(p[1])<1e-12 and (abs(p[0])<1e-9 or abs(p[0]-1)<1e-9): continue
                f=Phi(m,p)
                if f<best[0]: best=(f,p)
    res=minimize(lambda p:Phi(m,p),best[1],method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-15})
    Q,U,I=shape_funcs(m,res.x)
    print(f"  m={m}: Phi_min={res.fun:.8f} at p=({res.x[0]:.5f},{res.x[1]:.5f});  pi/sqrt(Phi_min)={np.pi/np.sqrt(res.fun):.4f};  equal-mass formula 1/(9 m^5) -> {1/9 if np.allclose(m,1) else float('nan'):.8f}")
def rhs(t,s,m):
    q=s[:6].reshape(3,2); v=s[6:].reshape(3,2); a=np.zeros((3,2))
    for i in range(3):
        for j in range(3):
            if i!=j:
                d=q[j]-q[i]; a[i]+=m[j]*d/np.linalg.norm(d)**3
    return np.concatenate([v.ravel(),a.ravel()])
def prep(q,v,m):
    M=m.sum(); q=q-(m[:,None]*q).sum(0)/M; v=v-(m[:,None]*v).sum(0)/M
    I=(m*(q**2).sum(1)).sum(); L=(m*(q[:,0]*v[:,1]-q[:,1]*v[:,0])).sum(); w=L/I
    v=v+w*np.stack([q[:,1],-q[:,0]],1)
    def energy(q,v):
        U=sum(m[i]*m[j]/np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1,3))
        return .5*(m*(v**2).sum(1)).sum()-U
    E=energy(q,v)
    return q,v,E
def area(s):
    q=s[:6].reshape(3,2); u=q[1]-q[0]; w=q[2]-q[0]; return u[0]*w[1]-u[1]*w[0]
def rmin(t,s,m):
    q=s[:6].reshape(3,2); return min(np.linalg.norm(q[i]-q[j]) for i in range(3) for j in range(i+1,3))-1e-4
rmin.terminal=True
def gaps(q,v,m,tmax,first_only=False):
    q,v,E=prep(q,v,m)
    if E>=0: return None
    lam=-E  # rescale to E=-1: q->lam q, v->v/sqrt(lam), t->lam^{3/2} t
    q=q*lam; v=v/np.sqrt(lam)
    ev=lambda t,s,m:area(s)
    ev.terminal=first_only
    sol=solve_ivp(rhs,[0,tmax],np.concatenate([q.ravel(),v.ravel()]),args=(m,),method='DOP853',rtol=1e-11,atol=1e-13,events=[ev,rmin])
    tz=sol.t_events[0]
    ended = sol.t[-1]
    g=np.diff(tz) if len(tz)>1 else np.array([])
    # also count the censored first/last stretches as lower bounds of syzygy-free time (collision-free part only)
    first = tz[0] if len(tz) else ended
    last = ended-(tz[-1] if len(tz) else 0)
    return g, first, last, ended
m=np.array([1.,1,1])
print("(2) equal masses, L=0, E=-1 after rescaling; proven bound 3*pi =",3*np.pi,"; homothetic lifetime 3*pi/sqrt2 =",3*np.pi/np.sqrt(2))
allg=[]; cens=0
for k in range(400):  # 400 runs, t<=60: about 8 minutes
    q=rng.normal(size=(3,2)); v=rng.normal(size=(3,2))*rng.uniform(0,1.0)
    out=gaps(q,v,m,60.0)
    if out is None: continue
    g,first,last,ended=out
    allg+=list(g); cens=max(cens,first,last)
allg=np.array(allg)
print(f"  random initial data: {len(allg)} complete syzygy gaps; max gap={allg.max():.4f}; mean gap={allg.mean():.4f}; longest censored (start/end) syzygy-free stretch={cens:.4f}")
print("  near the Lagrange homothetic orbit (equilateral at rest + perturbation eps): two-sided syzygy-free time = 2*first syzygy time by time symmetry of brake data")
for eps in [1e-1,3e-2,1e-2,3e-3,1e-3]:
    q0=np.array([[1,0],[-.5,np.sqrt(3)/2],[-.5,-np.sqrt(3)/2]])
    best=0
    for trial in range(6):
        q=q0+eps*rng.normal(size=(3,2)); v=np.zeros((3,2))
        out=gaps(q,v,m,12.0,first_only=True)
        g,first,last,ended=out
        best=max(best,2*first)
    print(f"    eps={eps:g}: max over 6 trials of (2 x time from rest to first syzygy) = {best:.4f}")
print("  free fall from rest at random shapes (brake orbits): syzygy-free time containing the brake instant = 2*first")
bb=[]
for k in range(600):
    q=rng.normal(size=(3,2)); v=np.zeros((3,2))
    out=gaps(q,v,m,12.0,first_only=True)
    g,first,last,ended=out
    bb.append((2*first,q.copy()))
bb.sort(key=lambda x:-x[0])
print("    top five:",[round(b[0],4) for b in bb[:5]])
