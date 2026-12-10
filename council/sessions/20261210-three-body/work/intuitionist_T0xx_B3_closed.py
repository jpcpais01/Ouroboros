# Closed geodesic of a class with TRIVIAL stabiliser (default s = 0101202102, CF digits 3,1,2,1,1,2), found by minimising the
# generating function W(z) = sum_i h(z_i, z_{i+1}) (h = hemisphere distance between equator points, computed by
# shooting).  Then test: (1) smooth junctions (grad W = 0), (2) Gauss-Bonnet per segment alpha+beta+A = pi with A the
# numerically integrated |K| over the cut-off triangle, (3) block identity sum_L A = sum_R A, (4) pi*n_s < l <= D*n_s.
import numpy as np, sys, time
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize
from matplotlib.path import Path
from intuitionist_T0xx_B3_pants import rhs, start, sph, Ut, N
D8 = 3.7607462604
s = tuple(int(c) for c in (sys.argv[1] if len(sys.argv) > 1 else '0101202102'))
n = len(s)
ARC = {0: (120., 240.), 1: (240., 360.), 2: (0., 120.)}
CLON = {0: 0., 1: 120., 2: 240.}
def zpt(psi): return sph(np.pi/2, np.radians(psi))
def east(psi): p = np.radians(psi); return np.array([-np.sin(p), np.cos(p), 0.])
def shoot(psi, hem, a, dense=False):
    d = np.cos(a)*east(psi) + np.sin(a)*hem*np.array([0, 0, 1.])
    ev = lambda t, y: y[2]; ev.terminal = True; ev.direction = -hem
    sol = solve_ivp(rhs, (0, 300), start(zpt(psi), d), method='DOP853', rtol=1e-11, atol=1e-12,
                    events=ev, dense_output=dense)
    y = sol.y_events[0][0]; lon = np.degrees(np.arctan2(y[1], y[0])) % 360
    return sol.t_events[0][0], lon, y, sol
cache = {}
def h(psi0, psi1, hem):
    target = (psi1 - psi0) % 360
    f = lambda a: (shoot(psi0, hem, a)[1] - psi0) % 360 - target
    key = (round(psi0, 3), round(psi1, 3), hem)
    lo, hi = 0.25, np.pi - 0.25
    while f(lo) > 0:
        lo *= 0.7
        if lo < 2e-3: raise ValueError('target too deep')
    while f(hi) < 0:
        hi = np.pi - 0.7*(np.pi - hi)
        if np.pi - hi < 2e-3: raise ValueError('target too deep')
    if key in cache:
        a0 = cache[key]; lo2, hi2 = max(lo, a0 - 0.05), min(hi, a0 + 0.05)
        if f(lo2) < 0 < f(hi2): lo, hi = lo2, hi2
    a = brentq(f, lo, hi, xtol=1e-13)
    cache[key] = a
    L, lon, y, _ = shoot(psi0, hem, a)
    return L, a, y
def W(psis, grad=True):
    tot = 0; g = np.zeros(n); data = []
    for i in range(n):
        hem = 1 if i % 2 == 0 else -1
        L, a, y = h(psis[i], psis[(i+1) % n], hem)
        tot += L
        z0 = zpt(psis[i]); v0 = start(z0, np.cos(a)*east(psis[i]) + np.sin(a)*hem*np.array([0, 0, 1.]))[3:]
        z1 = y[:3]; v1 = y[3:]
        g[i] += -(Ut(z0)/2)*(v0 @ east(psis[i]))*np.pi/180
        g[(i+1) % n] += (Ut(z1)/2)*(v1 @ east(psis[(i+1) % n]))*np.pi/180
        data.append((L, a, y))
    return tot, g, data
mid = np.array([np.mean(ARC[k]) for k in s])
to_psi = lambda u: mid + 60*np.tanh(u)
def Wu(u):
    p = to_psi(u)
    try: w, g, _ = W(p)
    except ValueError: return 1e3, np.zeros(n)
    return w, g*60/np.cosh(u)**2
# Newton iteration on grad W = 0 (finite-difference Hessian of the exact gradient), damped
t0 = time.time(); u = np.zeros(n)
import os
if os.path.exists(f'/tmp/b3/u_{"".join(map(str,s))}.npy'): u = np.load(f'/tmp/b3/u_{"".join(map(str,s))}.npy')
class R: pass
res = R(); res.success = False; res.message = 'Newton'
for it in range(25):
    w, g = Wu(u)
    print(f"  newton {it:2d}  W = {w:.12f}  |grad_u| = {np.abs(g).max():.2e}  t={time.time()-t0:.0f}s", flush=True)
    if np.abs(g).max() < 1e-9: res.success = True; break
    eps = 1e-5; Hs = np.zeros((n, n))
    for k in range(n):
        e = np.zeros(n); e[k] = eps
        Hs[:, k] = (Wu(u + e)[1] - Wu(u - e)[1])/(2*eps)
    Hs = (Hs + Hs.T)/2
    step = -np.linalg.solve(Hs + 1e-9*np.eye(n), g)
    lam = 1.0
    while Wu(u + lam*step)[0] > w + 1e-12 and lam > 1e-3: lam *= 0.5
    u = u + lam*step
