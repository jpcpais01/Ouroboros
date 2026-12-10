"""VISIONARY: fit tau = T|E|^{3/2} against (i) word length L, (ii) hyperbolic length ell, (iii) additive digit law
tau ~ sum over CF digits of the PSL(2,Z) class of a per-digit cost c(a)."""
import numpy as np, math, sys, io, contextlib
sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()):
    import visionary_T002_lr as V
from visionary_T002_modular import data, expand, reduce_cyc, mat
rows=[]
for name,p1,p2,T,w,E in data:
    ww=reduce_cyc(expand(w)); M=mat(ww)
    s=V.cf_period([list(r) for r in M])
    if len(s)%2: s=s+s
    tr=abs(M[0][0]+M[1][1]); ell=2*math.acosh(tr/2)
    # full sequence of M = root sequence repeated so that hyperbolic length matches
    G=[[1,0],[0,1]]
    for i,e in enumerate(s):
        E_=[[1,e],[0,1]] if i%2==0 else [[1,0],[e,1]]
        G=[[G[0][0]*E_[0][0]+G[0][1]*E_[1][0],G[0][0]*E_[0][1]+G[0][1]*E_[1][1]],[G[1][0]*E_[0][0]+G[1][1]*E_[1][0],G[1][0]*E_[0][1]+G[1][1]*E_[1][1]]]
    rep=round(ell/(2*math.acosh((G[0][0]+G[1][1])/2)))
    full=s*rep
    if E is None: E=3*(p1*p1+p2*p2)-2.5
    tau=T*abs(E)**1.5
    rows.append((name,tau,len(ww),ell,full.count(1),full.count(2),full.count(4),sum(full)))
    print(f"{name:20s} tau={tau:8.3f} L={len(ww):3d} ell={ell:8.3f} digits: #1={full.count(1)} #2={full.count(2)} #4={full.count(4)} sum={sum(full)}")
names=[r[0] for r in rows]; tau=np.array([r[1] for r in rows])
def report(lbl,Xm):
    c,*_=np.linalg.lstsq(Xm,tau,rcond=None); res=tau-Xm@c
    print(f"{lbl:38s} coef={np.round(c,4)} rms rel={np.sqrt(np.mean((res/tau)**2)):.4f} max rel={np.max(abs(res/tau)):.4f}")
A=np.array([[r[2]] for r in rows],float); report("tau=k*L",A)
A=np.array([[r[3]] for r in rows],float); report("tau=k*ell",A)
A=np.array([[r[7]] for r in rows],float); report("tau=k*(sum of CF digits)",A)
A=np.array([[r[4],r[5]+2*r[6]] for r in rows],float); report("tau=c1*#1+c2*(#2+2#4) [c(a) linear]",A)
A=np.array([[r[4],r[5],r[6]] for r in rows],float); report("tau=c1*#1+c2*#2+c4*#4",A)
