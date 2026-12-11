"""CRAFTSMAN T011 (b): exhaustive counterexample hunt for H(p) and ECR(p) on the Carr-Vempala half-integral class
(Lemma CV1/2, Scholar T010):  G = C + 2M,  C a Hamiltonian cycle on N vertices (single edges, x=1/2),
M a perfect matching of chords (doubled, x=1), G 4-edge-connected.
Enumerates all perfect matchings of the N-cycle's vertex set without cycle-parallel chords, up to the dihedral
group of C, keeps the 4-edge-connected ones, and computes with exact certificates
   p*(G)             (cut form, all 4-cuts)                                    [always]
   rho_T lower bound (cut metric + exact Held-Karp; tests 'inside 2x loses nothing')  [if N <= HKMAX]
   min_e pE*(G,e)    (edge form with designated edge e, all e)                 [if N <= ECRMAX]
Usage: python3 craftsman_T011_cv_hunt.py N [ECRMAX] [HKMAX]
"""
import sys, time
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
from craftsman_T011_core import pstar, pedge, rhoT_lower, valid_R


def matchings(N):
    """perfect matchings of {0..N-1} with no pair at cyclic distance 1, as partner tuples"""
    out = []
    partner = [-1] * N

    def rec():
        try:
            i = partner.index(-1)
        except ValueError:
            out.append(tuple(partner)); return
        for j in range(i + 1, N):
            if partner[j] == -1 and (j - i) % N not in (1, N - 1):
                partner[i] = j; partner[j] = i
                rec()
                partner[i] = -1; partner[j] = -1
    rec()
    return out


def canon(p, N):
    best = None
    for refl in (0, 1):
        for r in range(N):
            # vertex i -> s(i) = (r + i) or (r - i) mod N
            q = [0] * N
            for i in range(N):
                si = (r - i) % N if refl else (r + i) % N
                sj = (r - p[i]) % N if refl else (r + p[i]) % N
                q[si] = sj
            q = tuple(q)
            if best is None or q < best:
                best = q
    return best


def graph(p, N):
    E = [(i, (i + 1) % N) if i + 1 < N else (0, N - 1) for i in range(N)]
    E = [(min(u, v), max(u, v)) for (u, v) in E]
    for i in range(N):
        if p[i] > i:
            E += [(i, p[i])] * 2
    return E


if __name__ == '__main__':
    N = int(sys.argv[1]); ECRMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10; HKMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    t0 = time.time()
    classes = sorted(set(canon(p, N) for p in matchings(N)))
    print(f"N={N}: {len(classes)} dihedral classes of chord matchings (no cycle-parallel chord)  [{time.time()-t0:.1f}s]", flush=True)
    hist = Counter(); n4 = 0; worst = None; notexact = 0; strict = []; ecr_hist = Counter(); ecr_fail = []; ecr_bracket = 0
    for idx, p in enumerate(classes):
        E = graph(p, N)
        r = pstar(N, E, want=True)
        if r is None:
            continue
        n4 += 1
        LB, UB, S, em, R, wc = r
        if LB != UB:
            notexact += 1
            print("   BRACKET", p, LB, UB, flush=True)
        hist[LB] += 1
        if worst is None or LB < worst[0]:
            worst = (LB, p, len(S))
        if N <= HKMAX:
            lo = rhoT_lower(N, E, S, em, wc)
            if lo != 2 - LB:
                strict.append((p, LB, lo))
        if N <= ECRMAX:
            # designated edges: every cycle edge, one copy of every chord
            des = list(range(N)) + list(range(N, len(E), 2))
            Rv = valid_R(N, E)
            mn = None
            for e in des:
                l, u = pedge(N, E, e, Rv)
                if l != u:
                    ecr_bracket += 1
                if mn is None or l < mn:
                    mn = l
                if l < Fr(1, 3):
                    ecr_fail.append((p, e, l, u))
            ecr_hist[mn] += 1
        if idx % 200 == 0:
            print(f"   .. {idx}/{len(classes)}  [{time.time()-t0:.0f}s]  current min p* = {worst[0] if worst else None}", flush=True)
    print(f"N={N}: {n4} classes are 4-edge-connected; all p* certified exactly: {notexact == 0}")
    print(f"   min p* = {worst[0]}  (2-p* = {2-worst[0]}), attained e.g. at partner tuple {worst[1]} with {worst[2]} 4-cuts")
    print("   histogram of p*:", ", ".join(f"{k}: {v}" for k, v in sorted(hist.items())))
    if N <= HKMAX:
        print(f"   rho_T test (cut metric of the removal dual + exact Held-Karp): {n4 - len(strict)} of {n4} have rho_T = 2 - p* certified;"
              f" {len(strict)} instances where this particular dual metric gives less: {strict[:5]}")
    if N <= ECRMAX:
        print(f"   ECR (designated edge, all edges): histogram of min_e pE*: " + ", ".join(f"{k}: {v}" for k, v in sorted(ecr_hist.items()))
              + f";  values < 1/3: {len(ecr_fail)} {ecr_fail[:5]};  uncertified LPs: {ecr_bracket}")
    print(f"   total time {time.time()-t0:.0f}s", flush=True)