res.x = u
np.save(f'/tmp/b3/u_{"".join(map(str,s))}.npy', u)
psi = to_psi(res.x); ell, g, data = W(psi)
print(f"class s = {''.join(map(str, s))}, n_s = {n}; minimiser found in {time.time()-t0:.0f}s, success={res.success} ({res.message})")
print(f"syzygy longitudes: {np.round(psi, 6)}")
print(f"|grad W| = {np.abs(g).max():.2e}   (closed geodesic <=> grad W = 0)")
print(f"length l = {ell:.10f};  pi*n_s = {np.pi*n:.6f};  D*n_s = {D8*n:.6f};  l/n_s = {ell/n:.6f}")
print("segment lengths:", np.round([d[0] for d in data], 6), " min =", min(d[0] for d in data), "> pi ?")
# angles: alpha_i at z_i between outgoing direction and the arc toward the cut-off vertex C_i;
#         beta_i at z_{i+1} between backward direction and the arc toward C_i.
def toward(psi_pt, clon):
    # unit tangent of the equator at psi_pt pointing (the short way along the arc) toward longitude clon
    dlon = (clon - psi_pt + 540) % 360 - 180
    return east(psi_pt) * np.sign(dlon)
def Kdens_vec(X):
    C = X @ N.T
    U = np.sum(1/(1-C), -1); LU = np.sum(2/(1-C)**2, -1)
    G = (N[None, :, :] - C[..., None]*X[:, None, :]) / ((1-C)**2)[..., None]
    gU = G.sum(-2)
    return 1 - 0.5*(LU/U - np.sum(gU*gU, -1)/U**2)
rows = []
for i in range(n):
    hem = 1 if i % 2 == 0 else -1
    a_, b_ = s[i], s[(i+1) % n]; c_ = 3 - a_ - b_; clon = CLON[c_]
    L, a, y = data[i]
    _, _, _, sol = shoot(psi[i], hem, a, dense=True)
    z0 = zpt(psi[i]); v0 = start(z0, np.cos(a)*east(psi[i]) + np.sin(a)*hem*np.array([0, 0, 1.]))[3:]
    v1 = y[3:]
    al = np.arccos(np.clip(v0 @ toward(psi[i], clon)/np.linalg.norm(v0), -1, 1))
    be = np.arccos(np.clip(-v1 @ toward(psi[(i+1) % n], clon)/np.linalg.norm(v1), -1, 1))
    # region Delta_i in the stereographic disk of hemisphere hem (projection from the opposite pole)
    ts = np.linspace(0, L, 700); P = sol.sol(ts)[:3].T
    proj = lambda X: (X[:, 0] + 1j*X[:, 1])/(1 + hem*X[:, 2])
    seg = proj(P)
    # equator from z_{i+1} through C_i to z_i (short way through clon), cut at 1e-4 rad from C_i
    def eqpath(p_from, p_to):
        d = (p_to - p_from + 540) % 360 - 180
        return np.radians(p_from + np.linspace(0, d, 400))
    l1 = eqpath(psi[(i+1) % n], clon); l2 = eqpath(clon, psi[i])
    ring = np.concatenate([seg, np.exp(1j*l1[:-1]), np.exp(1j*l2[1:])])
    path = Path(np.c_[ring.real, ring.imag])
    xr, yr = ring.real, ring.imag
    M = 1100
    X, Y = np.meshgrid(np.linspace(xr.min(), xr.max(), M), np.linspace(yr.min(), yr.max(), M))
    dA = (xr.max()-xr.min())/(M-1)*(yr.max()-yr.min())/(M-1)
    pts = np.c_[X.ravel(), Y.ravel()]
    inside = path.contains_points(pts) & (X.ravel()**2 + Y.ravel()**2 < 1)
    Z = pts[inside]; r2 = Z[:, 0]**2 + Z[:, 1]**2
    S3 = np.c_[2*Z[:, 0], 2*Z[:, 1], hem*(1 - r2)]/(1 + r2)[:, None]
    A = -np.sum(Kdens_vec(S3)*4/(1 + r2)**2)*dA
    rows.append((i, a_, b_, c_, L, al, be, A))
    side = None
print("\n i  arcs  vertex   length     alpha     beta      A(|K| area)  alpha+beta+A-pi")
for (i, a_, b_, c_, L, al, be, A) in rows:
    print(f"{i:2d}  {a_}->{b_}   C{c_}   {L:9.5f}  {al:8.5f}  {be:8.5f}   {A:9.5f}    {al+be+A-np.pi:+.2e}")
# junction relations: turn at z_{i+1}: alpha_{i+1} = pi - beta_i ; pass: alpha_{i+1} = beta_i
print("\njunctions:")
for i in range(n):
    j = (i+1) % n; turn = s[i] == s[(j+1) % n]
    lhs = rows[j][5]; rhs_ = (np.pi - rows[i][6]) if turn else rows[i][6]
    print(f"  at z_{j}: {'turn' if turn else 'pass'}   alpha_{j} - predicted = {lhs - rhs_:+.2e}")
# blocks: maximal runs of consecutive segments sharing the vertex; alternate L/R
blocks = []
for i in range(n):
    if i == 0 or rows[i][3] != rows[i-1][3]: blocks.append([i])
    else: blocks[-1].append(i)
if rows[0][3] == rows[-1][3] and len(blocks) > 1: blocks[0] = blocks.pop() + blocks[0]
BA = [sum(rows[i][7] for i in b) for b in blocks]
print("\nblocks (segments sharing a vertex):", blocks, " digits:", [len(b) for b in blocks])
print("block areas:", np.round(BA, 6))
print(f"sum over odd blocks = {sum(BA[0::2]):.6f},  sum over even blocks = {sum(BA[1::2]):.6f}   (identity: equal)")
print(f"total cut-off area {sum(BA):.6f} < pi * #passes = {np.pi*len(blocks):.6f}")
