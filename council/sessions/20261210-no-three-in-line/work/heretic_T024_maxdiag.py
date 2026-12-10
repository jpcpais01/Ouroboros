"""HERETIC T024: lower bound for slice rank of ANY tensor satisfying Lemma H's (a),(b) in AG(2,p).
Sawin-Tao (2016 notes, Prop. 4, lower bound (5)): if T has support Gamma (nonzero coeffs) in product bases indexed by
totally ordered sets, then sr(T) >= min cover of the set Gamma' of maximal elements of Gamma.
Hence: if S subset of X and total orders <1,<2,<3 on S are such that no element of
   Gmax(S) = diag(S) u {(a,b,c) in S^3 distinct collinear}
strictly dominates a diagonal element (s,s,s) componentwise, then for EVERY T with (a),(b), the diagonal of S
consists of maximal elements of supp(T|S^3) (subset of Gmax, containing diag), each slice covers <=1 of them,
so sr(T) >= sr(T|S^3) >= |S|.  We SAT-search the largest such S.
Usage: python3 heretic_T024_maxdiag.py p K [geom]   geom = ag (AG(2,p)) or grid (n=p, integer grid)"""
import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

p = int(sys.argv[1]); K = int(sys.argv[2]); geom = sys.argv[3] if len(sys.argv) > 3 else 'ag'
pts = [(x, y) for x in range(p) for y in range(p)]
N = len(pts)
def coll(a, b, c):
    (x1, y1), (x2, y2), (x3, y3) = pts[a], pts[b], pts[c]
    d = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    return d % p == 0 if geom == 'ag' else d == 0
triples = [t for t in itertools.combinations(range(N), 3) if coll(*t)]
pool = IDPool()
ins = [pool.id(('in', i)) for i in range(N)]
def ge(k, x, s):   # literal "x >=_k s", x != s ; order var o(k,i,j) for i<j means i <_k j
    if x < s: return -pool.id(('o', k, x, s))      # x>=s  <=> not (x<s)
    return pool.id(('o', k, s, x))                  # x>=s  <=> s<x
cl = []
for k in range(3):   # transitivity
    for i, j, l in itertools.permutations(range(N), 3):
        # i<j and j<l => i<l
        def lt(a, b): return pool.id(('o', k, a, b)) if a < b else -pool.id(('o', k, b, a))
        cl.append([-lt(i, j), -lt(j, l), lt(i, l)])
for s, t in itertools.permutations(range(N), 2):   # diag (t,t,t) must not dominate (s,s,s)
    cl.append([-ins[s], -ins[t]] + [-ge(k, t, s) for k in range(3)])
for tri in triples:
    for (a, b, c) in itertools.permutations(tri):
        for s in range(N):
            lits = [-ins[s], -ins[a], -ins[b], -ins[c]]
            ok = True
            for k, x in enumerate((a, b, c)):
                if x != s: lits.append(-ge(k, x, s))
            cl.append(lits)
card = CardEnc.atleast(lits=ins, bound=K, vpool=pool, encoding=EncType.seqcounter)
t0 = time.time()
with Cadical153(bootstrap_with=cl + card.clauses) as sol:
    r = sol.solve()
    print(f"geom={geom} p={p} K={K} clauses={len(cl)} SAT={r} time={time.time()-t0:.1f}s")
    if r:
        m = set(l for l in sol.get_model() if l > 0)
        S = [i for i in range(N) if ins[i] in m]
        print("S =", [pts[i] for i in S])
        ranks = []
        for k in range(3):
            def key(i): return sum(1 for j in S if j != i and ((j < i and pool.id(('o', k, j, i)) in m) or (j > i and pool.id(('o', k, i, j)) not in m)))
            ranks.append({pts[i]: key(i) for i in S})
            print(f"order {k+1}:", sorted(S, key=key) and [pts[i] for i in sorted(S, key=key)])
        # independent verification
        Sset = set(S)
        def r(k, i): return ranks[k][pts[i]]
        bad = 0
        for s in S:
            for t in S:
                if t != s and all(r(k, t) >= r(k, s) for k in range(3)): bad += 1
            for tri in triples:
                if set(tri) <= Sset:
                    for (a, b, c) in itertools.permutations(tri):
                        if r(0, a) >= r(0, s) and r(1, b) >= r(1, s) and r(2, c) >= r(2, s): bad += 1
        lines_max = max((sum(1 for i in S if coll(i, *pq)) for pq in itertools.combinations(S, 2)), default=0)
        print("verify violations:", bad, "| max points of S on a line:", lines_max)
