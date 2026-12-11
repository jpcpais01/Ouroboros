"""
visionary_T032_rerun.py -- re-run of the eight's certificate (run B settings) with a RIGOROUS serialisation.

Why: visionary_T022_rig.lo_hi wrote the JSON bounds with arb.str(d, radius=False), which rounds to nearest
(30 significant digits), although its docstring says "rounded down / rounded up".  The T022 JSON files are
therefore not enclosures in their last digit, and too coarse to imply the Lean structure `Certificate`
(radii 3e-32).  The stdout of the runs (balls printed by arb.str with radius) was and is rigorous.

What this does: copies visionary_T022_rig.py and visionary_T022_eight.py UNCHANGED into a scratch directory,
replaces only the function `lo_hi` (in memory) by an exact one, and runs the script.
New lo_hi: the endpoints of an Arb ball are exact dyadic rationals (arb.lower(), arb.upper(), man_exp);
they are converted exactly to Fractions and written as decimals with 60 places, lower rounded DOWN (floor),
upper rounded UP (ceil), in integer arithmetic.

Usage: python3 visionary_T032_rerun.py [n12 order bits]      (default 48 34 448 = run B)
Output: visionary_T032_certificate_exact.json, visionary_T032_rerun.out (same directory as this file).
"""
import sys, os, shutil, runpy, io, contextlib, hashlib
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = sys.argv[4] if len(sys.argv) > 4 else "/tmp/s2/vis_rerun"
args = sys.argv[1:4] if len(sys.argv) > 3 else ["48", "34", "448"]
os.makedirs(SCR, exist_ok=True)
for f in ("visionary_T022_rig.py", "visionary_T022_eight.py"):
    shutil.copyfile(os.path.join(HERE, f), os.path.join(SCR, f))
    print("# %s sha256 %s" % (f, hashlib.sha256(open(os.path.join(SCR, f), "rb").read()).hexdigest()[:16]), flush=True)
sys.path.insert(0, SCR)
import visionary_T022_rig as R

PLACES = 60


def exact(x):
    """Exact Fraction of an exact Arb ball."""
    assert x.is_exact() and x.is_finite()
    m, e = x.man_exp()
    m, e = int(m), int(e)
    return Fr(m) * (Fr(2) ** e)


def dec(fr, up):
    """Decimal string with PLACES places, rounded down (up=False) or up (up=True); exact integer arithmetic."""
    s = fr * 10 ** PLACES
    n = s.numerator // s.denominator                      # floor
    if up and n * s.denominator != s.numerator:
        n += 1
    sign = "-" if n < 0 else ""
    n = abs(n)
    ip, fp = divmod(n, 10 ** PLACES)
    return "%s%d.%0*d" % (sign, ip, PLACES, fp)


def lo_hi(x, d=25):
    lo, hi = exact(x.lower()), exact(x.upper())
    slo, shi = dec(lo, False), dec(hi, True)
    assert Fr(slo) <= lo and hi <= Fr(shi)
    return slo, shi


R.lo_hi = lo_hi
sys.argv = [os.path.join(SCR, "visionary_T022_eight.py")] + args + ["_T032"]
runpy.run_path(sys.argv[0], run_name="__main__")
shutil.copyfile(os.path.join(SCR, "visionary_T022_certificate_T032.json"),
                os.path.join(HERE, "visionary_T032_certificate_exact.json"))
print("# exact certificate copied to visionary_T032_certificate_exact.json", flush=True)
