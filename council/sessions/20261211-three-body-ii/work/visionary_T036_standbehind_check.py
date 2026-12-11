"""
visionary_T036_standbehind_check.py -- checks made by the VISIONARY for the stand-behind round on writeup.md.

(1) Theorem E table (writeup section 6.1): every row, read by regular expression from writeup.md, contains the
    exact outward-rounded endpoints of run B (visionary_T032_certificate_exact.json).  Exact rationals.
(2) The Krawczyk boxes of run A and run B are nested (box B inside box A), so the two runs enclose the SAME zero;
    and the certified radius of run A is 2^-128 = 2.9387...e-39, which is SMALLER than the 2.94e-39 printed in T023.
(3) Derived numbers of B1, B2 (50 digits, from the run-B lower endpoints; float check of the printed digits).
(4) Law U: with the fitted Taylor coefficients (visionary_T014_fit_newton.json) the inradius of the caustic is
    eps_f = (3A^2/4B)(1 + (4/9) kappa + O(kappa^2)), kappa = c4 c2 / c3^2; the ratio cusp/inradius is 3 + O(kappa^2).
Run from the repository root:  python3 council/sessions/20261211-three-body-ii/work/visionary_T036_standbehind_check.py
"""
import json, re, os
from fractions import Fraction as F
import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
W = lambda f: os.path.join(HERE, f)
txt = open(os.path.join(HERE, "..", "writeup.md"), encoding="utf-8").read()
e = json.load(open(W("visionary_T032_certificate_exact.json")))
a = json.load(open(W("visionary_T022_certificate.json")))

print("(1) Theorem E table of writeup.md against the exact endpoints of run B")
sec = txt[txt.index("### 6.1 Statement"):txt.index("### 6.2")]
num = r"([+-]?\d+\.\d+)"
rad = r"\\pm(\d+)\\times10\^\{(-\d+)\}"
def ball(label_regex):
    m = re.search(label_regex + r"[^\n]*?" + num + rad, sec)
    assert m, label_regex
    return F(m.group(1)), F(int(m.group(2))) * F(10) ** int(m.group(3))
rows = [("E", r"\| \$E\$ \|", e["E"]), ("T*", r"\| \$T\^\*=", e["Tstar"]), ("a", r"\$a=", e["a"]), ("b", r"\\ b=", e["b"]),
        ("2-a", r"\| \$2-a\$ \|", e["two_minus_a"]), ("chi*", r"\| \$\\chi\^\*=", e["chi_star"]),
        ("kappa", r"\| \$\\kappa=", e["kappa"]), ("B*xx", r"B\^\*_\{xx\}=", e["Bstar"]["xx"]),
        ("B*yy", r"B\^\*_\{yy\}=", e["Bstar"]["yy"])]
ok = True
for name, rg, iv in rows:
    c, r = ball(rg)
    lo, hi = F(iv["lower"]), F(iv["upper"])
    inside = (c - r <= lo) and (hi <= c + r)
    ok &= inside
    print("   %-6s centre %s radius %.0e : contains run B exactly: %s (fraction of radius used %.3f)"
          % (name, str(c)[:0] + "%.12g" % float(c), float(r), inside, float(max(c - lo, hi - c) / r)))
for k in ("xy", "yx"):
    lo, hi = F(e["Bstar"][k]["lower"]), F(e["Bstar"][k]["upper"])
    inside = max(abs(lo), abs(hi)) <= F("1.1e-32")
    ok &= inside
    print("   B*%s   |.| <= 1.1e-32 : %s" % (k, inside))
print("   ALL ROWS:", ok)

print("(2) Krawczyk boxes")
rA, rB = F(a["krawczyk"]["box_radius"]), F(e["krawczyk"]["box_radius"])
print("   run A radius = 2^-128:", rA == F(1, 2 ** 128), " = %.10e ;  < 2.94e-39: %s" % (float(rA), rA < F("2.94e-39")))
print("   run B radius = 2^-131:", rB == F(1, 2 ** 131), " = %.10e" % float(rB))
def centre(fn):
    L = open(W(fn)).read().split("centre x_c")[1].split("\n")[1:5]
    return [F(s.strip()) for s in L]
cA, cB = centre("visionary_T022_eight.out"), centre("visionary_T022_eight_alt.out")
d = max(abs(p - q) for p, q in zip(cA, cB))
print("   max |x_c(A) - x_c(B)| = %.3e (centres printed with 60 digits: print error <= 1e-60 each)" % float(d))
print("   box B inside box A:", rB + d + F("2e-60") < rA)
xs = max(max(abs(F(e["x_star"][k]["lower"]) - c), abs(F(e["x_star"][k]["upper"]) - c))
         for k, c in zip(("q1x", "q1y", "v1x", "v1y"), cA))
