"""CRAFTSMAN T016: exact test of the SKEPTIC's Conjecture SK-2 (T013): the 7-state / R1 version of H(2/3).

G 4-regular 4-edge-connected, root r, L a maximal laminar family of 4-cut sides avoiding r (singletons and V-r included).
   p_L      = max over laws on valid R (R even, G-R connected)           of  min_{S in L} Pr[R meets delta(S)]
   p_L^{R1} = same, R restricted by R1: (G-R)[S] connected for every S in L   (singletons and the top set V-r exempt)
SK-2:  p_L^{R1} >= 2/3 for every G, every root, every rooted maximal laminar family.

Remark used for speed (proven: parity): if R meets delta(S) then |F cap delta(S)| = 2 and F[S] is connected automatically
(two components of F[S] would each need >= 2 boundary edges).  So R1 only constrains the R that MISS delta(S).

All valid R are enumerated (cycle space); laminar families: `reps` random greedy maximal families per root (deduplicated),
so the minimum over L is over a SAMPLE of families (all roots).  Every LP is certified exactly (rational primal+dual).
"""
import sys, time, random
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from craftsman_T011_core import valid_R, cut_table, certify_maxmin, envelope

U = np.uint64


class Inst:
    def __init__(self, n, E):
        self.n, self.E = n, E
        S, em, sz = cut_table(n, E)
        assert sz.min() >= 4
        self.S = [int(s) for s in S[sz == 4]]; self.em = em[sz == 4]
        self.R = valid_R(n, E)
        self.hit = (self.R[None, :] & self.em[:, None]) != 0                # cuts x R
        self.full = (1 << n) - 1
        self._conn = {}

    def ok_R1(self, c, A):
        """boolean over R: R hits cut c, or (G-R)[A] is connected  (A = one side of cut c)"""
        key = (c, A)
        if key in self._conn:
            return self._conn[key]
        miss = np.nonzero(~self.hit[c])[0]
        Rm = self.R[miss]
        inside = [(k, u, v) for k, (u, v) in enumerate(self.E) if (A >> u) & 1 and (A >> v) & 1]
        start = (A & -A).bit_length() - 1
        reach = np.full(len(Rm), 1 << start, dtype=np.int64)
        pres = {k: ((Rm >> U(k)) & U(1)) == 0 for k, _, _ in inside}
        while True:
            old = reach.copy()
            for k, u, v in inside:
                touch = pres[k] & ((((reach >> u) | (reach >> v)) & 1) == 1)
                reach[touch] |= (1 << u) | (1 << v)
            if np.array_equal(old, reach):
                break
        ok = self.hit[c].copy()
        ok[miss[reach == A]] = True
        self._conn[key] = ok
        return ok

    def families(self, r, reps, rng):
        sides = [(c, S if not (S >> r) & 1 else self.full ^ S) for c, S in enumerate(self.S)]
        single = [(c, A) for c, A in sides if A & (A - 1) == 0]
        top = [(c, A) for c, A in sides if A == self.full ^ (1 << r)]
        rest = [(c, A) for c, A in sides if A & (A - 1) and A != self.full ^ (1 << r)]
        out = {}
        for _ in range(reps):
            rng.shuffle(rest); L = []
            for c, A in rest:
                if all((A & B) in (0, A, B) for _, B in L):
                    L.append((c, A))
            out[frozenset(L)] = (single + top, sorted(L))
        return list(out.values())

    def value(self, base, L, R1):
        rows = [c for c, _ in base] + [c for c, _ in L]
        H = self.hit[rows]
        if R1:
            ok = np.ones(H.shape[1], dtype=bool)
            for c, A in L:
                ok &= self.ok_R1(c, A)
            H = H[:, ok]
        Hu = np.unique(H, axis=1)
        LB, UB, _, _ = certify_maxmin(Hu.astype(np.int64))
        return LB, UB


def run(name, n, E, reps, rng, quiet=False):
    I = Inst(n, E); t0 = time.time()
    w0 = None; w1 = None; nf = 0; exact = True; arg = None
    for r in range(n):
        for base, L in I.families(r, reps, rng):
            nf += 1
            a = I.value(base, L, False); b = I.value(base, L, True)
            exact &= (a[0] == a[1]) and (b[0] == b[1])
            if w0 is None or a[1] < w0:
                w0 = a[1]
            if w1 is None or b[1] < w1:
                w1 = b[1]; arg = (r, [bin(A)[2:].zfill(n)[::-1] for _, A in L])
    if not quiet:
        print(f"{name}: n={n}, 4-cuts {len(I.S)}, valid R {len(I.R)}, (root, L) pairs tested {nf}: "
              f"min p_L = {w0}, min p_L^R1 = {w1} = {float(w1):.5f} {'>= 2/3' if w1 >= Fr(2,3) else '<  2/3  !!! SK-2 FAILS'}"
              f"{'' if exact else '  (some LP not exactly certified)'}  [{time.time()-t0:.0f}s]", flush=True)
        if w1 < Fr(2, 3):
            print(f"      worst root {arg[0]}, non-trivial sets of L (vertex indicator strings): {arg[1]}", flush=True)
    return w0, w1, exact, arg


if __name__ == '__main__':
    mode = sys.argv[1]; rng = random.Random(2026)
    if mode == 'envelope':
        lo, hi, reps = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        for n in range(lo, hi + 1):
            for a in range(0, n):
                for b in range(a, n):
                    c = n - 6 - a - b
                    if c < b:
                        continue
                    nn, E = envelope(a, b, c)
                    run(f"E({a},{b},{c})", nn, E, reps, rng)
    elif mode == 'cv':
        from craftsman_T011_cv_hunt import matchings, canon, graph
        N, reps = int(sys.argv[2]), int(sys.argv[3])
        tlim = float(sys.argv[4]) if len(sys.argv) > 4 else 1e9
        classes = sorted(set(canon(p, N) for p in matchings(N)))
        if len(sys.argv) > 5:
            random.Random(int(sys.argv[5])).shuffle(classes)
        t0 = time.time(); hist = Counter(); hist0 = Counter(); n4 = 0; bad = []; worst = None
        for p in classes:
            if time.time() - t0 > tlim:
                break
            E = graph(p, N)
            try:
                w0, w1, exact, arg = run(str(p), N, E, reps, rng, quiet=True)
            except AssertionError:
                continue
            n4 += 1; hist[w1] += 1; hist0[w0] += 1
            if w1 < Fr(2, 3):
                bad.append((p, w0, w1, arg))
                print(f"   !!! SK-2 FAILS at {p}: min p_L^R1 = {w1} (p_L = {w0}); root {arg[0]}, L = {arg[1]}", flush=True)
            if worst is None or w1 < worst[0]:
                worst = (w1, p)
        print(f"CV class N={N}: {n4} four-edge-connected classes tested ({reps} random maximal laminar families per root) [{time.time()-t0:.0f}s]")
        print("   histogram of min p_L^R1: " + ", ".join(f"{k}: {v}" for k, v in sorted(hist.items())))
        print("   histogram of min p_L   : " + ", ".join(f"{k}: {v}" for k, v in sorted(hist0.items())))
        print(f"   min over class of p_L^R1 = {worst[0]} at {worst[1]};  instances below 2/3: {len(bad)}", flush=True)
