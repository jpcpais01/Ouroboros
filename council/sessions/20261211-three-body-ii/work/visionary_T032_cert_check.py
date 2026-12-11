"""
visionary_T032_cert_check.py -- second reading of lean/Ouroboros/ThreeBody/EightCertificate.lean (VISIONARY, T032).

Exact rational arithmetic (fractions.Fraction); no float enters a comparison.

 (1) Reads the numerals of the Lean structures `Certificate` and `Enclosure` FROM THE LEAN FILE (regex), so the
     comparison is with what is typed there, not with a retyped copy.
 (2) Reads the Arb balls printed in visionary_T022_eight_alt.out (run B) and visionary_T022_eight.out (run A).
     A ball printed by arb.str(n) is `[mid +/- rad]` with the radius rounded up so that the printed ball
     contains the computed ball: these lines are the rigorous record of the two runs.
 (3) Tests: printed ball  subset  Certificate ball (run B; run A is expected to fail on xy, yx only),
            printed ball  subset  Enclosure interval (both runs),
            T023 table (as typed in visionary_T022_turn.md) = Certificate.
 (4) The certificate JSON files: their "lower"/"upper" strings were produced by
     arb.lower().str(d, radius=False), which rounds TO NEAREST, not outward (the docstring of rig.lo_hi is wrong).
     Tests whether the JSON intervals contain the printed balls, and whether they do after widening by one unit
     of the last printed digit; writes the widened intervals to visionary_T032_certificate_outward.json.
 (5) Independent centres: the CRAFTSMAN's binary128 values (T031 section 6) against the Certificate centres.
"""
import json, os, re
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(ROOT, "lean", "Ouroboros", "ThreeBody", "EightCertificate.lean")


def fr(s):
    s = s.strip().replace("(", "").replace(")", "")
    return Fr(s)


# ---------------------------------------------------------------- (1) the Lean numerals
src = open(LEAN).read()
m = re.search(r"structure Certificate.*?where(.*?)\n\n", src, re.S)
cert_txt = m.group(1)
cert = {}
for line in cert_txt.strip().splitlines():
    name, rest = line.strip().split(" : ", 1)
    lhs, rad = rest.split(" ≤ ")
    mm = re.match(r"\|(\w+)(?: - (.*))?\|", lhs.strip())
    centre = fr(mm.group(2)) if mm.group(2) else Fr(0)
    cert[name] = (centre, fr(rad))
m = re.search(r"structure Enclosure.*?where(.*?)\n\n", src, re.S)
encl = {}
for line in m.group(1).strip().splitlines():
    name, rest = line.strip().split(" : ", 1)
    encl[name] = rest
print("(1) Lean `Certificate` as typed in EightCertificate.lean:")
for k, (c, r) in cert.items():
    print("    %-4s centre %s   radius %.3g" % (k, str(c.numerator) + "/10^%d" % (len(str(c.denominator)) - 1), float(r)))
E = {
    "xx": (Fr("1.460012776469263"), Fr("1.460012776469264")),
    "yy": (Fr("-3.934851531355182"), Fr("-3.934851531355181")),
    "chi": (Fr("-14.364051305901271"), Fr("-14.364051305901270")),
    "off": Fr(1, 10 ** 30),
}
# the Enclosure numerals really are these (string test against the file):
for s in ("(1.460012776469263 : ℝ) ≤ bxx", "bxx ≤ 1.460012776469264", "(-3.934851531355182 : ℝ) ≤ byy",
          "byy ≤ -3.934851531355181", "|bxy| ≤ 1e-30", "|byx| ≤ 1e-30",
          "(-14.364051305901271 : ℝ) ≤ χ", "χ ≤ -14.364051305901270"):
    assert s in src, s
print("    Lean `Enclosure` numerals found verbatim in the file: True")


# ---------------------------------------------------------------- (2) the printed balls
def ball(s):
    """'[mid +/- rad]' or '[+/- rad]' -> (lo, hi) exact."""
    s = s.strip()
    mm = re.match(r"\[(?:(-?[0-9.]+(?:e-?\d+)?) )?\+/- ([0-9.]+e-?\d+)\]", s)
    mid = Fr(mm.group(1)) if mm.group(1) else Fr(0)
    rad = Fr(mm.group(2))
    return mid - rad, mid + rad


