"""
skeptic_T027_rigtest.py -- SKEPTIC audit of the VISIONARY's interval integrator (visionary_T022_rig.py).

What the VISIONARY's own tests do NOT exercise: in the production runs and in the self-test the Lagrange
remainder is 1e-40..1e-56, far below every cross-check.  A wrong remainder (too small) would pass them all.
Here the remainder is made the DOMINANT term (large step, low order) and the enclosure is compared with exact /
independent solutions.

Test 0  Arb semantics the code relies on (ball [-1,1], contains, <, union).
Test 1  Lagrange circular orbit (exact solution, with one planar and one vertical variation): coarse steps.
        PASS iff the exact solution is inside the enclosure for every (h, order); tightness = radius / true error.
Test 2  A generic non-symmetric collision-free initial condition, 4 planar variations + 2 vertical ones.
        Reference: an independent integrator (mpmath odefun, 45 digits, my own right-hand side written from
        scratch: skeptic_T027_ref.py -> skeptic_T027_ref.json).  Coarse AND production-like
        parameters.  (My first version used steps 1/4..1 and an orbit with a close approach: the a-priori
        enclosure REFUSES such steps and the direct method loses all digits near the approach -- safe behaviour,
        but my test was vacuous.  The steps and the orbit below are accepted.)
Test 3  Mutation: the same tests with a deliberately wrong remainder (c_p evaluated on Y0 instead of D, a
        classical bug).  The tests must FAIL for the mutant, otherwise they prove nothing.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import visionary_T022_rig as R
from flint import arb, fmpq, ctx
import mpmath as mp

R.setprec(384)
PM1 = R.PM1

# ---------------------------------------------------------------- Test 0
x = arb(0, 1)
t0 = [x.contains(arb(1)) and x.contains(arb(-1)) and not x.contains(arb('1.0000001')),
      not (abs(arb(0, 1)) < 1), bool(abs(arb(0, '0.5')) < 1),
      not arb(0, 1).contains(arb('0.5', '0.6')), arb(0, 1).contains(arb('0.5', '0.5')),
      arb(0).union(arb('0.3')).contains(arb(0)) and arb(0).union(arb('0.3')).contains(arb('0.3')) and arb(0).union(arb('0.3')).contains(arb('0.1')),
      not (arb(0, 1) > 0) and not (arb(0, 1) < 0),
      not arb('nan').is_finite(), not arb(0, 1).contains(arb('nan'))]
print("Test 0  Arb semantics (9 assertions):", all(t0), t0)

# ---------------------------------------------------------------- Test 1
w = (1 / arb(3).sqrt()).sqrt()
phi = [2 * arb.pi() * k / 3 for k in range(3)]


def exact(t):
    q, v, a = [], [], []
    for k in range(3):
        c, s = (phi[k] + w * t).cos(), (phi[k] + w * t).sin()
        q += [c, s]; v += [-w * s, w * c]; a += [-w * w * c, -w * w * s]
    cz, sz = (w * t).cos(), (w * t).sin()
    return q + v + v + a + [cz, -cz, arb(0), -w * sz, w * sz, arb(0)]


def run1(stepfun, label):
    allok = True
    for (hq, p, n) in ((fmpq(1, 8), 3, 16), (fmpq(1, 8), 10, 16), (fmpq(1, 5), 6, 10), (fmpq(1, 16), 2, 32), (fmpq(1, 32), 5, 64)):
        Y = exact(arb(0))
        h = arb(hq)
        try:
            for k in range(n):
                Y = stepfun(Y, h, p, 1, 1)
        except ArithmeticError as ex:
            print("   %s h=%s p=%d: step refused (%s)" % (label, hq, p, ex)); continue
        tgt = exact(arb(hq * n))
        inside = all(Y[i].overlaps(tgt[i]) for i in range(30))
        err = max(float(abs(Y[i].mid() - tgt[i].mid())) for i in range(30))
        rad = R.maxrad(Y)
        allok = allok and inside
        print("   %s h=%-4s order %-2d steps %-2d: exact inside = %-5s  true error of midpoint %.2e, radius %.2e, ratio %.1f"
              % (label, hq, p, n, inside, err, rad, rad / err if err > 0 else float('inf')))
    return allok


print("Test 1  Lagrange orbit, coarse steps (remainder dominant):")
ok1 = run1(R.step, "rig   ")

# ---------------------------------------------------------------- Test 2
import json
import skeptic_T027_ref as REF
mp.mp.dps = 45
NV, NZ = REF.NV, REF.NZ
initial = lambda kind: REF.initial((lambda s: arb(s)) if kind == 'arb' else (lambda s: mp.mpf(s)))
refd = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "skeptic_T027_ref.json")))
ref = [mp.mpf(x) for x in refd["y"]]
tend = fmpq(1, 2)
print("Test 2  generic orbit, t = 1/2, 72 components; reference by mpmath odefun (%.0f s);" % refd["seconds"],
      "r12,r13,r23 at t=1/2 =", [mp.nstr(mp.hypot(ref[2*i]-ref[2*j], ref[2*i+1]-ref[2*j+1]), 5) for (i, j) in ((0,1),(0,2),(1,2))])
# sanity of the reference itself: energy and angular momentum conserved, first-order conservation laws on a variation
def EL(y):
    E = sum(y[6+k]**2 for k in range(6))/2 - sum(1/mp.hypot(y[2*i]-y[2*j], y[2*i+1]-y[2*j+1]) for (i, j) in ((0,1),(0,2),(1,2)))
    L = sum(y[2*i]*y[7+2*i]-y[2*i+1]*y[6+2*i] for i in range(3))
    return E, L
y0m = initial('mp')
print("        reference: |E(1/2)-E(0)| = %s, |L(1/2)-L(0)| = %s" % (mp.nstr(abs(EL(ref)[0]-EL(y0m)[0]), 3), mp.nstr(abs(EL(ref)[1]-EL(y0m)[1]), 3)))


def run2(stepfun, label):
    allok = True
    for (n, p) in ((64, 2), (64, 4), (32, 6), (16, 10), (128, 30)):
        Y = initial('arb')
        h = arb(tend / n)
        try:
            for k in range(n):
                Y = stepfun(Y, h, p, NV, NZ)
        except ArithmeticError as ex:
            print("   %s n=%d p=%d: step refused (%s)" % (label, n, p, ex)); continue
        d = []
        inside = True
        for i in range(len(Y)):
            r = mp.mpf(ref[i])
            rb = arb(mp.nstr(r, 44)) + PM1 * arb(10) ** -36          # reference ball (odefun tolerance 1e-40, generous)
            inside = inside and Y[i].overlaps(rb)
            d.append(abs(mp.mpf(Y[i].mid().str(50, radius=False)) - r))
        err = float(max(d)); rad = R.maxrad(Y)
        allok = allok and inside
        print("   %s steps %-2d order %-2d: reference inside = %-5s  |mid - ref| %.2e, radius %.2e, ratio %.1f"
              % (label, n, p, inside, err, rad, rad / err if err > 0 else float('inf')))
    return allok


ok2 = run2(R.step, "rig   ")

# ---------------------------------------------------------------- Test 3: mutant
def mutant_step(Y0, h, p, nvar, nver):
    n = len(Y0)
    D = R.enclosure(Y0, h, nvar, nver)
    C0 = R.taylor(Y0, p, nvar, nver)            # BUG: remainder coefficient taken at Y0, not on the enclosure D
    hp = [arb(1)]
    for k in range(p):
        hp.append(hp[-1] * h)
    return [sum((C0[i][k] * hp[k] for k in range(p + 1)), arb(0)) for i in range(n)]


print("Test 3  mutant (remainder evaluated at Y0 instead of D): the tests must FAIL")
m1 = run1(mutant_step, "mutant")
m2 = run2(mutant_step, "mutant")
print("SUMMARY  Test 0 %s | Test 1 (exact inside, all cases) %s | Test 2 (reference inside, all cases) %s | mutant detected: %s"
      % (all(t0), ok1, ok2, (not m1) and (not m2)))
