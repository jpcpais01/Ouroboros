# VISIONARY T027: test Theorem U' (every cycle of the tight hierarchy has a singleton member => x in conv(Ham cycles))
# Generator: start from triangle (u,a,b) all 1; repeatedly split a singleton v into a tight pair {v1,v2}, x(v1v2)=1,
# distributing delta(v) so each gets weight 1. star=True keeps a singleton sibling in every node; star=False allows any split.
import random, itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def split(x, v, new):
    inc = [(e, c) for e, c in x.items() if v in e]
    def greedy():
        random.shuffle(inc); rem = Fr(1); g = {}
        for e, c in inc:
            t = min(c, rem); g[e] = t; rem -= t
        return g
    g1, g2 = greedy(), greedy()
    lam = random.choice([Fr(1, 3), Fr(1, 2), Fr(2, 5), Fr(1)])
    y = {e: c for e, c in x.items() if v not in e}
    for e, c in inc:
        w = e[0] if e[1] == v else e[1]
        c1 = lam * g1[e] + (1 - lam) * g2[e]
        if c1 > 0: y[tuple(sorted((v, w)))] = y.get(tuple(sorted((v, w))), 0) + c1
        if c - c1 > 0: y[tuple(sorted((new, w)))] = y.get(tuple(sorted((new, w))), 0) + c - c1
    y[tuple(sorted((v, new)))] = Fr(1)
    return y

def gen(n, star):
    x = {(0, 1): Fr(1), (0, 2): Fr(1), (1, 2): Fr(1)}
    # node bookkeeping: sib[v] = set of singleton members of v's cycle node (top node contains root 0)
    node = {1: 'top', 2: 'top'}; members = {'top': {0, 1, 2}}
    nxt = 3
    while nxt < n:
        cands = []
        for v in node:
            N = node[v]
            if not star or len(members[N] - {v}) >= 1: cands.append(v)
        v = random.choice(cands)
        x = split(x, v, nxt)
        N = node[v]; members[N].discard(v)
        M = ('n', nxt); members[M] = {v, nxt}; node[v] = M; node[nxt] = M
        nxt += 1
    return x

def subtour_ok(x, n):
    for v in range(n):
        if sum(c for e, c in x.items() if v in e) != 2: return False
    for r in range(2, n - 1):
        for S in itertools.combinations(range(1, n), r):
            S = set(S)
            if sum(c for e, c in x.items() if (e[0] in S) != (e[1] in S)) < 2: return False
    return True

def ham_cycles(x, n):
    adj = {v: set() for v in range(n)}
    for (a, b) in x: adj[a].add(b); adj[b].add(a)
    out = []
    def dfs(path, seen):
        if len(path) == n:
            if 0 in adj[path[-1]] and path[1] < path[-1]: out.append(list(path))
            return
        for w in adj[path[-1]]:
            if w not in seen:
                seen.add(w); path.append(w); dfs(path, seen); path.pop(); seen.discard(w)
    dfs([0], {0}); return out

def rho_ham(x, n):
    """min rho with rho*x >= convex comb of Ham cycles (inf if none); 1 iff x in hull (degree sums force equality)."""
    E = sorted(x); idx = {e: i for i, e in enumerate(E)}
    H = ham_cycles(x, n)
    if not H: return None, 0
    A = np.zeros((len(E), len(H) + 1))
    for j, h in enumerate(H):
        for i in range(n):
            A[idx[tuple(sorted((h[i], h[(i + 1) % n])))], j] = 1
    for e in E: A[idx[e], -1] = -float(x[e])
    c = np.zeros(len(H) + 1); c[-1] = 1
    Aeq = np.ones((1, len(H) + 1)); Aeq[0, -1] = 0
    r = linprog(c, A_ub=A, b_ub=np.zeros(len(E)), A_eq=Aeq, b_eq=[1], bounds=[(0, None)] * (len(H) + 1), method='highs')
    return (r.fun if r.status == 0 else None), len(H)

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    for star in (True, False):
        worst = 0; cnt = 0; bad = 0; dens = set()
        for trial in range(150):
            n = random.choice([6, 7, 8, 9])
            x = gen(n, star)
            assert subtour_ok(x, n)
            dens |= {c.denominator for c in x.values()}
            r, nh = rho_ham(x, n)
            cnt += 1
            if r is None or r > 1 + 1e-7: bad += 1
            if r is not None: worst = max(worst, r)
        print(f"star={star}: {cnt} points, denominators seen {sorted(dens)[:12]}, not in Ham hull: {bad}, max rho_Ham = {worst:.6f}")
