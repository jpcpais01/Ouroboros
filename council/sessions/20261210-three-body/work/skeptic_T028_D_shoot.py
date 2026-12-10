# SKEPTIC T028: D = hemisphere distance E_0 (zeta=0) -> E_1 (zeta=3) by geodesic shooting in the zeta-plane
# (independent of the Intuitionist's sphere code).  Metric lambda |dz|^2; geodesics z'' + (d_z log lambda) z'^2 = 0.
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
a,b=sp.symbols('a b',real=True)
r2=a**2+b**2
lam=((r2+3)**2+4*b**2)/((r2+3)*((a-1)**2+b**2)*((a+1)**2+b**2))
ll=sp.log(lam)
dz=sp.lambdify((a,b),(sp.diff(ll,a)-sp.I*sp.diff(ll,b))/2,'numpy')
lamf=sp.lambdify((a,b),lam,'numpy')
def rhs(t,y):
    z=y[0]+1j*y[1]; v=y[2]+1j*y[3]; acc=-dz(z.real,z.imag)*v*v
    return [v.real,v.imag,acc.real,acc.imag, np.sqrt(lamf(z.real,z.imag))*abs(v)]
def land(th):
    ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1
    y0=[0,0,np.cos(th),np.sin(th),0]
    s=solve_ivp(rhs,(0,1e3),y0,method='DOP853',rtol=1e-13,atol=1e-15,events=ev,first_step=1e-6)
    ye=s.y_events[0][0]; return ye[0], ye[4], ye
pass
th=brentq(lambda t: land(t)[0]-3.0, np.radians(60), np.radians(80), xtol=1e-15)
x,L,ye=land(th)
v=ye[2]+1j*ye[3]
print(f"D = {L:.10f} ; departure angle from +real axis at E_0 = {np.degrees(th):.6f} deg; arrival angle at E_1 vs real axis = {np.degrees(np.angle(-v)):.6f} deg")
print(f"6D = {6*L:.10f} ; D/pi = {L/np.pi:.8f}")
