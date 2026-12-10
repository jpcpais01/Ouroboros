"""HERETIC T024: structured Fourier covers made of whole lines (and line+points), exact feasibility mod l.
Uses the same feasibility test as heretic_T024_fourier_cover.py (imported setup, no restarts)."""
import sys, itertools
sys.argv = [sys.argv[0], sys.argv[1], '0']
exec(open('heretic_T024_fourier_cover.py').read().split("best = None")[0])
def feasible(Aset, Bset, Cset, want_K=False):
    cov = [set(idx[v] for v in X) for X in (Aset, Bset, Cset)]
    Z = [r for r in range(len(rows)) if not any(rowkeys[r][j] in cov[j] for j in range(3))]
    if not Z: return True
    Nb = nullspace(E[Z] % L)
    ok = Nb.shape[1] > 0 and bool(np.any(Nb[0] % L))
    if want_K: return ok, Nb
    return ok
def line(d, c):   # {v : d.v = c}
    return [v for v in V if (d[0]*v[0] + d[1]*v[1]) % p == c]
dirs = [(1, k) for k in range(p)] + [(0, 1)]
res = {}
# all covers that are unions of lines from ONE parallel class (wlog by GL_2 symmetry? GL acts on (xi,eta) diagonally
# and A uses -(xi+eta): direction classes are permuted simultaneously, so one class d=(0,1) suffices)
d = (0, 1)
for na, nb, nc in itertools.product(range(4), repeat=3):
    if na + nb + nc > 3: continue
    found = None
    for OA in itertools.combinations(range(p), na):
        for OB in itertools.combinations(range(p), nb):
            for OC in itertools.combinations(range(p), nc):
                A = sum((line(d, c) for c in OA), []); B = sum((line(d, c) for c in OB), []); C = sum((line(d, c) for c in OC), [])
                if feasible(A, B, C): found = (OA, OB, OC); break
            if found: break
        if found: break
    print(f"p={p} one parallel class, #lines (A,B,C)=({na},{nb},{nc}) cost={p*(na+nb+nc)}: feasible={found is not None} {found if found else ''}", flush=True)
# two lines of DIFFERENT directions, any assignment to A,B,C, any offsets
d1, d2 = (0, 1), (1, 0)
anyf = False
for k1, k2 in itertools.product(range(3), repeat=2):
    for c1, c2 in itertools.product(range(p), repeat=2):
        cov = [[], [], []]; cov[k1] += line(d1, c1); cov[k2] += line(d2, c2)
        if feasible(*cov): anyf = True; print("two crossing lines feasible:", k1, k2, c1, c2)
print(f"p={p} two non-parallel lines (cost 2p-1 or 2p): any feasible = {anyf}")