def printed(fname):
    out = {}
    for line in open(os.path.join(HERE, fname)):
        for key, pat in (("xx", r"B\*_xx in (\[.*?\])"), ("xy", r"B\*_xy in (\[.*?\])"),
                         ("yx", r"B\*_yx in (\[.*?\])"), ("yy", r"B\*_yy in (\[.*?\])"),
                         ("chi", r"chi\* = d theta/dL\*\s+in (\[.*?\])"),
                         ("b_short", r"b\*_1 in (\[.*?\])"), ("b_long", r"b\*_2 in (\[.*?\])"),
                         ("kappa", r"kappa = dL\*/d theta\s+in (\[.*?\])"),
                         ("E", r"energy E in (\[.*?\])"), ("Tstar", r"T\* = T \|E\|\^\(3/2\) in (\[.*?\])"),
                         ("T4", r"\(T4\) coefficient .* in (\[.*?\])")):
            mm = re.search(pat, line)
            if mm:
                out[key] = ball(mm.group(1))
    return out


runs = {"B": printed("visionary_T022_eight_alt.out"), "A": printed("visionary_T022_eight.out")}

# ---------------------------------------------------------------- (3) containments
print("(3) printed ball  subset  Lean `Certificate` ball:")
for tag in ("B", "A"):
    res = {}
    for k in ("xx", "yy", "xy", "yx", "chi"):
        lo, hi = runs[tag][k]
        c, r = cert[k]
        res[k] = (c - r <= lo) and (hi <= c + r)
        slack = min(lo - (c - r), (c + r) - hi)
        res[k] = (res[k], float(slack / r))
    print("    run %s: " % tag + ", ".join("%s %s (slack %.2f of the radius)" % (k, v[0], v[1]) for k, v in res.items()))
print("    eigenvalue balls of run B inside the same Certificate balls (the T023 table prints these): ",
      cert["xx"][0] - cert["xx"][1] <= runs["B"]["b_short"][0] and runs["B"]["b_short"][1] <= cert["xx"][0] + cert["xx"][1],
      cert["yy"][0] - cert["yy"][1] <= runs["B"]["b_long"][0] and runs["B"]["b_long"][1] <= cert["yy"][0] + cert["yy"][1])
print("    printed ball  subset  Lean `Enclosure` (15 digits):")
for tag in ("B", "A"):
    p = runs[tag]
    t = [E["xx"][0] <= p["xx"][0], p["xx"][1] <= E["xx"][1], E["yy"][0] <= p["yy"][0], p["yy"][1] <= E["yy"][1],
         max(abs(p["xy"][0]), abs(p["xy"][1])) <= E["off"], max(abs(p["yx"][0]), abs(p["yx"][1])) <= E["off"],
         E["chi"][0] <= p["chi"][0], p["chi"][1] <= E["chi"][1]]
    margin = min(p["xx"][0] - E["xx"][0], E["xx"][1] - p["xx"][1], p["yy"][0] - E["yy"][0], E["yy"][1] - p["yy"][1],
                 p["chi"][0] - E["chi"][0], E["chi"][1] - p["chi"][1])
    print("    run %s: %s   smallest margin %.2e" % (tag, t, float(margin)))

# the table of T023 as typed in the turn
turn = open(os.path.join(HERE, "visionary_T022_turn.md")).read()
tab = {
    "chi": re.search(r"\\chi\^\*=d\\theta/dL\^\*\$ \| \$(-[0-9.]+)\\pm(\d)\\times10\^\{-(\d+)\}", turn),
    "xx": re.search(r"B\^\*_\{xx\}=b\^\*_\{\\rm short\}\$ \| \$\+([0-9.]+)\\pm(\d)\\times10\^\{-(\d+)\}", turn),
    "yy": re.search(r"B\^\*_\{yy\}=b\^\*_\{\\rm long\}\$ \| \$(-[0-9.]+)\\pm(\d)\\times10\^\{-(\d+)\}", turn),
}
ok = True
for k, mm in tab.items():
    c, r = Fr(mm.group(1)), Fr(int(mm.group(2)), 10 ** int(mm.group(3)))
    same = (c, r) == cert[k]
    ok &= same
    print("    T023 table, %-3s: centre and radius identical to Lean `Certificate.%s`: %s" % (k, k, same))
mm = re.search(r"B\^\*_\{xy\},B\^\*_\{yx\}\$ \| \$\\lvert\\cdot\\rvert\\le([0-9.]+)\\times10\^\{-(\d+)\}", turn)
r = Fr(mm.group(1)) / 10 ** int(mm.group(2))
print("    T023 table, xy/yx: bound identical to Lean: %s" % (r == cert["xy"][1] == cert["yx"][1]))

# ---------------------------------------------------------------- (4) the JSON files
print("(4) the T022 JSON certificate of run B against the EXACT endpoints of the same run")
print("    (visionary_T032_certificate_exact.json: re-run by visionary_T032_rerun.py, log identical to run B's;")
print("     endpoints = exact dyadic endpoints of the Arb balls, written with 60 places, floor / ceil):")


