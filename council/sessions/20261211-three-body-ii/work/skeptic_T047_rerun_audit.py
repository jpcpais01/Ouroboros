"""
skeptic_T047_rerun_audit.py -- SKEPTIC, stand-behind round (T047).  Reading of visionary_T032_rerun.py and of
the box inclusion of writeup.md section 6.1, with tests that do not use the VISIONARY's check script.

(a) python-flint semantics on which the exact serialisation rests: for random Arb balls at several working
    precisions, arb.lower() and arb.upper() are EXACT balls with  lower <= mid - rad  and  mid + rad <= upper
    (exact rationals), and man_exp() reproduces them exactly.
(b) the decimal writer `dec` of visionary_T032_rerun.py (copied verbatim): floor / ceiling at 60 places, on random
    rationals of both signs and on exact 60-place decimals.
(c) the committed exact JSON (run B) against the ORIGINAL run-B log visionary_T022_eight_alt.out: every interval of
    the JSON lies inside the ball printed in the log (Arb prints a ball that contains the computed ball), so the
    re-run reproduced run B and the JSON is consistent with the audited log.
(d) the numerals of lean/Ouroboros/ThreeBody/EightCertificateRunB.lean occur verbatim in the JSON.
(e) box inclusion, from the two logs and the two JSON files: box B inside box A; and what is certified about the
    PRINTED 60-digit centre (the Krawczyk box is centred at an exact dyadic point, printed rounded).
(f) if a scratch re-run is given as argv[1] (a JSON written by a fresh run of visionary_T032_rerun.py in another
    directory): equal to the committed JSON in every field except the timing.
Run from the repository root:
    python3 council/sessions/20261211-three-body-ii/work/skeptic_T047_rerun_audit.py [scratch.json]
"""
import json, os, random, re, sys
from fractions import Fraction as Fr
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
W = lambda f: os.path.join(HERE, f)
random.seed(47)

def exact(x):
    assert x.is_exact() and x.is_finite()
    m, e = x.man_exp()
    return Fr(int(m)) * (Fr(2) ** int(e))

# ---------------------------------------------------------------- (a)
print("(a) arb.lower()/upper()/man_exp() semantics")
bad = 0; n = 0; worst = Fr(0)
for prec in (53, 64, 100, 448, 512):
    ctx.prec = prec
    for _ in range(400):
        # a ball with an exactly known midpoint and radius: mid = p/2^k (k < prec), rad = r/2^j (30-bit r)
        k = random.randint(0, prec - 2); p = random.randint(-2 ** (prec - 1), 2 ** (prec - 1))
        j = random.randint(0, 600); r = random.randint(0, 2 ** 29)
        mid, rad = Fr(p, 2 ** k), Fr(r, 2 ** j)
        x = arb(p) / arb(2) ** k                       # exact: p has < prec bits
        assert x.is_exact() and exact(x) == mid
        y = arb(mid=x, rad=arb(r) / arb(2) ** j)
        m_y, r_y = exact(y.mid()), exact(y.rad())
        assert m_y == mid and r_y >= rad               # the stored radius may only be rounded UP
        lo, hi = y.lower(), y.upper()
        n += 1
        if not (lo.is_exact() and hi.is_exact()):
            bad += 1; continue
        flo, fhi = exact(lo), exact(hi)
        if not (flo <= m_y - r_y and m_y + r_y <= fhi):
            bad += 1
        # outward rounding only by the working precision
        scale = max(abs(m_y) + r_y, Fr(1, 2 ** 2000))
        worst = max(worst, ((m_y - r_y) - flo) / scale, (fhi - (m_y + r_y)) / scale)
print("    %d balls, violations of [lower, upper] >= [mid - rad, mid + rad]: %d ; largest relative slack %.2e" % (n, bad, float(worst)))
assert bad == 0

