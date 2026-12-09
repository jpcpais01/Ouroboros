#!/usr/bin/env python3
"""VISIONARY T021: which automatic / morphic parity words survive the single-repetition criterion
(Lemma R / H4: excluded iff dio(v) > kappa_d = max(1, alpha*log2 d)), and which of the survivors fall
in the Mahler class |delta| <= 1 (delta = |sigma(1)|_1 - |sigma(0)|_1).

dio_N(v) = max over windows v[s, s+P+n) of period P inside the prefix of length N of (s+P+n)/(s+P).
For a fixed point of a k-UNIFORM morphism every window rescales exactly under sigma^j (positions,
periods and overhangs all multiply by k^j), so dio_N(v) > kappa  ==>  Lemma R fires (rigorous lower bound).
A word with dio_N <= kappa is only a numerical 'survivor candidate'.
"""
import itertools, math, sys
import numpy as np

def fixed_point(sig, a, n):
    w = [a]
    while len(w) < n:
        w2 = [c for e in w for c in sig[e]]
        if len(w2) == len(w):
            return None
        w = w2
    return w[:n]

def dio(v, minlen=1, maxsp=None):
    v = np.asarray(v, dtype=np.int8)
    N = len(v)
    best, arg = 1.0, None
    maxsp = maxsp or N // 2
    idx = np.arange(N)
    for P in range(1, N // 2):
        eq = (v[P:] == v[:-P])
        M = len(eq)
        # next False at or after s
        nf = np.where(~eq, np.arange(M), M)
        nf = np.minimum.accumulate(nf[::-1])[::-1]
        run = nf - np.arange(M)              # overhang n for window starting at s with period P
        s = np.arange(M)
        sp = s + P
        ok = (sp >= minlen) & (sp <= maxsp)
        if not ok.any():
            continue
        r = (sp + run)[ok] / sp[ok]
        j = int(np.argmax(r))
        if r[j] > best:
            ss = int(s[ok][j]); best, arg = float(r[j]), (ss, P, int(run[ok][j]))
    return best, arg

def eventually_periodic(v):
    h = v[len(v) // 2:]
    for p in range(1, len(h) // 4):
        if h[p:] == h[:-p]:
            return True
    return False

def disc(v, alpha, lens=(64, 256, 1024)):
    c = np.concatenate([[0], np.cumsum(v)])
    out = []
    for L in lens:
        if L >= len(v): break
        d = c[L:] - c[:-L] - alpha * L
        out.append(round(float(np.max(np.abs(d))), 2))
    return out

L3 = math.log2(3)

def survey_uniform(kmax=5, N=3000):
    rows = []
    for k in range(2, kmax + 1):
        words = list(itertools.product((0, 1), repeat=k))
        seen = set()
        for s0 in words:
            for s1 in words:
                for a in (0, 1):
                    sig = {0: list(s0), 1: list(s1)}
                    if sig[a][0] != a:
                        continue
                    v = fixed_point(sig, a, N)
                    if v is None or eventually_periodic(v):
                        continue
                    key = tuple(v[:200])
                    if key in seen:
                        continue
                    seen.add(key)
                    m0, m1 = sum(s0), sum(s1)
                    # frequency of ones: PF eigenvector of [[k-m0, k-m1],[m0, m1]]
                    alpha = sum(v) / len(v)
                    if k - m1 + m0 != 0:
                        alpha = m0 / (k - (m1 - m0))
                    rows.append((k, s0, s1, a, m1 - m0, alpha, v))
    return rows

def tribonacci_codings(N=4000):
    sig = {0: [0, 1], 1: [0, 2], 2: [0]}
    w = [0]
    while len(w) < N:
        w = [c for e in w for c in sig[e]]
    w = w[:N]
    out = []
    for ones in [(0, 1), (0, 2), (1, 2), (0,), (1,), (2,)]:
        v = [1 if c in ones else 0 for c in w]
        out.append(("Tribonacci ones=" + "".join("abc"[i] for i in ones), v))
    return out

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rows = survey_uniform(5, N)
    print(f"binary k-uniform fixed points, k=2..5, aperiodic, distinct: {len(rows)}   (prefix N={N})")
    stats = {}
    for d in (3, 5, 7, 9, 11):
        stats[d] = dict(total=0, killedR=0, surv=0, surv_mahler=0, surv_hard=0, ex=[])
    allrows = []
    for k, s0, s1, a, delta, alpha, v in rows:
        dv, arg = dio(v)
        allrows.append((k, s0, s1, a, delta, alpha, dv, arg, v))
        for d in stats:
            kap = max(1.0, alpha * math.log2(d))
            st = stats[d]; st['total'] += 1
            if dv > kap + 1e-9:
                st['killedR'] += 1
            else:
                st['surv'] += 1
                if abs(delta) <= 1:
                    st['surv_mahler'] += 1
                else:
                    st['surv_hard'] += 1
                    if len(st['ex']) < 6:
                        st['ex'].append(("".join(map(str, s0)), "".join(map(str, s1)), a, delta, round(alpha, 4), round(dv, 4), round(kap, 4)))
    print(" d | total | killed by Lemma R (dio_N>kappa) | survivors | of which |delta|<=1 (Mahler class) | |delta|>=2 (residual)")
    for d, st in stats.items():
        print(f"{d:2d} | {st['total']:5d} | {st['killedR']:5d} | {st['surv']:5d} | {st['surv_mahler']:5d} | {st['surv_hard']:5d}")
        for e in st['ex']:
            print("      residual example sigma(0),sigma(1),start,delta,alpha,dio_N,kappa:", e)
    # minimum dio among words of density >= theta (the only ones that matter for 3x+1)
    th = math.log(2) / math.log(3)
    dense = [r for r in allrows if r[5] > th]
    print(f"\n3x+1: words with alpha > log_3 2 = {th:.4f}: {len(dense)}; min over them of dio_N - kappa_3 =",
          round(min(r[6] - r[5] * L3 for r in dense), 4))
    worst = sorted(dense, key=lambda r: r[6] - r[5] * L3)[:5]
    for r in worst:
        print("   sigma=(%s,%s) start=%d delta=%d alpha=%.4f kappa3=%.4f dio_N=%.4f window(s,P,n)=%s" %
              ("".join(map(str, r[1])), "".join(map(str, r[2])), r[3], r[4], r[5], r[5] * L3, r[6], r[7]))
    # classical words
    print("\nclassical words (dio_N over all windows; for non-uniform morphic words only windows with s+P>=20 are used):")
    tm = fixed_point({0: [0, 1], 1: [1, 0]}, 0, N)
    pd = fixed_point({0: [0, 1], 1: [0, 0]}, 0, N)
    named = [("Thue-Morse", tm, 0.5, 1), ("Thue-Morse complement", [1 - c for c in tm], 0.5, 1),
             ("period-doubling", pd, 1 / 3, 1), ("period-doubling complement", [1 - c for c in pd], 2 / 3, 1)]
    for name, v in tribonacci_codings(N):
        named.append((name, v, sum(v) / len(v), 20))
    for name, v, alpha, ml in named:
        dv, arg = dio(v, minlen=ml)
        ks = {d: max(1.0, alpha * math.log2(d)) for d in (3, 5, 7, 9, 11, 13, 17)}
        fires = [d for d in ks if dv > ks[d]]
        fails = [d for d in ks if dv <= ks[d]]
        print(f"  {name:28s} alpha={alpha:.4f} disc(64,256,1024)={disc(v, alpha)} dio_N={dv:.4f} at (s,P,n)={arg}"
              f"  Lemma R fires for d in {fires}; fails for d in {fails}")
