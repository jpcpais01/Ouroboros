#!/usr/bin/env python3
"""VISIONARY T021: do automatic parity words beyond the single-repetition barrier exist for 3x+1?
Construction: u = sigma^inf(0), sigma k-uniform on a LARGE alphabet (A = 8..16) with random images,
v = tau(u) with tau mapping most letters to 1 (expanding density).  Lower bound for the stammering of v:
every prefix of u of length A+1 repeats a letter, so dio(v) >= 1 + 1/A (Adamczewski-Bugeaud), and the
self-similar windows of u rescale.  Survivor := dio_v (numerical, windows with s+P >= 24, N letters)
<= kappa_3 = alpha*log2(3) - margin.
For each survivor report the spectrum of the incidence matrix seen by the coding: the 'Mahler class'
(|lambda| <= 1 for every non-PF eigenvalue excited by tau) versus the hard class.
"""
import math, random, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from visionary_T021_survey import dio, fixed_point, eventually_periodic

L3 = math.log2(3)

def excited_spectrum(sig, tau, A):
    # M[b][a] = number of b in sigma(a); counts evolve n(kt) = M n(t); N(t) = <tau, n(t)>
    M = np.zeros((A, A))
    for a in range(A):
        for b in sig[a]:
            M[b][a] += 1
    ev, W = np.linalg.eig(M.T)          # left eigenvectors of M
    # expand tau in eigenbasis of M^T: tau = sum c_i w_i ; excited eigenvalues have c_i != 0
    c = np.linalg.lstsq(W, np.array(tau, float), rcond=None)[0]
    lam = sorted(((abs(e), abs(ci)) for e, ci in zip(ev, c)), reverse=True)
    return [round(l, 3) for l, ci in lam if ci > 1e-8]