# ---------------------------------------------------------------- (b)
print("(b) decimal writer of visionary_T032_rerun.py (verbatim copy)")
PLACES = 60
def dec(fr, up):
    s = fr * 10 ** PLACES
    n = s.numerator // s.denominator                      # floor
    if up and n * s.denominator != s.numerator:
        n += 1
    sign = "-" if n < 0 else ""
    n = abs(n)
    ip, fp = divmod(n, 10 ** PLACES)
    return "%s%d.%0*d" % (sign, ip, PLACES, fp)
src = open(W("visionary_T032_rerun.py")).read()
body = src[src.index("def dec(fr, up):"):src.index("def lo_hi")]
ns = {"PLACES": 60}; exec(body, ns)                     # the function as it stands in the file
u = Fr(1, 10 ** 60); bad = 0; n = 0
for _ in range(20000):
    kind = random.random()
    if kind < 0.3:   fr = Fr(random.randint(-10 ** 62, 10 ** 62), 10 ** 60)              # exact 60-place decimals
    elif kind < 0.6: fr = Fr(random.randint(-10 ** 9, 10 ** 9), random.randint(1, 10 ** 70))   # tiny, both signs
    else:            fr = Fr(random.randint(-2 ** 500, 2 ** 500), 2 ** random.randint(0, 700))  # dyadic, as Arb gives
    for f in (dec, ns["dec"]):
        d, c = Fr(f(fr, False)), Fr(f(fr, True))
        n += 1
        if not (d <= fr < d + u and c - u < fr <= c and len(f(fr, False).split(".")[1]) == 60):
            bad += 1
print("    %d conversions, failures of floor/ceiling at 60 places: %d" % (n, bad))
assert bad == 0

# ---------------------------------------------------------------- (c)
print("(c) exact JSON of run B inside the balls printed in the ORIGINAL run-B log")
e = json.load(open(W("visionary_T032_certificate_exact.json")))
log = open(W("visionary_T022_eight_alt.out")).read()
ballre = r"\[(-?\d+\.\d+) \+/- (\d+\.\d+e-\d+)\]"
def printed(pattern):
    m = re.search(pattern + r"[^\n]*?" + ballre, log)
    assert m, pattern
    return Fr(m.group(1)), Fr(m.group(2))
rows = [("E", r"D  energy E in", e["E"]), ("Tstar", r"D  T\* = T \|E\|\^\(3/2\) in", e["Tstar"]),
        ("chi", r"D  chi  = d theta/dL    in", e["chi"]), ("chi_star", r"D  chi\* = d theta/dL\*   in", e["chi_star"]),
        ("kappa", r"D  kappa = dL\*/d theta  in", e["kappa"]), ("a", r"D  a in", e["a"]), ("b", r"D  b in", e["b"]),
        ("two_minus_a", r"D  2 - a in", e["two_minus_a"]),
        ("b_short", r"D  eigenvalues \(Gershgorin\): b\*_1 in", e["b_short"]),
        ("b_long", r"D +b\*_2 in", e["b_long"]),
        ("T4_coefficient", r"D  \(T4\) coefficient", e["T4_coefficient"]),
        ("T3_exponent", r"D  \(T3.3\) predicted exponent", e["T3_exponent"])]
ok = True
for name, pat, iv in rows:
    c, r = printed(pat)
    lo, hi = Fr(iv["lower"]), Fr(iv["upper"])
    inside = (c - r <= lo) and (hi <= c + r) and lo <= hi
    ok &= inside
    print("    %-15s log ball radius %.2e ; JSON width/2 %.2e ; JSON inside log ball: %s" % (name, float(r), float((hi - lo) / 2), inside))
# the x* enclosure and the B* entries are printed on their own lines
xs_lines = log.split("enclosure of the eight's initial condition")[1].split("\n")[1:5]
for nm, line in zip(("q1x", "q1y", "v1x", "v1y"), xs_lines):
    m = re.search(ballre, line); c, r = Fr(m.group(1)), Fr(m.group(2))
    lo, hi = Fr(e["x_star"][nm]["lower"]), Fr(e["x_star"][nm]["upper"])
    inside = (c - r <= lo) and (hi <= c + r); ok &= inside
    print("    x*.%-12s log ball radius %.2e ; JSON inside log ball: %s" % (nm, float(r), inside))
