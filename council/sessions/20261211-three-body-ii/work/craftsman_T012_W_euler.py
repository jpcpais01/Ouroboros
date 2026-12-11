"""CRAFTSMAN: lemma (W) of ARCHITECT T009 evaluated in closed form on the EULER homothetic solution (equal unit masses, E=-1).
Euler homothety: bodies at -r,0,r; U = 5/(2r), I = 2r^2, K = Idot^2/(8I) (homothetic), Q - U/I = 3/r^3 (Q = 2(1+1+1/8)/r^3 = 17/(4r^3)),
so Omega^2 = Q - U/I + 6(K - Idot^2/(8I))/I = 3/r^3, with r'' = -(5/4)/r^2, r(0) = 5/2 (brake, U=1=|E|).
Lagrange homothety: side s_h, s'' = -3/s^2, s_h(0) = 3, lifetime l = 3 pi/sqrt2.
W_Euler(t0=0) = int_{-l/2}^{l/2} (3/r(t)^3) s_h(t)^2 dt, to compare with W0 = 3 sqrt2 pi."""
from mpmath import mp, mpf, sqrt, pi, cos, sin, findroot, quad
mp.dps = 30
def radial(mu, r0):
    # r'' = -mu/r^2 from rest at r0: r = (r0/2)(1+cos eta), t = sqrt(r0^3/(8 mu)) (eta + sin eta), eta in [0, pi]
    c = sqrt(r0**3/(8*mu))
    def r(t):
        t = abs(t)
        eta = findroot(lambda e: c*(e+sin(e))-t, min(mpf(3), t/c/2+mpf('0.1')))
        return r0/2*(1+cos(eta))
    return r, c*pi
s_h, half_l = radial(mpf(3), mpf(3)); r_E, half_E = radial(mpf(5)/4, mpf(5)/2)
print("Lagrange half-lifetime", half_l, " = 3 pi/(2 sqrt2) =", 3*pi/(2*sqrt(2)), "; Euler half-lifetime", half_E)
# change variable to the Lagrange eccentric anomaly to remove the endpoint singularity
cL = sqrt(mpf(27)/24)
def integrand(eta):
    t = cL*(eta+sin(eta)); s = mpf(3)/2*(1+cos(eta)); dt = cL*(1+cos(eta))
    return 3/r_E(t)**3*s**2*dt
W = 2*quad(integrand, [0, pi/2, pi]); W0 = 3*sqrt(2)*pi
print("W on the Euler homothetic solution, t0 = 0:", W, "  W0 =", W0, "  ratio", W/W0)
# sanity: on the Lagrange homothety the integrand is (3/s^3) s^2 dt = 2 cL d(eta), so W = 4 pi cL
print("check on the Lagrange homothety: 4 pi cL =", 4*pi*cL, " (W0 =", W0, ")")
