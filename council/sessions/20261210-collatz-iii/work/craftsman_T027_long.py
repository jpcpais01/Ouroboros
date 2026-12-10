# long run (J up to ~1000) of the windowed recursion; prints m, |phi(m)|, sup_window, argmax offset, sup*m*3^(eta m)
import sys, math, numpy as np
sys.path.insert(0, '.')
from craftsman_T027_window import run
J = int(sys.argv[1]); lo = -80; hi = int(1.2*J*math.log2(3)) + 80
eta = 1 - (lambda p: -(p*math.log2(p)+(1-p)*math.log2(1-p)))(1/math.log2(3))
def cb(k, s0, G):
    seg = np.abs(G[lo-s0:hi-s0+1]); i = int(seg.argmax())
    print(f"{k} {abs(G[-s0]):.6e} {seg[i]:.6e} {lo+i-k*math.log2(3):+.2f} {seg[i]*k*3**(eta*k):.5f}", flush=True)
run(J, lo, hi, 3, M=60, callback=cb)
