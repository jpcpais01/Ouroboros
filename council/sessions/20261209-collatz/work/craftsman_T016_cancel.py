"""CRAFTSMAN T016: is there leading-order cancellation in the renewal sum mu^ = sum_j A(j) phi(n+1-j) (V-004)?
A(j) = E[e(C_j); tau=j].  Compare |sum|, sum|A phi|, |A(n+1)| (no-overshoot term), P(tau>n), across n."""
import math, json, glob, sys
import numpy as np
from scipy.signal import lfilter
L2 = math.log2(3); th = 1/L2; H = -th*math.log2(th)-(1-th)*math.log2(1-th); c = (1-H)*math.log(3)
ph = {int(k): complex(v["re"], v["im"]) for k, v in json.load(open(sorted(glob.glob("craftsman_T016_phi_*.json"))[-1])).items()}
ph[0] = 1.0
scan = {}
for f in glob.glob("craftsman_T016_scan_[ab].json"): scan.update({int(k): v for k, v in json.load(open(f)).items()})
def profile(n, s):
    N = 3**n; t = np.arange(s+1)
    Y = [pow(2, s-u, N) for u in range(s+1)]
    P = np.zeros(s+1, complex); P[0] = 1.0; Pr = np.zeros(s+1); Pr[0] = 1.0
    A = np.zeros(n+2, complex); PT = np.zeros(n+2); w = 0.5**(s-t)
    for k in range(1, n+1):
        A[k] = (P*w).sum(); PT[k] = (Pr*w).sum()
        P = lfilter([0, .5], [1, -.5], P); Pr = lfilter([0, .5], [1, -.5], Pr)
        m3 = 3**(k-1)
        phs = np.array([((m3*Y[u]) % N)/N for u in range(s+1)])
        P = P*np.exp(2j*math.pi*phs)
    A[n+1] = P.sum(); PT[n+1] = Pr.sum()
    return A, PT
print("   n     |mu^|        sum|A phi|    ratio   |A(n+1)|     P(tau>n)     |mu^|*sqrt(n)*e^{cn}  P(tau>n)*sqrt(n)*e^{cn}")
for n in [int(x) for x in sys.argv[1:]] or [50, 100, 200, 400, 600]:
    s = scan[n]["s"]; A, PT = profile(n, s)
    terms = np.array([A[j]*ph[n+1-j] for j in range(1, n+2)])
    tot = terms.sum(); ab = np.abs(terms).sum()
    print(f"{n:5d}  {abs(tot):.4e}  {ab:.4e}  {ab/abs(tot):7.2f}   {abs(A[n+1]):.4e}  {PT[n+1]:.4e}   {abs(tot)*math.sqrt(n)*math.exp(c*n):.4f}   {PT[n+1]*math.sqrt(n)*math.exp(c*n):.4f}   (check vs scan {scan[n]['R']:.4e})", flush=True)