print("    ALL:", ok)
assert ok
print("    run parameters in the JSON: bits %s, order %s, steps per T/12 %s, T = %s" % (e["bits"], e["taylor_order"], e["steps_per_T12"], e["T"]))

# ---------------------------------------------------------------- (d)
print("(d) numerals of EightCertificateRunB.lean against the JSON")
lean = open(os.path.join(HERE, "..", "..", "..", "..", "lean", "Ouroboros", "ThreeBody", "EightCertificateRunB.lean")).read()
stmt = lean[lean.index("theorem certificate_of_runB"):lean.index("Certificate bxx bxy byx byy χ := by")]
nums = re.findall(r"-?\d+\.\d{60}", stmt)
want = [e["Bstar"]["xx"]["lower"], e["Bstar"]["xx"]["upper"], e["Bstar"]["yy"]["lower"], e["Bstar"]["yy"]["upper"],
        e["Bstar"]["xy"]["lower"], e["Bstar"]["xy"]["upper"], e["Bstar"]["yx"]["lower"], e["Bstar"]["yx"]["upper"],
        e["chi_star"]["lower"], e["chi_star"]["upper"]]
print("    ten numerals, in order, equal to the JSON strings:", nums == want)
assert nums == want

# ---------------------------------------------------------------- (e)
print("(e) the Krawczyk boxes")
a = json.load(open(W("visionary_T022_certificate.json")))
rA, rB = Fr(a["krawczyk"]["box_radius"]), Fr(e["krawczyk"]["box_radius"])       # Fraction(float) is exact
print("    r_A == 2^-128: %s ; r_B == 2^-131: %s" % (rA == Fr(1, 2 ** 128), rB == Fr(1, 2 ** 131)))
for fn, r in (("visionary_T022_eight.out", rA), ("visionary_T022_eight_alt.out", rB)):
    m = re.search(r"B  box radius r = (\S+);", open(W(fn)).read())
    print("    %s prints r = %s ; JSON radius to 4 digits %.3e" % (fn, m.group(1), float(r)))
def centre(fn):
    L = open(W(fn)).read().split("centre x_c")[1].split("\n")[1:5]
    return [Fr(s.strip()) for s in L]
cA, cB = centre("visionary_T022_eight.out"), centre("visionary_T022_eight_alt.out")
P = Fr(1, 10 ** 60)       # a 60-digit print of a number of modulus < 1 is within 10^-60 of it
d = max(abs(p - q) for p, q in zip(cA, cB))
print("    max |printed x_c(A) - printed x_c(B)| = %.4e" % float(d))
print("    box B inside box A  (r_B + d + 2e-60 <= r_A): %s ; margin %.3e" % (rB + d + 2 * P <= rA, float(rA - rB - d - 2 * P)))
# what is certified about the PRINTED centre of run A
dev = max(max(abs(Fr(e["x_star"][k]["lower"]) - c), abs(Fr(e["x_star"][k]["upper"]) - c)) for k, c in zip(("q1x", "q1y", "v1x", "v1y"), cA))
print("    run-B enclosure of x* lies within %.3e of the printed x_c(A)" % float(dev))
print("    box of radius 2^-128 about the PRINTED x_c(A) inside the certified box (about the dyadic centre): %s"
      % (Fr(1, 2 ** 128) + P <= rA))
print("    box of radius 2^-129 about the PRINTED x_c(A) inside the certified box: %s ; contains x*: %s ; contains box B: %s"
      % (Fr(1, 2 ** 129) + P <= rA, dev <= Fr(1, 2 ** 129), rB + d + P <= Fr(1, 2 ** 129)))

# ---------------------------------------------------------------- (f)
if len(sys.argv) > 1:
    print("(f) scratch re-run against the committed exact JSON")
    s = json.load(open(sys.argv[1]))
    diff = [k for k in sorted(set(e) | set(s)) if e.get(k) != s.get(k)]
    print("    fields that differ:", diff)
    assert diff in ([], ["seconds"])
print("done")
