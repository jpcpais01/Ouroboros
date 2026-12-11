"""CRAFTSMAN T027: direct test of parts (b), (c) of the tumbling law (HERETIC T025): "the relative periodic orbits near gamma_0 at energy E_0
are the zeros of rho(mu) x mu, rho(mu) = frakB mu + O(mu^2); under (H2) exactly three families".
For a momentum mu = eps * jhat (jhat on a grid of the unit sphere) solve the SLAVED problem
      R(-rho) Phi_tau(z) = z + sum_b c_b Y_b ,   J(z) = mu ,  H(z) = E_0 ,  centre of mass, 4 phase conditions,
for (z, tau, rho, c): the shape is closed, only the body momentum is allowed to move (Y_b = the tangents of the bordered system at gamma_0,
dJ(Y_b) = e_b).  c(mu) is the displacement of the momentum under the return map:  prediction  c = -(frakB mu) x mu + O(eps^3),
and the relative periodic orbits are exactly the zeros of c.   Output: max deviation of c/eps^2 from -(frakB j) x j over the grid, and
min |c|/eps^2 outside small caps around the six axis points (if this is > 0 there is no fourth family at this eps, to the grid's resolution)."""
import numpy as np, sys, os, json, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L, craftsman_T027_tumble as TT
def slaved(z0, T0, m, E0, Y, Bt, jhat, eps, h, itmax=20, tol=1e-11):
    mu = eps*jhat; z = z0+Y@mu; tau = T0; rho = Bt@mu; c = np.zeros(3); C = L.comrows(m)
    gauges = [L.field(z0, m)]+[L.gen(np.eye(3)[a])@z0 for a in range(3)]; gauges = [g/np.linalg.norm(g) for g in gauges]
    for it in range(itmax):
        ze, M, info = L.flow(z, m, tau, h); R = L.Rbig(-rho); Rz = R@ze
        F = [Rz-z-Y@c, C@z, [L.energy(z, m)-E0], L.angmom(z, m)-mu]+[[g@(z-z0)] for g in gauges]
        F = np.concatenate([np.atleast_1d(f) for f in F]); nF = np.linalg.norm(F)
        if nF < tol: return z, tau, rho, c, nF
        Jz = np.vstack([R@M-np.eye(18), C, L.gradE(z, m)[None]]+[L.gradJ(z, m, np.eye(3)[b])[None] for b in range(3)]+[g[None] for g in gauges])
        nr = Jz.shape[0]; Jt = np.zeros(nr); Jt[:18] = R@L.field(ze, m)
        Jr = np.zeros((nr, 3)); d = 1e-6
        for a in range(3):
            e = np.zeros(3); e[a] = d; Jr[:18, a] = (L.Rbig(-(rho+e))@ze-L.Rbig(-(rho-e))@ze)/(2*d)
        Jc = np.zeros((nr, 3)); Jc[:18] = -Y
        dx = np.linalg.lstsq(np.hstack([Jz, Jt[:, None], Jr, Jc]), -F, rcond=1e-13)[0]
        z = z+dx[:18]; tau += dx[18]; rho = rho+dx[19:22]; c = c+dx[22:25]
    return z, tau, rho, c, nF
def sphere_grid(n):
    k = np.arange(n)+0.5; phi = np.arccos(1-2*k/n); th = np.pi*(1+5**0.5)*k
    return np.stack([np.cos(th)*np.sin(phi), np.sin(th)*np.sin(phi), np.cos(phi)], 1)
def run(key, z0, T, m, eps_list=(5e-4, 2.5e-4), n=300, cap=0.25):
    z, tau, res, M0, h, sd, rmin, E0 = TT.base(z0, T, m); Bt, taus, Y, bres = L.tensor(z, m, M0); Bs = 0.5*(Bt+Bt.T); w, V = np.linalg.eigh(Bs)
    print(f"{key}: T*={tau*abs(E0)**1.5:.8f} closure {res:.0e}, b (not starred) = {np.round(w, 6)}, masses {m}")
    G = sphere_grid(n)
    for eps in eps_list:
        dev = []; cmin = np.inf; fails = 0; jmin = None; rhodev = []
        for j in G:
            zz, tt, rho, c, nF = slaved(z, tau, m, E0, Y, Bt, j, eps, h)
            if not nF < 1e-9: fails += 1; continue
            pred = -np.cross(Bs@j, j); dev.append(np.linalg.norm(c/eps**2-pred)); rhodev.append(np.linalg.norm(rho/eps-Bs@j))
            if max(abs(V.T@j)) < np.cos(cap) and np.linalg.norm(c)/eps**2 < cmin: cmin = np.linalg.norm(c)/eps**2; jmin = j
        predmin = min(np.linalg.norm(np.cross(Bs@j, j)) for j in G if max(abs(V.T@j)) < np.cos(cap))
        print(f"   eps={eps:.0e}: {len(dev)} of {n} grid points solved ({fails} failed); max |c/eps^2 + (Bj)xj| = {max(dev):.2e} (scale |(Bj)xj|max = {max(np.linalg.norm(np.cross(Bs@j, j)) for j in G):.3f});"
              f" max |rho/eps - Bj| = {max(rhodev):.2e};  min |c|/eps^2 outside the six caps of {cap} rad = {cmin:.4f} (leading-order value {predmin:.4f})", flush=True)
if __name__ == '__main__':
    rows = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2017_equal_mass.csv')))}
    un = {f"U{r['m3']}:{r['cls']}_{r['n']}": r for r in csv.DictReader(open(os.path.join(here, '../../20261210-three-body/work/data/liao2018_unequal_mass.csv')))}
    for key in sys.argv[1].split(','):
        if key in rows: r = rows[key]; run(key, L.euler_ic(float(r['v1']), float(r['v2'])), float(r['T']), np.ones(3))
        else: r = un[key]; m3 = float(r['m3']); run(key, L.euler_ic(float(r['v1']), float(r['v2']), m3), float(r['T']), np.array([1.0, 1.0, m3]))