def run(samples=150, N=8000, seed=7, minlen=200):
    rng = random.Random(seed)
    found, tried = [], 0
    global allres; allres = []
    while tried < samples:
        A = rng.choice([8, 10, 12, 16]); k = rng.choice([3, 4, 5])
        sig = {e: [rng.randrange(A) for _ in range(k)] for e in range(A)}
        sig[0][0] = 0
        u = fixed_point(sig, 0, N)
        if u is None or len(set(u)) < A // 2: continue
        p1 = rng.choice([0.75, 0.8, 0.85, 0.9])
        tau = [1 if rng.random() < p1 else 0 for _ in range(A)]
        v = [tau[e] for e in u]
        if eventually_periodic(v) or sum(v) == len(v): continue
        tried += 1
        alpha = sum(v[N // 3:]) / (N - N // 3)
        kap = alpha * L3
        if kap <= 1.05: continue
        dv, arg = dio(v, minlen=minlen)
        allres.append((kap, dv))
        if dv < kap - 0.02:
            found.append((A, k, alpha, kap, dv, arg, excited_spectrum(sig, tau, A), sig, tau))
    import numpy as _np
    mg = _np.array([d - c for c, d in allres])
    print("margins dio_v - kappa_3 over tried words (min, 5%, median):", round(mg.min(), 3), round(float(_np.quantile(mg, .05)), 3), round(float(_np.median(mg)), 3))
    print(f"random large-alphabet automatic words tried: {tried}; survivors of Lemma R for 3x+1 (dio_v < kappa_3-0.02, windows with s+P>={minlen}, N={N}): {len(found)}")
    for A, k, alpha, kap, dv, arg, spec, sig, tau in sorted(found, key=lambda r: r[4] - r[3])[:10]:
        hard = any(1.0 + 1e-6 < l < k - 1e-6 for l in spec[1:])
        print(f"   A={A:2d} k={k} alpha={alpha:.4f} kappa3={kap:.4f} dio_v={dv:.4f} best window(s,P,n)={arg}"
              f"  excited |eigenvalues|={spec[:6]}  -> {'HARD (|lambda|>1 excited)' if hard else 'Mahler class'}")
    return found

if __name__ == "__main__":
    f = run()
    # verify the best survivor at a longer prefix (dio estimate stable?)
    if f:
        A, k, alpha, kap, dv, arg, spec, sig, tau = min(f, key=lambda r: r[4] - r[3])
        u = fixed_point(sig, 0, 16000)
        v = [tau[e] for e in u]
        dv2, arg2 = dio(v, minlen=600)
        print(f"best survivor re-measured on N=16000 (s+P>=600): dio_v={dv2:.4f} at {arg2}; alpha={sum(v[4000:])/12000:.4f}, kappa3={sum(v[4000:])/12000*L3:.4f}")
        print("   sigma =", sig, " tau =", tau)
        import json
        json.dump(dict(sigma={str(e): w for e, w in sig.items()}, tau=tau, A=A, k=k), open(__file__.rsplit('/', 1)[0] + '/visionary_T021_survivor.json', 'w'))


def run_constant_weight(samples=120, N=8000, seed=11, minlen=200):
    """Part B: survivors inside the MAHLER CLASS.  sigma on A letters, k-uniform, every image sigma(a)
    contains exactly m letters of tau^{-1}(1) ('constant tau-weight').  Then N(kt)=m t exactly, so
    Phi_3(v) = -sum_t z^t g(u_t), z = 2^k/3^m: a Q-linear combination of the A one-variable Mahler
    series V_a(z)=sum_{u_t=a} z^t, which satisfy V(z) = M(z) V(z^k) (linear Mahler system)."""
    rng = random.Random(seed)
    found, tried, margins = [], 0, []
    while tried < samples:
        A = rng.choice([8, 12, 16]); k = rng.choice([4, 5, 6])
        m = rng.choice([k - 1, k - 1, k - 2]) if k >= 5 else k - 1
        ones = rng.sample(range(A), rng.randrange(A // 2, A - 1))
        if 0 not in ones: ones[0] = 0
        zeros = [a for a in range(A) if a not in ones]
        tau = [1 if a in ones else 0 for a in range(A)]
        sig = {}
        for a in range(A):
            w = [rng.choice(ones) for _ in range(m)] + [rng.choice(zeros) for _ in range(k - m)]
            rng.shuffle(w)
            sig[a] = w
        # make 0 the first letter of sigma(0) (0 is a one-letter)
        i0 = sig[0].index(0) if 0 in sig[0] else None
        if i0 is None:
            sig[0][[j for j, b in enumerate(sig[0]) if tau[b] == 1][0]] = 0
            i0 = sig[0].index(0)
        sig[0][0], sig[0][i0] = sig[0][i0], sig[0][0]
        assert all(sum(tau[b] for b in sig[a]) == m for a in range(A))
        u = fixed_point(sig, 0, N)
        if u is None: continue
        v = [tau[e] for e in u]
        if eventually_periodic(v): continue
        tried += 1
        alpha = m / k; kap = max(1.0, alpha * L3)
        dv, arg = dio(v, minlen=minlen)
        margins.append(dv - kap)
        if dv < kap - 0.02:
            found.append((A, k, m, alpha, kap, dv, arg))
    print(f"\nPart B (Mahler class: constant tau-weight, N(kt)=m t, bounded discrepancy): tried {tried}; "
          f"survivors of Lemma R for 3x+1 (dio_v < kappa_3-0.02, s+P>={minlen}, N={N}): {len(found)}")
    print("   margins dio_v-kappa_3 (min, median):", round(min(margins), 3), round(sorted(margins)[len(margins) // 2], 3))
    for r in sorted(found, key=lambda r: r[5] - r[4])[:6]:
        A, k, m, alpha, kap, dv, arg = r
        print(f"   A={A} k={k} m={m} alpha={alpha:.4f} kappa3={kap:.4f} dio_v={dv:.4f} at {arg}  z=2^{k}/3^{m}={2**k/3**m:.4f}")

if __name__ == "__main__":
    run_constant_weight()
