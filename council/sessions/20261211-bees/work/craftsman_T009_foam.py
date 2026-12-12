"""Periodic Voronoi foam model with two target-area classes (worker/drone comb seam).
Energy  E = sum_i [ 0.5*G*P_i + 0.5*K*(A_i-A0_i)^2 ]   (P_i = cell perimeter; each edge shared => 1/2 each)
Cells = Voronoi cells of N sites in a periodic box Lx x Ly; analytic gradient wrt sites.
Seam along y.  Orientation 'row': hex columns parallel to the seam (cell centres spaced a along seam).
"""
import numpy as np
from scipy.spatial import Delaunay
from scipy.optimize import minimize

SHIFTS = np.array([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)])  # index 4 == (0,0)

class Foam:
    def __init__(self, pos, A0, box, K=100.0, G=1.0):
        self.x = pos.copy(); self.A0 = A0.copy(); self.box = np.array(box, float)
        self.K = K; self.G = G; self.N = len(pos)

    def _tess(self, x):
        N = self.N
        P = np.concatenate([x + s * self.box for s in (SHIFTS[4:5].tolist() and [np.zeros(2)] + [np.array(t)*0 for t in []])]) if False else None
        pts = np.concatenate([x + np.array(s) * self.box for s in SHIFTS])  # block 4 is central
        # reorder so that central is block 0
        order = [4] + [k for k in range(9) if k != 4]
        pts = np.concatenate([x + SHIFTS[k] * self.box for k in order])
        tri = Delaunay(pts)
        return pts, tri

    def energy_grad(self, xflat, want_grad=True):
        x = xflat.reshape(-1, 2); N = self.N
        x = x % self.box
        pts, tri = self._tess(x)
        S = tri.simplices  # (T,3)
        p0, p1, p2 = pts[S[:, 0]], pts[S[:, 1]], pts[S[:, 2]]
        M = np.stack([2 * (p1 - p0), 2 * (p2 - p0)], axis=1)  # (T,2,2)
        b = np.stack([(p1**2).sum(1) - (p0**2).sum(1), (p2**2).sum(1) - (p0**2).sum(1)], axis=1)
        Minv = np.linalg.inv(M)
        v = np.einsum('tij,tj->ti', Minv, b)
        # Delaunay edges -> pairs of triangles
        T = len(S)
        edge_tri = {}
        e_i = []; e_j = []; e_a = []; e_b = []
        # build edges via neighbors: for triangle t, neighbor opposite vertex k shares edge (other two vertices)
        nb = tri.neighbors
        for k in range(3):
            tt = np.arange(T); nn = nb[:, k]
            ok = (nn >= 0) & (tt < nn)
            i = S[ok, (k + 1) % 3]; j = S[ok, (k + 2) % 3]
            e_i.append(i); e_j.append(j); e_a.append(tt[ok]); e_b.append(nn[ok])
        ei = np.concatenate(e_i); ej = np.concatenate(e_j); ea = np.concatenate(e_a); eb = np.concatenate(e_b)
        ci = ei < N; cj = ej < N
        keep = ci | cj
        ei, ej, ea, eb, ci, cj = ei[keep], ej[keep], ea[keep], eb[keep], ci[keep], cj[keep]
        va, vb = v[ea], v[eb]
        d = va - vb; L = np.sqrt((d**2).sum(1))
        wper = 0.5 * (ci.astype(float) + cj.astype(float)) * 0.5  # perimeter weight: edge in cells i and j each counts, times G/2
        # cell areas: contributions for owner i (if central) and j (if central)
        def tri_area(site, a, bb):
            u = a - site; w = bb - site
            return 0.5 * (u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0]), u, w
        ai, ui, wi = tri_area(pts[ei], va, vb)
        aj, uj, wj = tri_area(pts[ej], va, vb)
        si = np.sign(ai); sj = np.sign(aj)
        ai = np.abs(ai); aj = np.abs(aj)
        A = np.zeros(N)
        np.add.at(A, ei[ci], ai[ci]); np.add.at(A, ej[cj], aj[cj])
        perim = np.zeros(N)
        np.add.at(perim, ei[ci], L[ci]); np.add.at(perim, ej[cj], L[cj])
        E_per = self.G * 0.5 * perim.sum()
        E_area = 0.5 * self.K * ((A - self.A0)**2).sum()
        self.last = dict(A=A, perim=perim, tri=tri, pts=pts, v=v, E_per=E_per, E_area=E_area, S=S)
        E = E_per + E_area
        if not want_grad:
            return E
        # dE/dv, dE/dsite (explicit)
        dEdv = np.zeros((T, 2)); gx = np.zeros((len(pts), 2))
        unit = d / np.maximum(L, 1e-14)[:, None]
        wp = self.G * 0.5 * (ci.astype(float) + cj.astype(float)) * 0.5 * 2  # each central cell adds L; E=G/2*sum_cells perim
        # E_per = G/2 * sum_{central cells} perim => per edge coefficient G/2 * (ci + cj)
        coef = self.G * 0.5 * (ci.astype(float) + cj.astype(float))
        np.add.at(dEdv, ea, coef[:, None] * unit); np.add.at(dEdv, eb, -coef[:, None] * unit)
        for (site_idx, cmask, s, u, w, ) in ((ei, ci, si, ui, wi), (ej, cj, sj, uj, wj)):
            dA = self.K * (A - self.A0)
            f = dA[site_idx[cmask]] * s[cmask] * 0.5  # d(area)/d(cross)*...
            uu = u[cmask]; ww = w[cmask]
            du = np.stack([ww[:, 1], -ww[:, 0]], 1) * f[:, None]
            dw = np.stack([-uu[:, 1], uu[:, 0]], 1) * f[:, None]
            np.add.at(dEdv, ea[cmask], du); np.add.at(dEdv, eb[cmask], dw)
            np.add.at(gx, site_idx[cmask], -(du + dw))
        # chain rule through circumcentres: dv/dp_m = Minv @ rhs
        for m in range(3):
            pm = pts[S[:, m]]
            rhs = np.zeros((T, 2, 2))  # [t, row, direction]
            if m == 0:
                r = (v - pm)  # rhs_k = 2 e.(v-p0), both rows
                rhs[:, 0, :] = 2 * r; rhs[:, 1, :] = 2 * r
            else:
                r = (pm - v)
                rhs[:, m - 1, :] = 2 * r
            J = np.einsum('tij,tjd->tid', Minv, rhs)  # (T,2 comp,2 dir)
            g = np.einsum('ti,tid->td', dEdv, J)
            np.add.at(gx, S[:, m], g)
        gbase = gx[:N].copy()
        # image points: map back
        for blk in range(1, 9):
            gbase += gx[blk * N:(blk + 1) * N]
        return E, gbase.ravel()

    def fun(self, xflat):
        E, g = self.energy_grad(xflat)
        return E, g

    def relax(self, maxiter=5000, gtol=1e-7):
        res = minimize(lambda z: self.fun(z), self.x.ravel(), jac=True, method='L-BFGS-B',
                       options=dict(maxiter=maxiter, maxfun=maxiter * 2, gtol=gtol, ftol=1e-15, maxcor=30))
        self.x = (res.x.reshape(-1, 2)) % self.box
        self.energy_grad(self.x.ravel(), want_grad=False)
        return res

    def sides(self):
        """number of Voronoi neighbours per central cell (ignores zero-length edges)."""
        self.energy_grad(self.x.ravel(), want_grad=False)
        S = self.last['S']; N = self.N
        nbr = [set() for _ in range(N)]
        for tri in S:
            for a in range(3):
                for b in range(3):
                    if a != b and tri[a] < N:
                        nbr[tri[a]].add(int(tri[b]) % N if tri[b] < N else int(tri[b]) % N)
        # neighbours as periodic image identities (distinct images must stay distinct): count (idx, block)
        nb2 = [set() for _ in range(N)]
        for tri in S:
            for a in range(3):
                if tri[a] < N:
                    for b in range(3):
                        if a != b: nb2[tri[a]].add(int(tri[b]))
        n = np.array([len(s) for s in nb2]); adj = [sorted({q % N for q in s}) for s in nb2]
        return n, adj

def build_rows(a_w, a_d, n_w, n_d, ncol=8, jitter=0.0, seed=0, ratio_scale=None):
    """strips: worker (a=a_w, n_w cells per column) and drone (a=a_d, n_d per column); Ly = n_w*a_w = n_d*a_d."""
    Ly = n_w * a_w
    assert abs(Ly - n_d * a_d) < 1e-9
    pts = []; A0 = []; reg = []
    x0 = 0.0
    for (a, n, tag) in ((a_w, n_w, 0), (a_d, n_d, 1)):
        cs = np.sqrt(3) / 2 * a
        for c in range(ncol):
            for r in range(n):
                pts.append((x0 + (c + 0.5) * cs, (r + 0.5 * (c % 2)) * a + 0.25 * a * 0)); reg.append(tag)
                A0.append(np.sqrt(3) / 2 * a * a)
        x0 += ncol * cs
    pts = np.array(pts); 
    rng = np.random.default_rng(seed)
    pts = pts + jitter * rng.standard_normal(pts.shape)
    return pts, np.array(A0), (x0, Ly), np.array(reg)
