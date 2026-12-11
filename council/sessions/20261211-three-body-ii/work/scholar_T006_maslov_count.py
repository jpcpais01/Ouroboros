#!/usr/bin/env python3
"""SCHOLAR idea round. Tests of three claims for zero-angular-momentum (L=0) planar three-body orbits.

(A) Normal form:  S = Delta/sqrt(I)  satisfies  S'' = -w2 * S,
        w2 = Lam - U/I + 6*Kshape/I,   Kshape = K - Idot^2/(8 I),   Lam = sum (m_i+m_j)/r_ij^3.
    (Fujiwara-Fukuda-Kameyama-Ozaki-Yamada 2004 have S'' = -omega^2 S; this checks my closed form of omega^2.)
(B) Shape bound: F = Lam*I/U >= 2 on the whole shape sphere for equal masses (Chebyshev), and min F for other masses.
(C) Maslov count: on a periodic L=0 orbit, for EVERY real u the number of instants per period with
        det( V + u*Q ) = 0      (Q = relative positions 2x2, V = relative velocities 2x2)
    is the same number, = n_raw (u = infinity: syzygies; u = 0: velocity syzygies).
    Tested on the Li-Liao 2017 equal-mass catalogue (session I data), counting sign changes on a fine grid.
Also records the largest gap between consecutive syzygies in units |E|^{-3/2}  (claimed rigorous bound: 3*pi).
"""
import sys, csv, math, random, numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

def cross(a, b): return a[0]*b[1]-a[1]*b[0]

# ---------- (A) pointwise check with mpmath ----------
mp.mp.dps = 40
def state(rng):
    m = [mp.mpf(rng.uniform(0.2, 3)) for _ in range(3)]; M = sum(m)
    q = [[mp.mpf(rng.uniform(-2, 2)) for _ in range(2)] for _ in range(3)]
    v = [[mp.mpf(rng.uniform(-2, 2)) for _ in range(2)] for _ in range(3)]
    for z in (q, v):
        c = [sum(m[i]*z[i][k] for i in range(3))/M for k in range(2)]
        for i in range(3):
            for k in range(2): z[i][k] -= c[k]
    L = sum(m[i]*cross(q[i], v[i]) for i in range(3)); I = sum(m[i]*(q[i][0]**2+q[i][1]**2) for i in range(3))
    w = L/I
    for i in range(3): v[i] = [v[i][0]+w*q[i][1], v[i][1]-w*q[i][0]]
    return m, q, v
def acc(m, q):
    a = [[0, 0] for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i != j:
                d = [q[j][0]-q[i][0], q[j][1]-q[i][1]]; r3 = (d[0]**2+d[1]**2)**mp.mpf(1.5)
                a[i][0] += m[j]*d[0]/r3; a[i][1] += m[j]*d[1]/r3
    return a
def jerk_free_S2(m, q, v):
    """return S'' computed from Delta, Delta', Delta'', I, I', I'' and the claimed -w2*S"""
    a = acc(m, q); d = lambda z, i, j: [z[i][0]-z[j][0], z[i][1]-z[j][1]]
    D = cross(d(q, 1, 0), d(q, 2, 0)); D1 = cross(d(v, 1, 0), d(q, 2, 0))+cross(d(q, 1, 0), d(v, 2, 0))
    D2 = cross(d(a, 1, 0), d(q, 2, 0))+2*cross(d(v, 1, 0), d(v, 2, 0))+cross(d(q, 1, 0), d(a, 2, 0))
    I = sum(m[i]*(q[i][0]**2+q[i][1]**2) for i in range(3)); I1 = 2*sum(m[i]*(q[i][0]*v[i][0]+q[i][1]*v[i][1]) for i in range(3))
    K = sum(m[i]*(v[i][0]**2+v[i][1]**2) for i in range(3))/2
    r = {(i, j): mp.sqrt(sum(x*x for x in d(q, i, j))) for i in range(3) for j in range(i+1, 3)}
    U = sum(m[i]*m[j]/r[i, j] for (i, j) in r); Lam = sum((m[i]+m[j])/r[i, j]**3 for (i, j) in r)
    I2 = 4*K-2*U
    # S = D * I^(-1/2)
    S = D/mp.sqrt(I)
    S2 = D2*I**mp.mpf(-0.5) - D1*I1*I**mp.mpf(-1.5) + D*(mp.mpf(3)/4*I1**2*I**mp.mpf(-2.5) - I2*I**mp.mpf(-1.5)/2)
    Ksh = K - I1**2/(8*I)
    w2 = Lam - U/I + 6*Ksh/I
    return S2, -w2*S, w2, Lam, U, I
rng = random.Random(7); worst = 0; minratio = 10
for _ in range(200):
    m, q, v = state(rng); S2, rhs, w2, Lam, U, I = jerk_free_S2(m, q, v)
    worst = max(worst, abs(S2-rhs)/(1+abs(S2))); minratio = min(minratio, (Lam-U/I)/Lam)
print("(A) S'' = -(Lam - U/I + 6 Kshape/I) S : 200 random L=0 states, random masses, worst residual %s" % mp.nstr(worst, 3))
print("    min over samples of (Lam - U/I)/Lam = %s  (must be > 0)" % mp.nstr(minratio, 5))

# ---------- (B) min of F = Lam*I/U over the shape sphere ----------
def F(m, p):
    # triangle with vertices (0,0),(1,0),(p0,p1)
    q = np.array([[0, 0], [1, 0], [p[0], p[1]]], float); M = sum(m)
    c = (np.array(m)[:, None]*q).sum(0)/M; q = q-c
    I = sum(m[i]*q[i]@q[i] for i in range(3)); U = 0; Lam = 0
    for i in range(3):
        for j in range(i+1, 3):
            r = np.linalg.norm(q[i]-q[j]); U += m[i]*m[j]/r; Lam += (m[i]+m[j])/r**3
    return Lam*I/U
print("(B) min over shapes of F = Lam*I/U  (then  w2 >= (1-1/F0)*Lam):")
for m in ([1, 1, 1], [1, 1, 2], [1, 1, 0.5], [1, 2, 3], [1, 1, 0.01], [1, 1, 100], [1, 0.01, 0.0001]):
    best = min((minimize(lambda p: F(m, p), x0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12)).fun
                for x0 in ([0.5, 0.8], [0.5, 0.1], [2.0, 0.1], [-1.0, 0.1], [0.5, 3.0], [0.1, 0.1], [0.9, 0.1], [0.5, 0.01], [5, 0.01], [-4, 0.01])))
    print("    m = %-18s F0 = %.6f   (equilateral value %.6f)" % (m, best, F(m, [0.5, math.sqrt(3)/2])))

