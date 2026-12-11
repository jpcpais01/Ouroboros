"""
visionary_T022_post.py -- post-processing of the two certificates (exact rational / ball arithmetic).
 (1) the two independent runs (different step, order, precision) must give overlapping intervals;
 (2) the hypotheses of the Lean structure `Enclosure` (visionary_T022_tumbling_order.lean) must be
     implied by the certified intervals (exact rational comparison);
 (3) derived enclosures used in the turn (birth coefficients, exponents, T* curvatures).
"""
import json, os
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 400
HERE = os.path.dirname(os.path.abspath(__file__))
c1 = json.load(open(os.path.join(HERE, "visionary_T022_certificate.json")))
c2 = json.load(open(os.path.join(HERE, "visionary_T022_certificate_alt.json")))


def iv(d):
    return Fr(d["lower"]), Fr(d["upper"])


def walk(a, b, path=""):
    out = []
    if isinstance(a, dict) and "lower" in a:
        (l1, u1), (l2, u2) = iv(a), iv(b)
        out.append((path, l1 <= u2 and l2 <= u1, float(max(u1, u2) - min(l1, l2))))
    elif isinstance(a, dict):
        for k in a:
            if k in b:
                out += walk(a[k], b[k], path + "/" + k)
    return out


print("(1) consistency of the two runs  [run A: %d steps/T12, order %d, %d bits; run B: %d, %d, %d]"
      % (c1["steps_per_T12"], c1["taylor_order"], c1["bits"], c2["steps_per_T12"], c2["taylor_order"], c2["bits"]))
allok = True
for path, ok, width in walk(c1, c2):
    allok &= ok
    print("    %-22s overlap %-5s  width of the union %.2e" % (path, ok, width))
print("    ALL OVERLAP:", allok)

print("(2) hypotheses of Lean `Enclosure` implied by BOTH certificates:")
hyp = True
for c in (c1, c2):
    B = c["Bstar"]
    xx, yy, xy, yx, chi = iv(B["xx"]), iv(B["yy"]), iv(B["xy"]), iv(B["yx"]), iv(c["chi_star"])
    tests = [
        Fr("1.460012776469263") <= xx[0], xx[1] <= Fr("1.460012776469264"),
        Fr("-3.934851531355182") <= yy[0], yy[1] <= Fr("-3.934851531355181"),
        max(abs(xy[0]), abs(xy[1])) <= Fr(1, 10 ** 30), max(abs(yx[0]), abs(yx[1])) <= Fr(1, 10 ** 30),
        Fr("-14.364051305901271") <= chi[0], chi[1] <= Fr("-14.364051305901270"),
    ]
    hyp &= all(tests)
    print("   ", tests)
print("    ALL IMPLIED:", hyp)


def ball(d):
    lo, hi = arb(d["lower"]), arb(d["upper"])
    return lo.union(hi)


print("(3) derived enclosures (from the tighter run B):")
c = c2
bs, bl, chi = ball(c["b_short"]), ball(c["b_long"]), ball(c["chi_star"])
Tst = ball(c["Tstar"])
K = (1 - bs / chi) * (1 - bl / chi)
print("    normal axis  (Henon's planar family): K_n = (1-b_s/chi)(1-b_l/chi) =", K.str(28))
print("        vertical pair elliptic, phi_v/|theta| -> sqrt(K_n)          =", K.sqrt().str(28))
Kl = (1 - bs / bl) * (1 - chi / bl)
print("    long axis x  (P12)                 : K_l = (1-b_s/b_l)(1-chi/b_l) =", Kl.str(28), " < 0:", bool(Kl < 0))
print("        tumbling pair hyperbolic, log|mu|/|theta| -> sqrt(-K_l)     =", (-Kl).sqrt().str(28))
Ks = (1 - bl / bs) * (1 - chi / bs)
print("    short axis y (Gamma_2)             : K_s = (1-b_l/b_s)(1-chi/b_s) =", Ks.str(28), " > 0:", bool(Ks > 0))
print("        tumbling pair elliptic, angle/|theta| -> sqrt(K_s)          =", Ks.sqrt().str(28))
for name, b in (("normal", chi), ("long", bl), ("short", bs)):
    print("    T* curvature about the %-6s axis: 1/(4 b*) = %s" % (name, (1 / (4 * b)).str(28)))
print("    Hess_Theta ln T* = (1/2T*) diag(1/b_l, 1/b_s, 1/chi) = diag(%s, %s, %s)"
      % ((1 / (2 * Tst * bl)).str(15), (1 / (2 * Tst * bs)).str(15), (1 / (2 * Tst * chi)).str(15)))
print("    signature of the Bolotin-Treschev/CFM form  diag(-3T/2|E|, b_l, b_s, chi):  (-, -, +, -)  i.e. (1,3)")