print("   run-B enclosure of x* within %.2e of x_c(A)" % float(xs))

print("(3) derived numbers (50 digits, lower endpoints of run B)")
mp.mp.dps = 50
bs, bl, chi = (mp.mpf(e["Bstar"]["xx"]["lower"]), mp.mpf(e["Bstar"]["yy"]["lower"]), mp.mpf(e["chi_star"]["lower"]))
Kn = (1 - bs / chi) * (1 - bl / chi)
lam = mp.sqrt((bs - bl) * (bl - chi))
print("   K_n =", mp.nstr(Kn, 22), " sqrt =", mp.nstr(mp.sqrt(Kn), 22))
print("   lambda per unit L* =", mp.nstr(lam, 20), " per unit angle =", mp.nstr(lam / abs(bl), 22))
print("   short axis: angle/|theta| ->", mp.nstr(mp.sqrt((1 - bl / bs) * (1 - chi / bs)), 22))

print("(4) Law U: size of the caustic to first order in kappa")
c2, c3, c4, x = sp.symbols("c2 c3 c4 x", positive=True)
k = sp.symbols("kappa")
# on the symmetry axis w = x real:  xi = -dPhi/dx,  Phi = c2 x^2 + c3 x^3 + c4 x^4 ; fold where Phi_xx = 0,
# cusp where the transverse second derivative 2 c2 - 6 c3 x + 4 c4 x^2 vanishes.
c4k = k * c3 ** 2 / c2
xi = -(2 * c2 * x + 3 * c3 * x ** 2 + 4 * c4k * x ** 3)
xf = [s for s in sp.solve(2 * c2 + 6 * c3 * x + 12 * c4k * x ** 2, x)]
xc = [s for s in sp.solve(2 * c2 - 6 * c3 * x + 4 * c4k * x ** 2, x)]
pick = lambda sols, x0: [s for s in sols if sp.limit(s, k, 0) == x0][0]
fold = sp.series(sp.simplify(xi.subs(x, pick(xf, -c2 / (3 * c3)))), k, 0, 3).removeO()
cusp = sp.series(sp.simplify(xi.subs(x, pick(xc, c2 / (3 * c3)))), k, 0, 3).removeO()
print("   fold / (c2^2/3c3) =", sp.simplify(fold / (c2 ** 2 / (3 * c3))))
print("   -cusp / (c2^2/c3) =", sp.simplify(-cusp / (c2 ** 2 / c3)))
print("   ratio -cusp/fold  =", sp.series(sp.simplify(-cusp / fold), k, 0, 3))
fit = json.load(open(W("visionary_T014_fit_newton.json")))
C2, C3, C4, C5 = (mp.mpf(fit[s]) for s in ("|w|^2", "Re w^3", "|w|^4", "|w|^2 Re w^3"))
A, B = 4 * C2 / 3, 4 * C3
kap = C4 * C2 / C3 ** 2
lead = 3 * A ** 2 / (4 * B)
f = lambda t, q: -(2 * C2 * t + 3 * C3 * t ** 2 + 4 * C4 * t ** 3 + 5 * q * t ** 4)
for q, tag in ((0, "quartic"), (C5, "quintic")):
    tf = mp.findroot(lambda t: 2 * C2 + 6 * C3 * t + 12 * C4 * t ** 2 + 20 * q * t ** 3, -C2 / (3 * C3))
    tc = mp.findroot(lambda t: 2 * C2 - 6 * C3 * t + 4 * C4 * t ** 2 - 4 * q * t ** 3, C2 / (3 * C3))
    print("   %s model: fold %s cusp %s ratio %s" % (tag, mp.nstr(f(tf, q), 8), mp.nstr(-f(tc, q), 8), mp.nstr(-f(tc, q) / f(tf, q), 8)))
print("   A = %s  B = %s  kappa = %s" % (mp.nstr(A, 8), mp.nstr(B, 8), mp.nstr(kap, 6)))
print("   3A^2/4B = %s ; measured fold 4.029977e-5 ; measured/leading - 1 = %s ; (4/9) kappa = %s"
      % (mp.nstr(lead, 8), mp.nstr(mp.mpf("4.029977e-5") / lead - 1, 5), mp.nstr(4 * kap / 9, 5)))
