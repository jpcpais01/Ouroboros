# INTUITIONIST T017: minimal total degree of a nonzero function on [n]^6 (three points of [n]^2)
# supported on Sigma = {(p,q,r): det(q-p,r-p)=0} (all collinear triples incl. degenerate).
# Compares with the Alon-Furedi lower bound. Uses a discrete orthonormal polynomial basis
# on {0..n-1} per variable (degree filtration preserved), so the rank computation is well conditioned.
import numpy as np, itertools, sys

def orth_basis(n):
    # columns: orthonormal polys of degree 0..n-1 evaluated at 0..n-1 (Gram-Schmidt on monomials)
    x = np.arange(n, dtype=float)
    V = np.vander(x, n, increasing=True)
    Q, R = np.linalg.qr(V)
    return Q  # Q[:, j] has degree j (QR of increasing Vandermonde keeps filtration)

def run(n):
    B = orth_basis(n)
    pts = list(itertools.product(range(n), repeat=6))
    G = np.array(pts)
    x1,y1,x2,y2,x3,y3 = G.T
    det = (x2-x1)*(y3-y1) - (x3-x1)*(y2-y1)
    eq12=(x1==x2)&(y1==y2); eq23=(x2==x3)&(y2==y3); eq13=(x1==x3)&(y1==y3)
    diag = eq12 & eq23
    degen = (eq12|eq23|eq13) & ~diag
    off = (det != 0) | degen   # Sigma-prime: diagonal + distinct collinear only
    sig = (~off).sum()
    out = []
    alphas = np.array(list(itertools.product(range(n), repeat=6)))
    deg = alphas.sum(1)
    for d in range(0, 6*(n-1)+1):
        A = alphas[deg <= d]
        # evaluation matrix on off-Sigma points
        M = np.ones((off.sum(), len(A)))
        Goff = G[off]
        for k in range(6):
            M *= B[Goff[:, k]][:, A[:, k]]
        r = np.linalg.matrix_rank(M)
        ker = len(A) - r
        out.append((d, len(A), ker))
        if ker > 0:
            break
    # Alon-Furedi bound: smallest d with min prod y_i (sum y_i >= 6n-d, 1<=y_i<=n) <= |Sigma|
    def minprod(s):
        best = None
        for ys in itertools.product(range(1, n+1), repeat=6):
            if sum(ys) >= s:
                p = int(np.prod(ys)); best = p if best is None or p < best else best
        return best
    af = next(d for d in range(0, 6*n) if minprod(6*n-d) <= sig)
    print("   (d, #monomials, kernel dim) last rows:", out[-2:])
    return sig, out[-1][0], af

for n in map(int, sys.argv[1:]):
    sig, dmin, af = run(n)
    print(f"n={n}: |Sigma|={sig} of {n**6}; minimal degree of a nonzero Sigma-supported function = {dmin}; Alon-Furedi lower bound = {af}; 2n = {2*n}")