def ulp(s):
    """one unit of the last printed digit of a decimal string (with optional exponent)."""
    mm = re.match(r"-?(\d+)(?:\.(\d*))?(?:e(-?\d+))?$", s)
    dec = len(mm.group(2) or "")
    ex = int(mm.group(3) or 0)
    return Fr(10) ** (ex - dec)


def walk(d, path=""):
    if isinstance(d, dict) and "lower" in d:
        yield path, d
    elif isinstance(d, dict):
        for k, v in d.items():
            yield from walk(v, path + "/" + k)


old = json.load(open(os.path.join(HERE, "visionary_T022_certificate_alt.json")))
exact_path = os.path.join(HERE, "visionary_T032_certificate_exact.json")
if os.path.exists(exact_path):
    ex = json.load(open(exact_path))
    exd = dict(walk(ex))
    bad, bad_w, n = [], [], 0
    for path, d in walk(old):
        n += 1
        lo, hi = Fr(d["lower"]), Fr(d["upper"])
        elo, ehi = Fr(exd[path]["lower"]), Fr(exd[path]["upper"])
        if not (lo <= elo and ehi <= hi):
            bad.append(path)
        if not (lo - ulp(d["lower"]) - Fr(1, 10 ** 60) <= elo and ehi <= hi + ulp(d["upper"]) + Fr(1, 10 ** 60)):   # 1e-60: the exact file's own outward rounding
            bad_w.append(path)
    print("    %d intervals; T022 JSON interval does NOT contain the exact ball: %d of them" % (n, len(bad)))
    print("        %s" % ", ".join(bad))
    print("    after moving each T022 bound outward by one unit of its last digit, not contained: %s" % (bad_w or "none"))
    # the exact endpoints against the Lean structures
    g = lambda *p: (Fr(exd["/" + "/".join(p)]["lower"]), Fr(exd["/" + "/".join(p)]["upper"]))
    xx, yy, xy, yx, chi = g("Bstar", "xx"), g("Bstar", "yy"), g("Bstar", "xy"), g("Bstar", "yx"), g("chi_star")
    tc = {"xx": cert["xx"][0] - cert["xx"][1] <= xx[0] and xx[1] <= cert["xx"][0] + cert["xx"][1],
          "yy": cert["yy"][0] - cert["yy"][1] <= yy[0] and yy[1] <= cert["yy"][0] + cert["yy"][1],
          "xy": max(abs(xy[0]), abs(xy[1])) <= cert["xy"][1], "yx": max(abs(yx[0]), abs(yx[1])) <= cert["yx"][1],
          "chi": cert["chi"][0] - cert["chi"][1] <= chi[0] and chi[1] <= cert["chi"][0] + cert["chi"][1]}
    print("    exact endpoints (run B) imply Lean `Certificate`: %s" % tc)
    use = {"xx": max(abs(xx[0] - cert["xx"][0]), abs(xx[1] - cert["xx"][0])) / cert["xx"][1],
           "yy": max(abs(yy[0] - cert["yy"][0]), abs(yy[1] - cert["yy"][0])) / cert["yy"][1],
           "xy": max(abs(xy[0]), abs(xy[1])) / cert["xy"][1], "yx": max(abs(yx[0]), abs(yx[1])) / cert["yx"][1],
           "chi": max(abs(chi[0] - cert["chi"][0]), abs(chi[1] - cert["chi"][0])) / cert["chi"][1]}
    print("    fraction of each Certificate radius used: " + ", ".join("%s %.3f" % (k, float(v)) for k, v in use.items()))
    t = [E["xx"][0] <= xx[0], xx[1] <= E["xx"][1], E["yy"][0] <= yy[0], yy[1] <= E["yy"][1],
         max(abs(xy[0]), abs(xy[1])) <= E["off"], max(abs(yx[0]), abs(yx[1])) <= E["off"],
         E["chi"][0] <= chi[0], chi[1] <= E["chi"][1]]
    print("    exact endpoints (run B) imply Lean `Enclosure`: %s" % all(t))
    # the other rows of the T023 table against the exact endpoints
    rows = {"/E": ("-1.287141996028791117872762410227394537788", "5e-41"),
            "/Tstar": ("9.237681250724549696170210442390969217414", "2e-40"),
            "/a": ("1.997199964184076777030498755", "4e-28"), "/b": ("-0.595193335037425897369939443", "5e-28"),
            "/two_minus_a": ("0.002800035815923222969501245", "4e-28"),
            "/kappa": ("-0.0696182420059418712666476854", "7e-29")}
    okrows = {}
    for path, (cen, rad) in rows.items():
        assert cen in turn or cen.lstrip("-") in turn, cen
        elo, ehi = Fr(exd[path]["lower"]), Fr(exd[path]["upper"])
        okrows[path] = Fr(cen) - Fr(rad) <= elo and ehi <= Fr(cen) + Fr(rad)
    print("    other rows of the T023 table (E, T*, a, b, 2-a, kappa: centre +/- radius as printed in the turn) contain the exact balls: %s" % okrows)
