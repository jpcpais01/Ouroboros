# SKEPTIC T034: independent audit of the spine lemma V-033 (Visionary T032 sec.2).
# mu_n = law of X mod 3^n, X = sum_{j>=1} 3^{j-1} 2^{-(a_1+..+a_j)}, a_i iid Geom(1/2) on {1,2,...}.
# f_n = 3^n mu_n (Haar density on Z/3^n).
import numpy as np, math, random
NMAX = 11
def mu_rec(n, prev):
    """recursion X = phi_{a1}(X'), phi_a(z)=(1+3z)/2^a: mu_n(c)=sum_{a: 2^a c = 1 mod 3} 2^-a mu_{n-1}((2^a c-1)/3).
    Terms a>64 have total weight < 2^-64 and are dropped."""
    if n == 0: return np.array([1.0])
    M = 3**n; c = np.arange(M, dtype=np.int64); out = np.zeros(M)
    for a in range(1, 65):
        p2 = pow(2, a, M); v = (p2*c) % M
        ok = (v % 3) == 1
        out[ok] += 2.0**(-a) * prev[((v[ok]-1)//3) % 3**(n-1)]
    return out
mus=[np.array([1.0])]
for n in range(1,NMAX+1): mus.append(mu_rec(n,mus[-1]))
for n in range(NMAX+1): assert abs(mus[n].sum()-1) < 1e-9, n
f = [3**n*mus[n] for n in range(NMAX+1)]

# (0) recursion vs direct Monte Carlo of the series (checks the spine identity X = phi_{a1}(X'))
rng = random.Random(1); n0 = 6; M0 = 3**n0; cnt = np.zeros(M0); S_ = 400000
for _ in range(S_):
    x = 0; e = 0; p3 = 1
    for j in range(1, n0+1):
        a = 1
        while rng.random() < 0.5: a += 1
        e += a
        x = (x + p3*pow(2, -e, M0)) % M0; p3 *= 3
    cnt[x] += 1
tv = 0.5*np.abs(cnt/S_ - mus[n0]).sum()
print(f"(0) TV(Monte Carlo series mod 3^6, recursion mu_6) = {tv:.4f}  (noise ~ {math.sqrt(M0/S_)/2:.4f})")

# (1) pointwise one-step inequality f_n(phi_a z) >= 3*2^-a f_{n-1}(z), all z mod 3^{n-1}, a<=40
worst = math.inf
for n in range(1, NMAX+1):
    M = 3**n; m = 3**(n-1)
    for a in range(1, 41):
        inv = pow(2, -a, M)
        z = np.arange(m, dtype=np.int64); c = ((1+3*z)*inv) % M
        worst = min(worst, (f[n][c] - 3*2.0**(-a)*f[n-1][z]).min())
print(f"(1) min over n<=11,a<=40,z of f_n(phi_a z) - 3*2^-a f_(n-1)(z) = {worst:.3e} (must be >= 0)")

# (2) P(tau_t <= k), W_k = prod 3*2^{-a_i}: DP on (#a's sum e, k): W_k = 3^k 2^{-e}
def P_tau_le(t, kmax):
    # state: distribution of e for paths not yet stopped; stop when 3^k 2^-e >= 2t
    res = []; alive = {0: 1.0}; stopped = 0.0
    if 1.0 >= 2*t: return [1.0]*(kmax+1)
    res.append(0.0)
    for k in range(1, kmax+1):
        new = {}
        for e, p in alive.items():
            for a in range(1, 60):
                q = p*2.0**(-a); e2 = e+a
                if k*math.log(3) - e2*math.log(2) >= math.log(2*t) - 1e-12: stopped += q
                elif q > 1e-17: new[e2] = new.get(e2, 0)+q
        alive = new; res.append(stopped)
    return res
print("(2) t, P(tau<=11), P(tau<=150) vs 1/(3t); mu_n{f_n>=t} vs (1/2)P(tau<=n) for n=11")
for t in [0.5, 1, 2, 4, 8, 16, 32]:
    pt = P_tau_le(t, 150)
    lhs = mus[NMAX][f[NMAX] >= t].sum()
    ok_all = all(mus[n][f[n] >= t].sum() >= 0.5*pt[n]-1e-12 for n in range(NMAX+1))
    print(f"   t={t:5}: P(tau<=11)={pt[11]:.4f} P(tau<=150)={pt[150]:.4f} 1/(3t)={1/(3*t):.4f} | mu_11{{f>=t}}={lhs:.4f} >= {0.5*pt[11]:.4f} ; all n<=11: {ok_all}")

# (3) mu_m{f_m >= 1/2} >= 1/2 (the 'restart' step)
print("(3) min_m mu_m{f_m>=1/2} =", min(mus[m][f[m] >= 0.5].sum() for m in range(NMAX+1)))
# (4) the consequence E_mu min(f_n,T) >= (1/6) ln 2T  (liminf statement; finite-n check)
for T in [2, 8, 32]:
    print(f"(4) T={T}: E_mu11 min(f,T) = {(mus[NMAX]*np.minimum(f[NMAX],T)).sum():.3f} vs (1/6)ln2T = {math.log(2*T)/6:.3f}")
