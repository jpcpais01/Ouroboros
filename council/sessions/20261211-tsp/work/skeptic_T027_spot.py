"""SKEPTIC T027 spot audit.
A. rho_infinity of a few cores, independent of craftsman_T020_rhoinf.py: full enumeration of ALL tours with
   multiplicities in {0,1,2} (no dominance reduction), row of a 1-edge = mult + 2*[mult = 0], float HiGHS.
B. Heretic's ladder envelope (T025 Prop. E): min cut of x (subtour feasibility), connectivity of the 1/2-graph
   (=> no violated blossom by his Lemma D), for L = 1..6.
"""
import sys, time
from fractions import Fraction as Fr
import numpy as np
import networkx as nx
sys.path.insert(0, '.')
from skeptic_T020_audit import lp_min_t
from skeptic_T020_coreR import all_tours2


def rho_inf(n, half, one):
    edges = list(half) + list(one); h = len(half)
    T = np.array(all_tours2(n, edges), dtype=np.int64)
    A = T.T.astype(float)
    A[h:] = A[h:] + 2 * (A[h:] == 0)
    A = np.unique(A, axis=1)
    b = [0.5] * h + [1.0] * len(one)
    return lp_min_t(A, b), T.shape[0], A.shape[1]


def cyc(N, chords):
    return [(i, (i + 1) % N) for i in range(N)], chords


def partA(big):
    tests = [
        ("prism core C6+{03,14,25}... as two triangles", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)], [(0, 3), (1, 4), (2, 5)], Fr(4, 3)),
        ("C8 + 03,15,26,47 (Craftsman max N=8)", 8, *cyc(8, [(0, 3), (1, 5), (2, 6), (4, 7)]), Fr(6, 5)),
        ("C10 + 03,16,27,49,58 (Craftsman max N=10)", 10, *cyc(10, [(0, 3), (1, 6), (2, 7), (4, 9), (5, 8)]), Fr(5, 4)),
        ("Petersen core: C5 + pentagram, spokes = 1", 10,
         [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)], [(i, 5 + i) for i in range(5)], Fr(6, 5)),
        ("(5,3) core: C5 + triangle, chords 50,61,73,24", 8,
         [(i, (i + 1) % 5) for i in range(5)] + [(5, 6), (6, 7), (5, 7)], [(5, 0), (6, 1), (7, 3), (2, 4)], Fr(4, 3)),
    ]
    if big:
        tests.append(("C12 + 03,17,28,4-11,5-10,69 (Craftsman max N=12)", 12,
                      *cyc(12, [(0, 3), (1, 7), (2, 8), (4, 11), (5, 10), (6, 9)]), Fr(14, 11)))
    for name, n, half, one, want in tests:
        t0 = time.time()
        G = nx.MultiGraph()
        for (u, v) in half: G.add_edge(u, v)
        for (u, v) in one: G.add_edge(u, v); G.add_edge(u, v)
        mc = nx.stoer_wagner(nx.Graph([(u, v, {'weight': G.number_of_edges(u, v)}) for u, v in set(G.edges())]))[0]
        v, nt, nc = rho_inf(n, half, one)
        print(f"A  {name}: min cut of 2x = {mc}; {nt} tours, {nc} distinct columns; rho_inf = {v:.9f}  "
              f"claimed {want} = {float(want):.9f}  {'AGREE' if abs(v - float(want)) < 1e-7 else 'DISAGREE'}  ({time.time()-t0:.0f}s)", flush=True)


def ladder_env(L):
    """two triangles A_k, B_k (k=0,1,2); ladder k: rungs j=0..L-1 with ends (k,j,0),(k,j,1); rails between consecutive rungs;
    corner A_k joined to both ends of rung 0, corner B_k to both ends of rung L-1.  Returns weighted edge list (2x)."""
    E = []
    A = lambda k: ('A', k); B = lambda k: ('B', k)
    for X in (A, B):
        E += [(X(0), X(1), 1), (X(1), X(2), 1), (X(0), X(2), 1)]
    for k in range(3):
        for j in range(L):
            E.append(((k, j, 0), (k, j, 1), 2))
            if j + 1 < L:
                E += [((k, j, 0), (k, j + 1, 0), 1), ((k, j, 1), (k, j + 1, 1), 1)]
        E += [(A(k), (k, 0, 0), 1), (A(k), (k, 0, 1), 1), (B(k), (k, L - 1, 0), 1), (B(k), (k, L - 1, 1), 1)]
    return E


def partB():
    for L in range(1, 7):
        E = ladder_env(L)
        G = nx.Graph()
        for u, v, w in E:
            assert not G.has_edge(u, v)
            G.add_edge(u, v, weight=w)
        deg = {v: sum(d['weight'] for _, _, d in G.edges(v, data=True)) for v in G}
        Hh = nx.Graph([(u, v) for u, v, w in E if w == 1])
        mc = nx.stoer_wagner(G)[0]
        print(f"B  ladder envelope L={L}: n={G.number_of_nodes()}, all 2x-degrees 4: {set(deg.values()) == {4}}, "
              f"min cut of 2x = {mc} (subtour iff >= 4), 1/2-graph spanning and connected: "
              f"{Hh.number_of_nodes() == G.number_of_nodes() and nx.is_connected(Hh)}; "
              f"c.x = {3*(L-1)}, lower bound 4(L-1)-2 = {4*(L-1)-2}")


if __name__ == "__main__":
    partB()
    partA(len(sys.argv) > 1 and sys.argv[1] == 'big')
