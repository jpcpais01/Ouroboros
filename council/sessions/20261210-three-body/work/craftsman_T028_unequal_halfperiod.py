# CRAFTSMAN T028 (b-i): Architect T020 (B2a) on UNEQUAL masses (Li-Jing-Liao 2018, m1=m2=1, m3 in {0.5,...,10}).
# Dynamical side (tests step T2 on real orbits): integrate each orbit to T/2 (DOP853 1e-12) and look for a
# half-period symmetry X(T/2) = g X(0), g = (rho, pi), rho in O(2), pi in {id,(12)} (the only relabellings allowed
# by the masses).  rho is fixed by matching the separation vector; residual = |dq|+|dv|.  chi = det(rho)*sgn(pi).
# Word side: reduced cyclic syzygy sequence from the catalogue word (Convention P: a=13,A=31,b=23,B=32), its
# half-period symmetries s_{i+n/2}=pi(s_i), and the CF necklace (runs of the cutting word eps_i=(-1)^i delta_i).
# Prediction (Tier I, B2a): half-period symmetry with det(rho)=-1 (antiholomorphic; det h = det rho)  =>  odd primitive
# CF period.  det(rho)=+1: no parity constraint (B2b, B2c).  T2: dynamical symmetry type must equal the word symmetry type, with (-1)^{n/2}=chi.
# usage: python3 craftsman_T028_unequal_halfperiod.py   (about 10 min on 4 cores)
import csv, sys, numpy as np, collections
from scipy.integrate import solve_ivp
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from craftsman_T018_syzygy_times import make_rhs
W = __file__.rsplit('/', 1)[0]
CONV = {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]}
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]: st = st[1:-1]
    return st
def necklace(s):
    n = len(s); eps = [((1 if (s[(i+1) % n]-s[i]) % 3 == 1 else -1) * (1 if i % 2 == 0 else -1)) for i in range(n)]
    if all(e == eps[0] for e in eps): return None
    k = next(i for i in range(n) if eps[i] != eps[i-1])          # start at a change
    e = eps[k:] + eps[:k]; runs = []; c = 1
    for i in range(1, n):
        if e[i] == e[i-1]: c += 1
        else: runs.append(c); c = 1
    runs.append(c)
    return runs                           # a_j = run length of the cutting letter (T020 A1: n = sum a_j)
def prim_period(a):
    m = len(a)
    for p in range(1, m+1):
        if m % p == 0 and a[p:] + a[:p] == a: return p
def word_sym(s):
    n = len(s); m = n//2; out = []
    for name, pi in (('id', {1: 1, 2: 2, 3: 3}), ('(12)', {1: 2, 2: 1, 3: 3})):
        for r in range(n):          # any rotation
            if all(s[(i+m) % n] == pi[s[i]] for i in range(n)): out.append(name); break
    return out
def run(args):
    key, m3, vx, vy, T = args
    m = (1.0, 1.0, m3); y0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx/m3, -2*vy/m3])
    y = solve_ivp(make_rhs(m), (0, T/2), y0, method='DOP853', rtol=1e-12, atol=1e-12).y[:, -1]
    yF = solve_ivp(make_rhs(m), (T/2, T), y, method='DOP853', rtol=1e-12, atol=1e-12).y[:, -1]
    q0, v0 = y0[:6].reshape(3, 2), y0[6:].reshape(3, 2); q, v = y[:6].reshape(3, 2), y[6:].reshape(3, 2)
    best = []
    for pname, p in (('id', [0, 1, 2]), ('(12)', [1, 0, 2])):
        a = q0[p][1]-q0[p][0]; b = q[1]-q[0]         # want q = rho q0[p]
        for det in (1, -1):
            F = np.diag([1, det]); a2 = F @ a
            th = np.arctan2(b[1], b[0]) - np.arctan2(a2[1], a2[0]); Rm = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) @ F
            res = np.linalg.norm(q - (Rm @ q0[p].T).T) + np.linalg.norm(v - (Rm @ v0[p].T).T)
            best.append((res, pname, det))
    best.sort()
    return key, best[0], best[1][0], float(np.linalg.norm(yF - y0))
if __name__ == '__main__':
    R = list(csv.DictReader(open(W + '/data/liao2018_unequal_mass.csv')))
    jobs = [(f"{r['cls']}_{r['n']}_{r['m3']}", float(r['m3']), float(r['v1']), float(r['v2']), float(r['T'])) for r in R]
    with Pool(4) as P: dyn = dict((k, (b, b2, cl)) for k, b, b2, cl in P.map(run, jobs, chunksize=4))
    st = collections.Counter(); bad = []
    sumcheck = 0
    for r, j in zip(R, jobs):
        key = j[0]; (res, pname, det), res2, clos = dyn[key]
        w = r['word']; s = reduce_cyclic([x for ch in w for x in CONV[ch]]); n = len(s)
        a = necklace(s); pp = prim_period(a) if a else None
        if a and sum(a) != n: sumcheck += 1
        ws = word_sym(s)
        tol = max(1e-6, 50*clos)                            # symmetry accepted if residual << closure-scale
        has = res < max(1e-4, 20*clos) and res2 > 10*res
        chi = (det*(-1 if pname == '(12)' else 1)) if has else 0
        tag = (r['cls'][-1], 'dyn:'+(f"{pname},det{det:+d},chi{chi:+d}" if has else 'none'))
        st[tag] += 1
        if has:
            # T2: word must carry the same pi, with (-1)^{n/2} = chi
            okT2 = (pname in ws) and ((-1)**(n//2) == chi)
            okB2a = (det == +1) or (pp is not None and pp % 2 == 1)      # B2a: det h = det rho = -1 => odd period
            st[('T2 ok' if okT2 else 'T2 FAIL')] += 1
            if det == -1: st[('B2a (det rho=-1) odd period ok' if okB2a else 'B2a FAIL')] += 1
            if det == +1: st[('det rho=+1 (holomorphic): period parity', 'odd' if (pp or 0) % 2 else 'even')] += 1
            if not (okT2 and okB2a): bad.append((key, pname, det, chi, n, ws, pp, res, clos))
        else:
            st[('no dyn sym; word sym', tuple(ws), 'pp odd' if (pp or 0) % 2 else 'pp even')] += 1
    for k in sorted(st, key=str): print(k, st[k])
    print("sum(a_j) != n_s for", sumcheck, "orbits")
    print("failures:", len(bad))
    for b in bad[:30]: print("  ", b)
