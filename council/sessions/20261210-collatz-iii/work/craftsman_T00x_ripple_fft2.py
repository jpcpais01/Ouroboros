# Unaliased spectrum (600 samples/octave) of rel_a(u) = R_a(u)/trend - 1, u in [u0,31]; top peaks,
# comparison with the averaged-renewal modes, and the phase test arg(c_q) vs q*log2(a).
import numpy as np, sys
from scipy.optimize import fsolve
d=np.loadtxt('craftsman_T00x_ripple_U31_S600.out.gz')
u=d[:,0];X=d[:,1];N=d[:,2:]
names=[4616,1532,1730,1100,1171,1054,1069,5]
u0=20.0; m=(u>=u0); uu=u[m]; L=uu[-1]-uu[0]
lam=np.log2(3); m1=1-lam/2
def phi(x): return 0.5*np.exp(1j*x)+0.5*np.exp(1j*x*(1-lam))
def dphi(x): return 0.5j*np.exp(1j*x)+0.5j*(1-lam)*np.exp(1j*x*(1-lam))
def zero(q):
    f=lambda v:[(1-phi(v[0]+1j*v[1])).real,(1-phi(v[0]+1j*v[1])).imag]
    s=fsolve(f,[2*np.pi*q,0.0]); return s[0]+1j*s[1]
rel={}
for r,a in enumerate(names):
    R=N[m,r]/X[m]; p=np.polyfit(uu,R,2); rel[a]=R/np.polyval(p,uu)-1
Q=np.arange(1,311)
C={a:np.array([2*np.trapezoid(rel[a]*np.exp(-2j*np.pi*q*uu),uu)/L for q in Q]) for a in names}
gen=[1532,1730,1100,1171,1054,1069]
mean_amp=np.mean([abs(C[a]) for a in gen],axis=0)
order=np.argsort(-mean_amp)[:16]
print("Top 16 peaks (mean |c_q| over the 6 generic roots), window u in [%.0f,31]:"%u0)
print("  q   ||q log2 3||   mean|c_q|   pred(u=25.5 from u_a=10.4)   background median")
bg=np.median(mean_amp)
for i in sorted(order):
    q=Q[i]; z=np.conj(zero(q)) if zero(q).imag<0 else zero(q)
    amp=2*abs((1/(np.log(2)+1j*z))/(-1j*dphi(z)))/((1/np.log(2))/m1)
    dec=abs(zero(q).imag)
    print("%4d   %+.5f      %.2e       %.2e                 %.1e"%(q,q*lam-round(q*lam),mean_amp[i],amp*np.exp(-dec*(25.5-10.4)),bg))
print()
print("Phase test: psi_a = arg(c_q) + s*2*pi*q*log2(a) (mod 2pi), s=+1 and s=-1; constant across roots?")
for q in [12,41,53,106,306]:
    for s in [+1,-1]:
        ps=[(np.angle(C[a][q-1])+s*2*np.pi*q*np.log2(a))%(2*np.pi) for a in gen]
        R_=abs(np.mean(np.exp(1j*np.array(ps))))
        print("q=%3d s=%+d  psi="%(q,s)+" ".join("%5.2f"%p for p in ps)+"   resultant length %.3f"%R_)
