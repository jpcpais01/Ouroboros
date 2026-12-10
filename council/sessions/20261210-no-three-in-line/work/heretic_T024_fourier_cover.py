"""HERETIC T024: the INTUITIONIST's (T022) kill test, done exactly.
Translation-invariant T(x,y,z)=K(y-x,z-x) on AG(2,p) satisfying Lemma H:
  K(0,0)!=0 ; K(0,v)=0 (v!=0) ; K(u,0)=K(u,u)=0 (u!=0) ; K(u,v)=0 unless v in F_p u.
Fourier (over F_l, l prime = 1 mod p, so p-th roots of unity exist; Lemma H works over any field):
  T = sum_{xi,eta} Khat(xi,eta) chi_{-(xi+eta)}(x) chi_xi(y) chi_eta(z)   (up to a constant)
so sr(T) <= |A|+|B|+|C| whenever every (xi,eta) in supp Khat has -(xi+eta) in A or xi in B or eta in C.
feasible(A,B,C) <=> exists allowed K with K(0,0)!=0 and Khat = 0 on Z=complement of the cover.
Greedy random descent from the full cover (A=B=C=everything) to inclusion-minimal covers.
Usage: python3 heretic_T024_fourier_cover.py p restarts seed"""
import sys, random, itertools, time
import numpy as np
p = int(sys.argv[1]); R = int(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
random.seed(seed)
def isprime(m): return m > 1 and all(m % d for d in range(2, int(m**.5) + 1))
L = next(m for m in range(2**23 + 1 + (1 - 2**23 - 1) % 210, 2**24, 210) if isprime(m))   # l = 1 mod 210
w = next(pow(h, (L - 1) // p, L) for h in range(2, L) if pow(h, (L - 1) // p, L) != 1); assert w != 1 and pow(w, p, L) == 1
V = [(a, b) for a in range(p) for b in range(p)]; idx = {v: i for i, v in enumerate(V)}
Sigma = [((0, 0), (0, 0))]
for u in V:
    if u == (0, 0): continue
    for t in range(2, p):
        Sigma.append((u, ((t * u[0]) % p, (t * u[1]) % p)))
# rows: (xi,eta); entry w^{-(xi.u+eta.v)}
pw = np.array([pow(w, (-e) % p, L) for e in range(p)], dtype=np.int64)
rows = [(xi, eta) for xi in V for eta in V]
E = np.zeros((len(rows), len(Sigma)), dtype=np.int64)
for r, (xi, eta) in enumerate(rows):
    for c, (u, v) in enumerate(Sigma):
        E[r, c] = pw[(xi[0]*u[0] + xi[1]*u[1] + eta[0]*v[0] + eta[1]*v[1]) % p]
def neg(v): return ((-v[0]) % p, (-v[1]) % p)
rowkeys = [(idx[neg(((xi[0]+eta[0]) % p, (xi[1]+eta[1]) % p))], idx[xi], idx[eta]) for xi, eta in rows]

def nullspace(Mx):
    """basis (columns) of {x : Mx x = 0} mod L"""
    M = Mx.copy() % L; m, n = M.shape; piv = []; r = 0
    for c in range(n):
        if r >= m: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * pow(int(M[r, c]), L - 2, L)) % L
        f = M[:, c].copy(); f[r] = 0
        M = (M - (f[:, None] * M[r][None, :]) % L) % L
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    Nb = np.zeros((n, len(free)), dtype=np.int64)
    for j, fc in enumerate(free):
        Nb[fc, j] = 1
        for i, pc in enumerate(piv): Nb[pc, j] = (-M[i, fc]) % L
    return Nb

def descend(order):
    cover = [set(range(p*p)) for _ in range(3)]   # A,B,C as index sets
    Nb = np.eye(len(Sigma), dtype=np.int64)       # kernel basis, Z empty
    covered_rows = np.ones(len(rows), dtype=bool)
    for (k, e) in order:
        cover[k].discard(e)
        newrows = [r for r in range(len(rows)) if covered_rows[r] and not any(rowkeys[r][j] in cover[j] for j in range(3))]
        if newrows:
            P = (E[newrows] @ Nb) % L if Nb.shape[1] else None
            if Nb.shape[1] == 0: ok = False
            else:
                ker = nullspace(P); NbNew = (Nb @ ker) % L
                ok = NbNew.shape[1] > 0 and np.any(NbNew[0] % L)
            if not ok:
                cover[k].add(e); continue
            Nb = NbNew
            for r in newrows: covered_rows[r] = False
    return cover, Nb

best = None; t0 = time.time(); hist = {}
for it in range(R):
    elems = [(k, e) for k in range(3) for e in range(p*p)]
    random.shuffle(elems)
    cover, Nb = descend(elems)
    cost = sum(len(c) for c in cover); hist[cost] = hist.get(cost, 0) + 1
    if best is None or cost < best[0]:
        best = (cost, [sorted(V[i] for i in c) for c in cover], Nb)
print(f"p={p} l={L} restarts={R} time={time.time()-t0:.1f}s  2p={2*p}  arc max p+1={p+1}")
print("histogram of inclusion-minimal cover costs:", dict(sorted(hist.items())))
print("best cost", best[0], " |A|,|B|,|C| =", [len(c) for c in best[1]])
for name, c in zip("ABC", best[1]): print(f"  {name} =", c)
