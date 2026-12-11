"""SCHOLAR T016: blockwise Jaeger join. Given a spanning tree T, K=G-T; the cycle space Z(K) is the direct sum over the
blocks (2-connected components) of K. Take R = sum over blocks of an independent uniform NONZERO element of Z(block).
Edge marginal in a block of cycle rank d: m = 2^{d-1}/(2^d-1) (1 for a cycle block, 2/3 for a theta, >=1/2 always),
and P[R hits delta(S) | T] = (1/2) * sum_{e in delta(S), e in block B of K} m_B   (|R cap delta(S)| in {0,2}).
qB(G) = max over tree laws of min over 4-cuts. Float LP. Brute-force check of the formula for n<=6.
"""
import sys, itertools
import numpy as np
sys.path.insert(0, '.')
from intuitionist_T00X_cycle_removal import edges_from_mult, connected, cuts, pstar, all_mult
from intuitionist_T011_cotree import cyc_basis, envelope
from scholar_T016_jaeger_join import lp

def blocks_from_basis(B):
    groups = []   # [mask, dim, basis list]
    for b in B:
        merged = [b, 1, [b]]; rest = []
        for g in groups:
            if g[0] & merged[0]:
                merged = [g[0] | merged[0], g[1] + merged[1], g[2] + merged[2]]
            else: rest.append(g)
        # merging may connect further groups
        changed = True
        while changed:
            changed = False; r2 = []
            for g in rest:
                if g[0] & merged[0]:
                    merged = [g[0] | merged[0], g[1] + merged[1], g[2] + merged[2]]; changed = True
                else: r2.append(g)
            rest = r2
        groups = rest + [merged]
    return groups

def analyse(n, E, verify=False):
    m = len(E); full = (1 << m) - 1
    C = cuts(n, E)
    if min(c[2] for c in C) < 4: return None
    tight = [c for c in C if c[2] == 4]
    rows = []; maxdev = 0.0; best_types = {}
    for comb in itertools.combinations(range(m), n - 1):
        T = sum(1 << k for k in comb)
        if not connected(n, E, T): continue
        K = full ^ T; B = cyc_basis(n, E, K); G = blocks_from_basis(B)
        row = []
        for (_, em, _) in tight:
            h = 0.5 * sum((2.0 ** (d - 1)) / (2.0 ** d - 1) * bin(mask & em).count('1') for (mask, d, _) in G)
            row.append(h)
        if verify:
            # exact law: product over blocks of uniform nonzero elements
            laws = [(0, 1.0)]
            for (mask, d, bl) in G:
                el = [0]
                for b in bl: el += [e ^ b for e in el]
                nz = [e for e in el if e]
                laws = [(R ^ e, p / len(nz)) for (R, p) in laws for e in nz]
            for i, (_, em, _) in enumerate(tight):
                hit = sum(p for (R, p) in laws if R & em)
                maxdev = max(maxdev, abs(hit - row[i]))
        rows.append(row)
    return lp(rows), len(rows), maxdev

if __name__ == '__main__':
    named = {}
    K5 = [[0 if i == j else 1 for j in range(5)] for i in range(5)]; named['K5'] = (5, K5)
    n, M = envelope(0); named['prism E_0'] = (n, M)
    if len(sys.argv) > 2:
        n, M = envelope(1); named['E_1 (n=9)'] = (n, M)
    for name, (n, M) in named.items():
        E = edges_from_mult(M); qB, nt, dev = analyse(n, E, verify=(n <= 6)); ps = pstar(n, E)[0]
        print(f"{name}: n={n} trees={nt}  qB={qB:.6f}  p*={ps:.6f}  2/3+2/(3n)={2/3+2/(3*n):.6f}  formula dev={dev:.1e}", flush=True)
    for n in range(3, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 7):
        out = []
        for M in all_mult(n):
            E = edges_from_mult(M); r = analyse(n, E, verify=(n <= 6))
            if r is None: continue
            out.append((r[0], pstar(n, E)[0], r[2]))
        print(f"n={n}: {len(out)} graphs; qB min={min(o[0] for o in out):.6f} max={max(o[0] for o in out):.6f}; #qB<2/3: {sum(1 for o in out if o[0] < 2/3-1e-9)}; "
              f"#qB=p*: {sum(1 for o in out if abs(o[0]-o[1])<1e-7)}; min p*={min(o[1] for o in out):.6f}; dev={max(o[2] for o in out):.1e}", flush=True)
        print("   (qB, p*) sorted:", sorted((round(o[0], 4), round(o[1], 4)) for o in out), flush=True)
