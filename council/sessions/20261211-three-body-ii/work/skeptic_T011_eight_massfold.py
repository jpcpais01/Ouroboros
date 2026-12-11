"""SKEPTIC T011: the first law through the MASS FOLD of the figure-eight, and what it says about D-023.
Family: isosceles-symmetric eights, masses (1,1,m3), L=0, theta=0 (CRAFTSMAN's Euler-slice initial condition,
functions imported from craftsman_T002_firstlaw_lib.py).  Pseudo-arclength continuation in z=(mu,p,q,T),
mu = m3, from Moore's eight (mu=1) up through the fold and back to mu=1 on the second branch.
First law at fixed theta:  d ln T* = s_3 d ln m3.  Consequence (exact):
     ln T*_second(mu) - ln T*_Moore(mu) = closed integral of s_3 d ln m3 along the family
                                        = area between the two branches of the curve s_3(ln m3),
and for a parabolic fold (Archimedes)   ~ (2/3) * (ln m_fold - ln mu) * |s_3,second - s_3,Moore|.
"""
import numpy as np
from scipy.interpolate import CubicSpline
from craftsman_T002_firstlaw_lib import flow, y0_mass, energy_L, g0

SC = np.array([1e-5, 1e-3, 1e-3, 3e-3])        # scales of (mu-1, p, q, T) for the arclength

def res12(z):
    mu, p, q, T = z; m = np.array([1.0, 1.0, mu])
    y0 = y0_mass(p, q, mu); yT = flow(y0, T, m)
    return yT[:12] - y0, y0, yT, m

def observe(z):
    r, y0, yT, m = res12(z); T = z[3]
    E, L = energy_L(y0, m)
    s = (yT[12:15] + yT[15:18])/T/(2*abs(E))
    return dict(mu=z[0], Ts=T*abs(E)**1.5, s=s, L=L, clos=np.abs(r).max())

def gauss_newton(G, w, scale, iters=6):
    """plain Gauss-Newton with a central-difference Jacobian (the residual has a 1e-12 noise floor)"""
    for _ in range(iters):
        r = G(w); J = np.zeros((len(r), len(w)))
        for k in range(len(w)):
            e = np.zeros(len(w)); e[k] = 1e-6*scale[k]
            J[:, k] = (G(w+e) - G(w-e))/(2*e[k])
        dw = np.linalg.lstsq(J, -r, rcond=None)[0]; w = w + dw
        if np.abs(dw/scale).max() < 1e-12: break
    return w

def correct(zp, tvec):
    G = lambda z: np.concatenate([res12(z)[0], [((z - zp)/SC) @ tvec]])
    return gauss_newton(G, zp.copy(), SC)

def solve_at_mu(mu, g):
    G = lambda u: res12(np.array([mu, *u]))[0]
    return np.array([mu, *gauss_newton(G, np.array(g, float), np.ones(3))])

z0 = solve_at_mu(1.0, g0); z1 = solve_at_mu(1.0 + 2e-6, z0[1:])
pts = [z0, z1]; ds = None
for i in range(260):
    t = (pts[-1] - pts[-2])/SC; ds = np.linalg.norm(t) if ds is None else ds; t /= np.linalg.norm(t)
    zp = pts[-1] + ds*t*SC
    z = correct(zp, t); pts.append(z)
    if len(pts) > 12 and z[0] < 1.0 - 2e-5: break
P = np.array(pts); O = [observe(z) for z in P]
mu = np.array([o['mu'] for o in O]); Ts = np.array([o['Ts'] for o in O]); s3 = np.array([o['s'][2] for o in O])
print(f"{len(P)} orbits, max closure {max(o['clos'] for o in O):.1e}, max |L| {max(abs(o['L']) for o in O):.1e}, max |sum s - 5/2| {max(abs(o['s'].sum()-2.5) for o in O):.1e}")
arc = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P/SC, axis=0), axis=1))])
cmu, cT, cs = CubicSpline(arc, np.log(mu)), CubicSpline(arc, np.log(Ts)), CubicSpline(arc, s3)
from scipy.optimize import brentq
kf = np.argmax(mu); af = brentq(lambda a: cmu(a, 1), arc[kf-2], arc[kf+2])
print(f"fold: m3 = 1 + {np.exp(cmu(af))-1:.6e},  T* = {np.exp(cT(af)):.12f},  s_3 = {cs(af):.9f}")
# first law in differential form along the curve
idx = np.arange(3, len(P)-3)
lhs = cT(arc[idx], 1); rhs = s3[idx]*cmu(arc[idx], 1)
print(f"differential form: max |d lnT*/da - s_3 d ln m3/da| / max|s_3 d ln m3/da| = {np.abs(lhs-rhs).max()/np.abs(rhs).max():.2e}")
# the two branches at mu = 1: start point (Moore) and the return crossing
a2 = brentq(lambda a: cmu(a), arc[kf+2], arc[-1])            # ln mu = 0 again
xg, wg = np.polynomial.legendre.leggauss(4); I = 0.0
knots = np.concatenate([arc[arc < a2], [a2]])
for a, b in zip(knots[:-1], knots[1:]):
    x = 0.5*(a+b) + 0.5*(b-a)*xg; I += 0.5*(b-a)*np.sum(wg*cs(x)*cmu(x, 1))
dlnT = cT(a2) - cT(0.0)
print(f"at m3 = 1:  Moore  T* = {np.exp(cT(0.0)):.12f}, s_3 = {cs(0.0):.9f}")
print(f"            second T* = {np.exp(cT(a2)):.12f}, s_3 = {cs(a2):.9f}      (D-023: 9.23768275085126)")
print(f"  ln T*_second - ln T*_Moore            = {dlnT:.6e}     (D-023: +1.62e-7)")
print(f"  closed integral of s_3 d ln m3 (exact) = {I:.6e}     diff = {dlnT-I:+.1e}")
arch = (2/3)*cmu(af)*abs(cs(a2)-cs(0.0))
print(f"  Archimedes (2/3)*ln(m_fold)*|Delta s_3| = {arch:.6e}     ratio to the measured value = {arch/dlnT:.5f}")
print("  mu-1, T*, s_3 along the family (every 4th point):")
for k in range(0, len(P), 4): print(f"    {mu[k]-1:+.3e}  {Ts[k]:.12f}  {s3[k]:.9f}")
