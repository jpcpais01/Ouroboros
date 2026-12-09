"""CRAFTSMAN T016: envelope of |phi(i)| z^i (z=1/(log2 3-1)) in windows; local decay rate of the envelope."""
import json, math, glob
import numpy as np
L2 = math.log2(3); z = 1/(L2-1)
b = json.load(open(sorted(glob.glob("craftsman_T016_phi_*.json"))[-1]))
ph = {int(k): abs(complex(v["re"], v["im"])) for k, v in b.items()}
M = max(ph); W = 50
print(" window      max|phi|z^i    max|phi|*3^{i/2}   envelope rate (ln of window-max ratio / 50)")
prev = None
for a in range(1, M+1, W):
    idx = range(a, min(a+W, M+1)); mx = max(ph[i]*z**i for i in idx); mx3 = max(ph[i]*3**(i/2) for i in idx)
    imax = max(idx, key=lambda i: ph[i]*3**(i/2))
    rate = (math.log(prev) - math.log(max(ph[i] for i in idx)))/W if prev else float('nan')
    print(f" {a:4d}-{a+W-1:4d}   {mx:.3e}      {mx3:.3e}  (at {imax})   {rate:.4f}")
    prev = max(ph[i] for i in idx)
ii = np.arange(100, M+1); y = np.log([ph[i] for i in ii])
co = np.linalg.lstsq(np.vstack([np.ones_like(ii), -ii, -np.log(ii)]).T.astype(float), y, rcond=None)[0]
print(f"fit 100..{M}: ln|phi| = {co[0]:.2f} - {co[1]:.5f} i - {co[2]:.2f} ln i")
