"""
visionary_T022_selftest.py -- test of the rigorous integrator visionary_T022_rig.py against an
EXACT solution: the circular Lagrange orbit (three unit masses on the unit circle, omega^2 = 1/sqrt 3).
Exact facts used:
  orbit      q_k(t) = (cos(phi_k + w t), sin(phi_k + w t)),  phi_k = 2 pi k/3
  planar variation  X_H(t) = (v(t), a(t))   solves the planar variational equation
  vertical variation zeta(t) = cos(w t) (1,-1,0)   (vertical frequency = w for the Lagrange orbit)
The enclosure produced by the integrator must overlap the exact balls, and be tight.
Also a deliberately WRONG target (w replaced by w(1+1e-30)) must be rejected.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import visionary_T022_rig as R
from flint import arb, fmpq

R.setprec(384)
w = (1 / arb(3).sqrt()).sqrt()
phi = [2 * arb.pi() * k / 3 for k in range(3)]


def exact(t, w=w):
    q, v, a = [], [], []
    for k in range(3):
        c, s = (phi[k] + w * t).cos(), (phi[k] + w * t).sin()
        q += [c, s]
        v += [-w * s, w * c]
        a += [-w * w * c, -w * w * s]
    return q, v, a


q0, v0, a0 = exact(arb(0))
Y0 = q0 + v0 + v0 + a0 + [arb(1), arb(-1), arb(0), arb(0), arb(0), arb(0)]
tend = fmpq(5, 2)
n = 80
h = arb(tend / n)
st = {}
Y = R.flow(Y0, h, n, 36, 1, 1, st)
ok = True
for label, ww in (("exact omega", w), ("WRONG omega(1+1e-30)", w * (1 + arb(10) ** -30))):
    q1, v1, a1 = exact(arb(tend), ww)
    cz = (ww * arb(tend)).cos()
    sz = (ww * arb(tend)).sin()
    target = q1 + v1 + v1 + a1 + [cz, -cz, arb(0), -ww * sz, ww * sz, arb(0)]
    ov = all(Y[i].overlaps(target[i]) for i in range(len(Y)))
    print("%-22s: enclosure overlaps target in all %d components: %s" % (label, len(Y), ov))
    if label.startswith("exact"):
        ok = ok and ov
    else:
        ok = ok and (not ov)
print("max radius of the enclosure: %.3e ; max Taylor remainder: %.3e" % (R.maxrad(Y), st['rem']))
print("SELFTEST", "PASSED" if ok and R.maxrad(Y) < 1e-40 else "FAILED")
