"""CRAFTSMAN T016: certify L(n) <= |mu^_n(2^{s_n})| <= M(n) for n in [a,b], s_n = argmax from the float scan."""
import sys, json, glob, math, time
from flint import arb
from craftsman_T016_certify import mu_ball, tail_bound
a, b = int(sys.argv[1]), int(sys.argv[2])
scan = {}
for f in glob.glob("craftsman_T016_scan_[ab].json"): scan.update({int(k): v for k, v in json.load(open(f)).items()})
out = {}; fn = f"craftsman_T016_certL_{a}_{b}.json"; tb = float(tail_bound(1))  # tail bound is n-independent? recomputed below
for n in range(a, b+1):
    t0 = time.time(); s = scan[n]["s"]; prec = 400 + n//2
    zz = mu_ball(n, s, 1, prec); tb = tail_bound(n); ab = abs(zz)
    Lw = float((ab.lower() - arb(float(tb)*(1+1e-9) + 1e-300)).lower())
    out[n] = dict(s=s, float=scan[n]["R"], mid=float(ab.mid()), rad=float(ab.rad()), tail=float(tb), L=Lw, ok=Lw > 0)
    print(f"n={n} s={s} L={Lw:.6e} float={scan[n]['R']:.6e} rad={float(ab.rad()):.1e} tail={float(tb):.1e} ({time.time()-t0:.1f}s)", flush=True)
    json.dump(out, open(fn, "w"))
