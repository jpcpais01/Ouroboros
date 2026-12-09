#!/usr/bin/env python3
"""VISIONARY T021 survey part 2.
(1) binary k-uniform fixed points for k=6 (exhaustive) -- same test as survey.py.
(2) general automatic words: v = tau(u), u = sigma(u), sigma k-uniform on an A-letter alphabet (A=3,4),
    tau: A -> {0,1} non-constant; random sample.  Two numbers per word:
      dio_lift = max window ratio of u (windows of u rescale exactly under sigma^j and survive coding)
                 -> RIGOROUS lower bound for the asymptotic dio of v;
      dio_v    = max window ratio of v itself with s+P >= 24 (numerical estimate).
    alpha = frequency of ones of v (from the prefix).  For 3x+1 the word is excluded by Lemma R if
    dio_lift > max(1, alpha*log2 3) (rigorous, modulo sublinear discrepancy) and 'survives' if even
    dio_v <= kappa.
"""
import itertools, math, random, sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from visionary_T021_survey import dio, fixed_point, eventually_periodic

L3 = math.log2(3)

def part1(N=1500):
    k = 6
    words = list(itertools.product((0, 1), repeat=k))
    seen = set(); tot = killed = 0; worst = (9, None)
    for s0 in words:
        for s1 in words:
            for a in (0, 1):
                sig = {0: list(s0), 1: list(s1)}
                if sig[a][0] != a: continue
                v = fixed_point(sig, a, N)
                if v is None or eventually_periodic(v): continue
                key = tuple(v[:300])
                if key in seen: continue
                seen.add(key)
                m0, m1 = sum(s0), sum(s1)
                alpha = m0 / (k - (m1 - m0)) if k - (m1 - m0) != 0 else 1.0
                kap = max(1.0, alpha * L3)
                # cheap pre-test: a window with small s+P already beating kappa
                dv, arg = dio(v[:400])
                if dv <= kap + 1e-9:
                    dv, arg = dio(v)
                tot += 1
                if dv > kap + 1e-9: killed += 1
                if alpha > math.log(2) / math.log(3) and dv - kap < worst[0]:
                    worst = (dv - kap, ("".join(map(str, s0)), "".join(map(str, s1)), a, m1 - m0, round(alpha, 4), round(dv, 4), arg))
    print(f"(1) k=6 binary uniform fixed points: {tot} distinct aperiodic; killed by Lemma R for 3x+1: {killed};"
          f" min margin dio_N-kappa_3 over alpha>theta: {worst[0]:.4f} at {worst[1]}")

def part2(samples=1500, N=2400, seed=1):
    rng = random.Random(seed)
    res = []
    tries = 0
    while len(res) < samples and tries < 50 * samples:
        tries += 1
        A = rng.choice([3, 4]); k = rng.choice([2, 3, 4])
        sig = {e: [rng.randrange(A) for _ in range(k)] for e in range(A)}
        sig[0][0] = 0
        u = fixed_point(sig, 0, N)
        if u is None: continue
        tau = [rng.randrange(2) for _ in range(A)]
        if len(set(tau[e] for e in set(u[:N]))) < 2: continue
        v = [tau[e] for e in u]
        if eventually_periodic(v): continue
        alpha = sum(v[N // 2:]) / (N - N // 2)
        if alpha <= math.log(2) / math.log(3) + 0.01:   # only expanding words matter for 3x+1
            continue
        kap = alpha * L3
        dl, argl = dio(u[:600])
        dv, argv = dio(v, minlen=24)
        res.append((A, k, sig, tau, alpha, kap, dl, dv, argl, argv))
    n = len(res)
    rig = sum(1 for r in res if r[6] > r[5] + 0.02)
    num = sum(1 for r in res if r[7] > r[5] + 0.02)
    surv = [r for r in res if r[7] <= r[5] + 0.02]
    print(f"(2) random automatic words tau(sigma^inf(0)), A in {{3,4}}, k in {{2,3,4}}, alpha>theta+0.01: {n} words")
    print(f"    rigorously killed (dio_lift > kappa_3+0.02): {rig};  numerically killed (dio_v > kappa_3+0.02): {num};"
          f"  numerical survivors: {len(surv)}")
    for r in sorted(surv, key=lambda r: r[7] - r[5])[:8]:
        A, k, sig, tau, alpha, kap, dl, dv, argl, argv = r
        print(f"      survivor A={A} k={k} sigma={ {e: ''.join(map(str, w)) for e, w in sig.items()} } tau={tau}"
              f" alpha={alpha:.4f} kappa3={kap:.4f} dio_lift={dl:.4f} dio_v={dv:.4f} at {argv}")
    print("    margin distribution dio_v - kappa_3 (quantiles 0,.05,.25,.5):",
          [round(q, 3) for q in np.quantile([r[7] - r[5] for r in res], [0, .05, .25, .5])])

if __name__ == "__main__":
    part1()
    part2()