# ---------- (C) counts on the Li-Liao catalogue ----------
def rhs(t, y):
    q = y[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += d/(d@d)**1.5
    return np.concatenate([y[6:], a.ravel()])
def analyse(v1, v2, T, us, npts_per_unit=20000):
    y0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2], float)
    sol = solve_ivp(rhs, [0, T], y0, method='DOP853', rtol=1e-11, atol=1e-12, dense_output=True)
    n = int(max(20000, npts_per_unit*T)); t0 = np.linspace(0, T, n+1)
    # resample uniformly in the phase  phi = int sqrt(Lam + |V|^2/|Q|^2) dt  so that fast binary passages are resolved
    Y0 = sol.sol(t0); q0 = Y0[:6].T.reshape(-1, 3, 2); v0 = Y0[6:].T.reshape(-1, 3, 2)
    lam = sum(2.0/np.sum((q0[:, i]-q0[:, j])**2, axis=1)**1.5 for i, j in ((0, 1), (0, 2), (1, 2)))
    rate = np.sqrt(lam + sum(np.sum((v0[:, i]-v0[:, j])**2, axis=1)/np.sum((q0[:, i]-q0[:, j])**2, axis=1) for i, j in ((0, 1), (0, 2), (1, 2))))
    phi = np.concatenate([[0], np.cumsum(0.5*(rate[1:]+rate[:-1])*np.diff(t0))])
    nn = int(phi[-1]/0.0008)+1
    ts = np.interp((np.arange(nn)+0.37)*phi[-1]/nn, phi, t0)
    Y = sol.sol(ts); q = Y[:6].T.reshape(-1, 3, 2); v = Y[6:].T.reshape(-1, 3, 2)
    Q1, Q2 = q[:, 1]-q[:, 0], q[:, 2]-q[:, 0]; V1, V2 = v[:, 1]-v[:, 0], v[:, 2]-v[:, 0]
    det = lambda A1, A2: A1[:, 0]*A2[:, 1]-A1[:, 1]*A2[:, 0]
    counts = []
    for u in us:
        f = det(Q1, Q2) if u is None else det(V1+u*Q1, V2+u*Q2)
        g = np.concatenate([f, f[:1]])
        counts.append(int(np.sum(g[:-1]*g[1:] < 0)))
    f = det(Q1, Q2); idx = np.where(np.concatenate([f, f[:1]])[:-1]*np.concatenate([f, f[:1]])[1:] < 0)[0]
    tz = ts[idx]; gaps = np.diff(np.concatenate([tz, [tz[0]+T]])) if len(tz) else np.array([T])
    E = 0.5*(2*(v1*v1+v2*v2)+4*(v1*v1+v2*v2)) - (0.5+1+1)
    err = np.linalg.norm(sol.sol(T)-y0)
    return counts, gaps.max()*abs(E)**1.5, T*abs(E)**1.5, err
us = [None, 0.0, 0.3, -0.3, 1.0, -1.0, 3.0, -3.0]
rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
maxT = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
tested = agree = 0; bad = []; maxgap = 0; maxratio = 0; skipped = 0
for r in rows:
    T = float(r['T'])
    if T > maxT: skipped += 1; continue
    c, gap, Tstar, err = analyse(float(r['v1']), float(r['v2']), T, us)
    if err > 1e-5: skipped += 1; continue
    tested += 1; maxgap = max(maxgap, gap); maxratio = max(maxratio, Tstar/c[0])
    if gap > 3.0 or Tstar/c[0] > 1.5397: print('    note: %s %s gap=%.4f T*/n_raw=%.5f counts=%s' % (r['cls'], r['n'], gap, Tstar/c[0], c))
    if len(set(c)) == 1: agree += 1
    else: bad.append((r['cls'], r['n'], c, err))
print("(C) Li-Liao 2017 equal-mass orbits with T <= %g and closure < 1e-5: tested %d (skipped %d)" % (maxT, tested, skipped))
print("    u values:", us, " (None = syzygies, 0 = velocity syzygies)")
print("    all 8 counts equal on %d / %d orbits" % (agree, tested))
for b in bad[:20]: print("    MISMATCH", b)
print("    largest gap between consecutive syzygies, in units |E|^-1.5: %.4f   (claimed rigorous bound 3*pi = %.4f)" % (maxgap, 3*math.pi))
print("    largest T*/n_raw: %.5f" % maxratio)
