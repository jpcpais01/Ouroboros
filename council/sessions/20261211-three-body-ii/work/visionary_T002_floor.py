"""VISIONARY T002: (a) catalogue test of the Lagrange floor  T* >= (pi/sqrt2) (sum m_i m_j)^{3/2} / M^{1/2};
(b) Schubart's collinear orbit (equal masses) as the natural killer of a *universal* floor."""
import csv, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
D='../../20261210-three-body/work/data/'
def lag(m1,m2,m3):
    return np.pi/np.sqrt(2)*(m1*m2+m1*m3+m2*m3)**1.5/np.sqrt(m1+m2+m3)
print("T*_Lagrange(1,1,1) = 3 pi/sqrt2 = %.6f ; T*_Euler(1,1,1) = 5 pi/2 = %.6f ; Kepler pair pi/2 = %.6f"%(lag(1,1,1),2.5*np.pi,np.pi/2))
for f in ['euler6333_PR.csv','liao2017_equal_mass.csv','sofia_chor462.csv','sofia_sat821.csv']:
    r=[float(x['Tstar']) for x in csv.DictReader(open(D+f))]
    print("%-26s n=%5d  min T* = %.6f  min/T*_Lag = %.4f"%(f,len(r),min(r),min(r)/lag(1,1,1)))
rows=list(csv.DictReader(open(D+'liao2018_unequal_mass.csv')))
best={}
for x in rows:
    m3=float(x['m3']); ts=float(x['Tstar']); T=float(x['T']); v1=float(x['v1']); v2=float(x['v2'])
    # recompute T* from the initial condition (Li-Liao: r1=(-1,0), r2=(1,0), r3=0, v1=v2=(v1,v2), v3=-2 v1/m3)
    K=0.5*2*(v1*v1+v2*v2)+0.5*m3*(4*(v1*v1+v2*v2)/m3**2); U=0.5+2*m3; E=K-U
    tsr=T*abs(E)**1.5
    q=tsr/lag(1,1,m3)
    if m3 not in best or q<best[m3][0]: best[m3]=(q,tsr,ts,x['cls'],x['n'])
print("unequal masses (1,1,m3): n=%d; per m3: min T*/T*_Lag, T* (recomputed), T* (catalogue), orbit"%len(rows))
for m3 in sorted(best): print("  m3=%.2f  ratio=%.4f  T*=%.4f  (cat %.3f)  %s %s   T*_Lag=%.4f"%((m3,)+best[m3]+(lag(1,1,m3),)))

# ---- Schubart orbit, equal masses, collinear x1<x2<x3; binary collisions regularised by velocity swap at r=eps
def rhs(t,z):
    x1,x2,x3,v1,v2,v3=z
    a=x2-x1; b=x3-x2; c=x3-x1
    return [v1,v2,v3, 1/a**2+1/c**2, -1/a**2+1/b**2, -1/b**2-1/c**2]
eps=1e-7
def shoot(w):
    z0=[-1,0,1,-w/2,w,-w/2]
    ev=lambda t,z: z[2]-z[1]-eps
    ev.terminal=True; ev.direction=-1
    s=solve_ivp(rhs,(0,50),z0,method='DOP853',rtol=1e-12,atol=1e-14,events=ev)
    return s.y[3,-1], s.t[-1], s.y[:,-1]
ws=np.linspace(0.3,1.9,17); vals=[shoot(w)[0] for w in ws]
print("\nSchubart shooting: v1 at the 2-3 collision vs w:", ["%.3f"%v for v in vals])
for i in range(len(ws)-1):
    if vals[i]*vals[i+1]<0:
        w=brentq(lambda w:shoot(w)[0],ws[i],ws[i+1],xtol=1e-13)
        v1c,tc,zc=shoot(w)
        # remaining time to collision from r=eps: r ~ (9 mu_rel/2)^{1/3} tau^{2/3}, mu_rel=2  ->  tau = eps^{1.5}/3
        tq=tc+eps**1.5/3
        E=0.5*(w*w+2*(w/2)**2)-(1+1+0.5)
        T=4*tq
        print("w=%.10f  E=%.10f  quarter period=%.10f  T=%.8f  T*=T|E|^1.5=%.8f   T*/T*_Lag=%.5f   (pair floor for two colliding pairs: %.5f)"%(w,E,tq,T,T*abs(E)**1.5,T*abs(E)**1.5/lag(1,1,1),np.pi/np.sqrt(2)*2**1.5/3**.5))