else:
    print("    (exact certificate not present: run visionary_T032_rerun.py first)")

# ---------------------------------------------------------------- (5) the CRAFTSMAN's independent centres
print("(5) CRAFTSMAN T031 section 6 (binary128, no interval arithmetic, no shared code) minus Certificate centre:")
cm = {"chi": ("-14.364051305901270191120483630", "4e-27"), "xx": ("1.46001277646926305553005450351", "9e-29"),
      "yy": ("-3.93485153135518176215244875411", "4e-28")}
for k, (v, spread) in cm.items():
    d = Fr(v) - cert[k][0]
    print("    %-3s difference %+.2e   (his spread %s; inside: %s)" % (k, float(d), spread, abs(d) <= Fr(spread)))

# ---------------------------------------------------------------- (6) derived enclosures, recomputed rigorously
# visionary_T022_post.py part (3) built its balls from the nearest-rounded JSON strings.  Here: balls from the
# exact endpoints (fmpq -> arb, outward), 400 bits.
try:
    from flint import arb, fmpq, ctx
    ctx.prec = 400
    ex = json.load(open(os.path.join(HERE, "visionary_T032_certificate_exact.json")))

    def B(d):
        lo, hi = Fr(d["lower"]), Fr(d["upper"])
        return arb(fmpq(lo.numerator, lo.denominator)).union(arb(fmpq(hi.numerator, hi.denominator)))

    bs, bl, chi, Tst = B(ex["b_short"]), B(ex["b_long"]), B(ex["chi_star"]), B(ex["Tstar"])
    Kn, Kl, Ks = (1 - bs / chi) * (1 - bl / chi), (1 - bs / bl) * (1 - chi / bl), (1 - bl / bs) * (1 - chi / bs)
    print("(6) derived enclosures from the exact endpoints (replaces part (3) of visionary_T022_post.out):")
    print("    K_n = %s   sqrt = %s" % (Kn.str(30), Kn.sqrt().str(30)))
    print("    K_l = %s   sqrt(-K_l) = %s" % (Kl.str(30), (-Kl).sqrt().str(30)))
    print("    K_s = %s   sqrt(K_s) = %s" % (Ks.str(30), Ks.sqrt().str(30)))
    lam = ((bs - bl) * (bl - chi)).sqrt()
    print("    exponent of the long-axis family per unit of L*: sqrt((b_s-b_l)(b_l-chi)) = %s ; per unit of angle (divide by |b_l|): %s"
          % (lam.str(30), (lam / abs(bl)).str(30)))
    print("    1/(4 b*): normal %s, long %s, short %s" % ((1 / (4 * chi)).str(34), (1 / (4 * bl)).str(34), (1 / (4 * bs)).str(34)))
    oldc = {"normal": ("-0.01740456050148546781666192134", "9.82e-30", chi), "long": ("-0.06353479871040999595876123261", "2.57e-30", bl),
            "short": ("0.1712313782654511786495023217", "2.50e-29", bs)}
    for k, (c, r, bb) in oldc.items():
        v = 1 / (4 * bb)
        lo, hi = Fr(c) - Fr(r), Fr(c) + Fr(r)
        inside = bool(v >= arb(fmpq(lo.numerator, lo.denominator))) and bool(v <= arb(fmpq(hi.numerator, hi.denominator)))
        print("    the T022 post.out ball for 1/(4 b*) %-6s contains the rigorous one: %s" % (k, inside))
    old3 = {"K_n": ("0.799862109580287945933914291", "4.37e-28"), "K_l": ("-3.63391539355660274445766942", "6.50e-27"),
            "K_s": ("40.0484070269399548964584369", "5.57e-26")}
    for k, v in (("K_n", Kn), ("K_l", Kl), ("K_s", Ks)):
        c, r = old3[k]
        lo, hi = Fr(c) - Fr(r), Fr(c) + Fr(r)
        inside = bool(v >= arb(fmpq(lo.numerator, lo.denominator))) and bool(v <= arb(fmpq(hi.numerator, hi.denominator)))
        print("    the T022 post.out ball for %s contains the rigorous one: %s" % (k, inside))
except ImportError:
    print("(6) python-flint not available")
