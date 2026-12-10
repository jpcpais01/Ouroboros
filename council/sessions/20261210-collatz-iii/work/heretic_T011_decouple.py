# HERETIC T011: is the full-depth residue Y_m mod 3^m decoupled from the total length S_m?
# Y_m = sum_{l<m} 3^l 2^{-S_{l+1}}, gaps a_i iid Geom(1/2) (unconditioned law f_m),
# g_{m,s} = law of Y_m mod 3^m given S_m = s  (= uniform compositions of s into m parts).
# h_{k,m} (T003) is the mixture of g_{m,s}, s<=k, with weights C(s-1,m-1).
# Exact DP: G_i(x,s) = sum_{a: 2^a x = 1 mod 3} G_{i-1}((2^a x-1)/3 mod 3^{i-1}, s-a)   (first-gap peeling)
# Metrics compared with a Poisson baseline (an exact law with lambda=C(s-1,m-1)/3^m atoms per cell
# cannot be closer to a smooth profile than counting noise).
import numpy as np, sys
from math import comb, lgamma, exp, log, floor
from scipy.stats import poisson
def build(m, smax):
    G = np.zeros((1, smax+1)); G[0,0] = 1.0
    for i in range(1, m+1):
        Q, Qp = 3**i, 3**(i-1)
        x = np.arange(Q, dtype=np.int64)
        Gn = np.zeros((Q, smax+1))
        p2 = 1
        for a in range(1, smax+1):
            p2 = (p2*2) % Q
            mask = (p2 * x) % 3 == 1
            xs = x[mask]
            y = ((p2*xs - 1) % Q) // 3
            Gn[mask, a:] += G[y % Qp, :smax+1-a]
        G = Gn
    return G
def fm(m, amax=80):
    f = np.ones(1)
    for i in range(1, m+1):
        Q, Qp = 3**i, 3**(i-1)
        x = np.arange(Q, dtype=np.int64); fn = np.zeros(Q); p2 = 1
        for a in range(1, amax):
            p2 = (p2*2) % Q
            mask = (p2*x) % 3 == 1
            y = ((p2*x[mask]-1) % Q)//3
            fn[mask] += 3.0 * 0.5**a * f[y % Qp]
        f = fn
    return f
def proj(v, m, d):  # density on Z/3^m -> Z/3^{m-d}
    return v.reshape(3**d, 3**(m-d)).mean(axis=0) if d>0 else v
def mad_pois(mu):   # E|Pois(mu)-mu|
    mu = np.maximum(mu, 1e-300); n = np.floor(mu)
    from scipy.special import gammaln
    return 2*np.exp(-mu + (n+1)*np.log(mu) - gammaln(n+1))
def U(h, t): return h[h>t].sum()/len(h)
def U_pois(f, lam, t):  # E int (N/lam) 1{N/lam>t}, N~Pois(lam f)
    mu = lam*f; thr = np.floor(t*lam)   # N > t*lam  <=> N >= thr+1
    # E[N 1{N>=j}] = mu P(N>=j-1)
    return np.mean(mu*poisson.sf(thr-1, mu))/lam
if __name__ == "__main__":
    M = int(sys.argv[1])
    for m in range(6, M+1):
        smax = int(2*m + 3.2*np.sqrt(2*m)) + 2
        G = build(m, smax); f = fm(m)
        assert all(abs(G[:,s].sum()-comb(s-1,m-1)) < 1e-6*max(1,comb(s-1,m-1)) for s in range(m, smax+1))
        print(f"== m={m}  3^m={3**m}  sd(S_m)={np.sqrt(2*m):.2f}   U_f(4)={U(f,4):.4f} U_f(8)={U(f,8):.4f} U_f(16)={U(f,16):.4f}")
        print("  s  (s-2m)/sd  lam   | L1(g_s,f) depth m, m-1, m-2, m-3 [Poisson baseline]          | U_g(4) [base]   U_g(8) [base]")
        for s in range(2*m - int(2*np.sqrt(2*m)), smax+1, max(1, int(np.sqrt(2*m)/2))):
            C = comb(s-1, m-1); g = 3**m*G[:,s]/C
            out = []
            for d in range(4):
                gp, fp = proj(g, m, d), proj(f, m, d)
                lam = C/3**(m-d)
                out.append((np.abs(gp-fp).mean(), np.mean(mad_pois(lam*fp))/lam))
            print(f" {s:3d} {(s-2*m)/np.sqrt(2*m):+5.2f} {C/3**m:7.2f} | " + "  ".join(f"{a:.3f}[{b:.3f}]" for a,b in out)
                  + f" | {U(g,4):.4f}[{U_pois(f,C/3**m,4):.4f}] {U(g,8):.4f}[{U_pois(f,C/3**m,8):.4f}]", flush=True)
