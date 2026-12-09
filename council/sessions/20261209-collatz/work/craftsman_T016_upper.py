"""CRAFTSMAN T016: UPPER bounds for the sub-critical resonant family, from V-004 + triangle inequality (Theorem U, T016 §4):
  |mu^_n(2^s)| <= B(n,s) := sum_{j=1}^{n} P(Bin(s,1/2)=j-1) w(n+1-j) + P(Bin(s,1/2)>=n),
  w(i) = certified upper bound for |phi(i)| (i<=Mphi, from craftsman_T016_phi_*.json), w(i)=1 beyond.
  [P(tau=j)=P(exactly j-1 block-ends among the first s fair coin flips)=C(s,j-1)/2^s.]
B(n) := max_{0<=s<=n log2 3} B(n,s) bounds R_<=(n) := max_{0<=s<=n log2 3}|mu^_n(2^s)|.  Compared with certified L(n).
Also Theorem U: B(n,s) <= Phi_n(z) 3^{-(1-H(theta))n}, Phi_n(z)=sum_{i<=n}|phi(i)| z^i, z=1/(log2 3-1)."""
import json, math, glob, sys
import numpy as np
from scipy.special import gammaln
L2 = math.log2(3); th = 1/L2; H = -th*math.log2(th)-(1-th)*math.log2(1-th); cinf = (1-H)*math.log(3); z = 1/(L2-1)
phf = sorted(glob.glob("craftsman_T016_phi_*.json"))[-1]; ph = {int(k): v for k, v in json.load(open(phf)).items()}
Mphi = max(i for i in ph if all(j in ph for j in range(1, i+1)))
w = np.ones(2001); w[0] = 1.0
for i in range(1, Mphi+1): w[i] = min(1.0, ph[i]["abs_upper"])
Lc = {}
for f in glob.glob("craftsman_T010_cert_*.json") + glob.glob("craftsman_T016_certL_*.json"):
    for k, v in json.load(open(f)).items(): Lc[int(k)] = v["L"]
def B(n, slo=0):
    S = np.arange(slo, int(math.floor(n*L2))+1)[:, None].astype(float); j = np.arange(1, n+1)[None, :].astype(float)
    k = j - 1
    logpmf = gammaln(S+1) - gammaln(k+1) - gammaln(np.maximum(S-k, 0)+1) - S*math.log(2)
    pmf = np.where(k <= S, np.exp(logpmf), 0.0)
    wt = w[(n+1-j).astype(int)]
    tail = np.clip(1.0 - pmf.sum(axis=1), 0, None)       # P(Bin(s,1/2) >= n) = 1 - sum_{k<n} pmf
    # numerically safer tail for large s: direct sum of pmf for k>=n
    kk = np.arange(n, int(S.max())+1)[None, :].astype(float)
    lp2 = gammaln(S+1) - gammaln(kk+1) - gammaln(np.maximum(S-kk, 0)+1) - S*math.log(2)
    tail2 = np.where(kk <= S, np.exp(lp2), 0.0).sum(axis=1)
    b = (pmf*wt).sum(axis=1) + tail2
    i = int(np.argmax(b)); return b[i]*(1+1e-9), i+slo
if __name__ == "__main__":
    print(f"phi bounds from {phf}, certified for i<={Mphi};  z={z:.6f}, c_inf={cinf:.6f}")
    Phi = np.cumsum([w[i]*z**i for i in range(0, Mphi+1)])
    phimid = [1.0] + [abs(complex(ph[i]["re"], ph[i]["im"])) for i in range(1, Mphi+1)]
    Phimid = np.cumsum([phimid[i]*z**i for i in range(0, Mphi+1)])
    for i in [10, 25, 50, 100, 150, 200, 300, 400, 500, 600]:
        if i <= Mphi: print(f"  Phi_{i}(z): certified {Phi[i]:.4f}   midpoint-values {Phimid[i]:.6f}   |phi(i)| z^i = {phimid[i]*z**i:.3e}")
    ii = np.arange(40, Mphi+1); y = np.log([phimid[i] for i in ii]); g = -np.polyfit(ii, y, 1)[0]
    print(f"  phi decay fit 40..{Mphi}: gamma = {g:.5f}  (critical ln z = {math.log(z):.5f}; sqrt-cancel ln3/2 = {math.log(3)/2:.5f})")
    for a, b_ in [(40, 200), (200, 400), (400, Mphi)]:
        if b_ <= Mphi:
            jj = np.arange(a, b_+1); print(f"     window {a}..{b_}: gamma = {-np.polyfit(jj, np.log([phimid[i] for i in jj]), 1)[0]:.5f}")
    ns = [int(x) for x in sys.argv[1:]] or [10, 20, 50, 100, 150, 200, 243, 300, 400, 500, 600, 700, 729, 800, 900, 1000]
    print("\n    n      L(n) certified    B(n) upper     s_B   B/L     B*3^{(1-H)n}")
    allc = [B(n)[0]*math.exp(cinf*n) for n in range(1, Mphi+1)]
    print(f"ALL n<=Mphi={Mphi}, all 0<=s<=n log2 3: max_n B(n) 3^((1-H)n) = {max(allc):.4f} at n={1+int(np.argmax(allc))}")
    print("(for n>Mphi: B(n) is the max over the window s in [n log2 3 - 40, n log2 3] only)")
    for n in ns:
        b, sb = B(n) if n <= Mphi else B(n, int(math.floor(n*L2)) - 40); Ln = Lc.get(n, float('nan'))
        print(f"{n:5d}   {Ln:.4e}      {b:.4e}   {sb:5d}  {b/Ln:7.2f}   {b*math.exp(cinf*n):.4f}", flush=True)
