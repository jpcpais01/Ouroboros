"""SKEPTIC T011: independent test of the first law in its alpha-form on an EXPLICIT family
(no ODE integrator): the two-body problem with potential U = k r^{-alpha}, 0<alpha<2.
Every bounded orbit is relative periodic: radial period tau, apsidal angle theta.
Claim (ARCHITECT T003, INTUITIONIST A5):  d tau* = ((2-alpha)/(2 alpha)) L* dtheta,
  tau* = tau |E|^{(2+alpha)/(2 alpha)},   L* = L |E|^{(2-alpha)/(2 alpha)}.
We fix E=-1 (so tau*=tau, L*=L), vary L, and compare d tau/dL with c L dtheta/dL by mpmath
quadrature + mp.diff (30 digits).  Also checks the virial values <U>, <K>.
"""
from mpmath import mp, mpf, quad, findroot, sqrt, diff, pi, sin, cos
mp.dps = 30
kap, k = mpf(3)/7, mpf(2)          # reduced mass and coupling: arbitrary
E = mpf(-1)

def turning(L, al):
    # radial kinetic term  f(r) = (2/kap)(E + k r^-al) - L^2/(kap^2 r^2)
    f = lambda r: (2/kap)*(E + k*r**(-al)) - L**2/(kap**2*r**2)
    # circular radius: maximiser of f ; scan outwards/inwards for the two roots
    rc = findroot(lambda r: diff(f, r), (k*al/ (L**2/kap))**(1/(al-2)) if al != 2 else 1)
    assert f(rc) > 0, "no bounded orbit"
    lo = rc
    while f(lo) > 0: lo /= 2
    hi = rc
    while f(hi) > 0: hi *= 2
    rm = findroot(f, (lo, min(rc, 2*lo)), solver='ridder', tol=mpf(10)**(-28), maxsteps=200)
    rp = findroot(f, (max(rc, hi/2), hi), solver='ridder', tol=mpf(10)**(-28), maxsteps=200)
    # exact factorisation at the endpoints: g(r) = f(r)/((r-rm)(rp-r)) is smooth and positive
    return f, rm, rp

def tau_theta(L, al):
    f, rm, rp = turning(L, al)
    # r = mid + amp*sin(u), u in [-pi/2,pi/2]: removes both sqrt endpoint singularities
    mid, amp = (rp+rm)/2, (rp-rm)/2
    def g(u, w):
        r = mid + amp*sin(u)
        fr = f(r); den = (r-rm)*(rp-r)          # = amp^2 cos^2 u
        if den <= 0 or fr <= 0: return mpf(0)
        return w(r) / sqrt(fr/den)
    tau = 2*quad(lambda u: g(u, lambda r: 1), [-pi/2, 0, pi/2])
    th = 2*quad(lambda u: g(u, lambda r: L/(kap*r**2)), [-pi/2, 0, pi/2])
    Ubar = 2*quad(lambda u: g(u, lambda r: k*r**(-al)), [-pi/2, 0, pi/2])/tau
    return tau, th, Ubar

for al in [mpf(1)/2, mpf(1), mpf(3)/2, mpf(19)/10]:
    c = (2-al)/(2*al)
    print(f"alpha = {float(al)}   predicted coefficient c = (2-alpha)/(2 alpha) = {float(c):.6f}")
    for L in ([mpf(1)/5, mpf(1)/2, mpf(8)/10] if al < 1.8 else [mpf(6)/10, mpf(8)/10, mpf(95)/100]):
        # scale L into the bounded range: L_circ at E=-1
        try:
            tau, th, Ub = tau_theta(L, al)
        except Exception as e:
            print("   L=%s: skipped (%s)" % (L, e)); continue
        h = mpf(10)**(-5)
        tp, thp, _ = tau_theta(L+h, al); tm, thm, _ = tau_theta(L-h, al)
        tp2, thp2, _ = tau_theta(L+2*h, al); tm2, thm2, _ = tau_theta(L-2*h, al)
        dtau = (8*(tp-tm) - (tp2-tm2))/(12*h); dth = (8*(thp-thm) - (thp2-thm2))/(12*h)
        print(f"   L*={float(L):.2f}  tau*={mp.nstr(tau,14)}  theta={mp.nstr(th,14)}  "
              f"dtau*/dL*={mp.nstr(dtau,12)}  c L* dtheta/dL*={mp.nstr(c*L*dth,12)}  "
              f"rel.diff={mp.nstr((dtau-c*L*dth)/(abs(dtau)+mpf(10)**-20),3)}  "
              f"<U>(2-al)/(2|E|)={mp.nstr(Ub*(2-al)/2,12)}")
