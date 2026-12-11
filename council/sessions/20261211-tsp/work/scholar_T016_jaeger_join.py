"""SCHOLAR T016: the 'Jaeger join' = spanning tree T + R uniform on the NONZERO elements of the cycle space Z(G-T).
Lemma J: P[R hits delta(S) | T] = (1 - (t_S+beta_S)/4) / (1 - 2^{-dim Z(K)}),  K = G-T, dim Z(K) = c(K)+1.
If K is connected (G = T + T' + {e,f}, Nash-Williams--Tutte / Jaeger), this is (4 - t_S - beta_S)/3.
Computes  qJ(G)      = max over tree laws of min over 4-cuts of E[P_nz(hit)]           (all trees)
          qJconn(G)  = same, trees with connected cotree only (value (4/3)(1-2^-r))
and compares with q(G) (Intuitionist, unbiased), p*(G), 2/3 and the ceiling 2/3+2/(3n).
Float LP (HiGHS). Brute-force verification of Lemma J for n<=6.
"""
import sys, itertools
import numpy as np
from scipy.optimize import linprog
sys.path.insert(0, '.')
from intuitionist_T00X_cycle_removal import edges_from_mult, connected, cuts, pstar, all_mult
from intuitionist_T011_cotree import cyc_basis, gf2rank, envelope

def lp(rows):
    P = np.array(rows).T; k = P.shape[1]
    A = np.hstack([-P, np.ones((P.shape[0], 1))]); b = np.zeros(P.shape[0])
    Aeq = np.hstack([np.ones((1, k)), np.zeros((1, 1))])
    c = np.zeros(k + 1); c[-1] = -1
    res = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * k + [(None, None)], method='highs')
    return -res.fun

def analyse(n, E, verify=False):
    m = len(E); full = (1 << m) - 1
    C = cuts(n, E)
    if min(c[2] for c in C) < 4: return None
    tight = [c for c in C if c[2] == 4]
    rows_u, rows_nz, rows_conn = [], [], []; maxdev = 0.0
    for comb in itertools.combinations(range(m), n - 1):
        T = sum(1 << k for k in comb)
        if not connected(n, E, T): continue
        K = full ^ T; B = cyc_basis(n, E, K); d = len(B)
        nonbridge = 0
        for b in B: nonbridge |= b
        bridges = K & ~nonbridge
        ru, rn = [], []
        if verify:
            elems = [0]
            for b in B: elems += [e ^ b for e in elems]
            nz = [R for R in elems if R]
        for (_, em, _) in tight:
            t = bin(T & em).count('1'); beta = bin(bridges & em).count('1')
            r = gf2rank([b & em for b in B])
            u = 1 - 2.0 ** (-r)
            ru.append(u); rn.append(u / (1 - 2.0 ** (-d)))
            if verify:
                hit = sum(1 for R in nz if R & em) / len(nz)
                maxdev = max(maxdev, abs(hit - (1 - (t + beta) / 4) / (1 - 2.0 ** (-d))))
        rows_u.append(ru); rows_nz.append(rn)
        if d == 2: rows_conn.append(rn)
    return dict(q=lp(rows_u), qJ=lp(rows_nz), qJc=(lp(rows_conn) if rows_conn else float('nan')),
                ntrees=len(rows_u), nconn=len(rows_conn), dev=maxdev)

if __name__ == '__main__':
    named = {}
    K5 = [[0 if i == j else 1 for j in range(5)] for i in range(5)]; named['K5'] = (5, K5)
    n, M = envelope(0); named['prism E_0'] = (n, M)
    if len(sys.argv) > 2: 
        n, M = envelope(1); named['E_1 (n=9)'] = (n, M)
    for name, (n, M) in named.items():
        E = edges_from_mult(M); r = analyse(n, E, verify=(n <= 6)); ps = pstar(n, E)[0]
        print(f"{name}: n={n} trees={r['ntrees']} conn.cotree={r['nconn']}  q={r['q']:.6f}  qJ={r['qJ']:.6f}  qJconn={r['qJc']:.6f}  "
              f"ceiling 2/3+2/(3n)={2/3+2/(3*n):.6f}  p*={ps:.6f}  LemmaJ dev={r['dev']:.1e}", flush=True)
    for n in range(3, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 7):
        out = []
        for M in all_mult(n):
            E = edges_from_mult(M); r = analyse(n, E, verify=(n <= 6))
            if r is None: continue
            out.append((r['qJ'], r['qJc'], r['q'], pstar(n, E)[0], r['dev']))
        print(f"n={n}: {len(out)} graphs; ceiling {2/3+2/(3*n):.6f}; qJ min={min(o[0] for o in out):.6f} max={max(o[0] for o in out):.6f}; "
              f"qJconn min={min(o[1] for o in out):.6f} max={max(o[1] for o in out):.6f}; #qJconn<2/3: {sum(1 for o in out if not o[1] >= 2/3-1e-9)}; "
              f"#qJconn<ceiling: {sum(1 for o in out if not o[1] >= 2/3+2/(3*n)-1e-9)}; min p*={min(o[3] for o in out):.6f}; "
              f"#qJ=p*: {sum(1 for o in out if abs(o[0]-o[3])<1e-7)}; LemmaJ maxdev={max(o[4] for o in out):.1e}", flush=True)
        print("   (qJconn, qJ, p*) sorted:", sorted((round(o[1], 4), round(o[0], 4), round(o[3], 4)) for o in out), flush=True)
