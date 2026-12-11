"""ARCHITECT T009: two small checks for the synthesis turn.
(1) General-mass clock constants: true c(m)=min_shapes (Q-U/I)/U^3, the SCHOLAR form (1-1/F0)/B^2,
    and the SKEPTIC explicit lower bound.  Clock length = pi/sqrt(c) |E|^{-3/2}.
(2) Where the slack of T* <= 3 pi n_raw sits, on the figure-eight: per syzygy gap g,
    Sturm with min U, the Picone (sin^2-weighted) forms, and the exact Omega^2.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import solve_ivp

def shape_quantities(m, q):
    m = np.asarray(m, float); M = m.sum()
    q = q - (m[:, None] * q).sum(0) / M
    I = (m * (q**2).sum(1)).sum()
    U = 0.0; Q = 0.0
    for i in range(3):
        for j in range(i + 1, 3):
            r = np.linalg.norm(q[i] - q[j])
            U += m[i] * m[j] / r; Q += (m[i] + m[j]) / r**3
    return I, U, Q

def tri(p):  # shape parametrised by third vertex, side 12 = 1
    return np.array([[0.0, 0.0], [1.0, 0.0], [p[0], p[1]]])

def minimise(f, n=400, seed=0):
    rng = np.random.default_rng(seed); best = (np.inf, None)
    for _ in range(n):
        p0 = rng.normal(size=2) * 1.5 + np.array([0.5, 0.0])
        r = minimize(f, p0, method="Nelder-Mead", options={"xatol": 1e-11, "fatol": 1e-14, "maxiter": 4000})
        if r.fun < best[0]: best = (r.fun, r.x)
    return best

print("(1) clock constants, length = pi/sqrt(c) in units |E|^{-3/2}")
print("   masses                c_true      c_scholar   c_skeptic   len_true  len_scholar  len_skeptic")
for m in [(1, 1, 1), (1, 1, 0.5), (1, 0.37, 2.9), (1, 1, 0.01), (1, 2, 3)]:
    m = np.array(m, float); M = m.sum()
    def f_true(p):
        I, U, Q = shape_quantities(m, tri(p)); return (Q - U / I) / U**3
    def f_F(p):
        I, U, Q = shape_quantities(m, tri(p)); return Q * I / U
    c_true = minimise(f_true)[0]
    F0 = minimise(f_F, seed=1)[0]
    B = sum((m[i] * m[j])**1.5 / np.sqrt(m[i] + m[j]) for i in range(3) for j in range(i + 1, 3))
    c_sch = (1 - 1 / F0) / B**2
    ms = np.sort(m); mmin = ms[0]; mumin = ms[0] + ms[1]; wmax = ms[1] * ms[2]
    c_sk = mmin * mumin / (9 * (M + mmin) * wmax**3)
    L = lambda c: np.pi / np.sqrt(c)
    print(f"   {str(tuple(float(x) for x in m)):18s} {c_true:.6e} {c_sch:.6e} {c_sk:.6e}  {L(c_true):9.4f} {L(c_sch):9.4f} {L(c_sk):11.4f}   F0={F0:.6f}")

print()
print("(2) figure-eight (equal unit masses): slack budget of the clock, per syzygy gap")
m = np.ones(3)
x1 = np.array([0.97000436, -0.24308753]); v3 = np.array([-0.93240737, -0.86473146])
q0 = np.array([x1, -x1, [0, 0]]); v0 = np.array([-v3 / 2, -v3 / 2, v3])
def rhs(t, s):
    q = s[:6].reshape(3, 2); v = s[6:].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]; a[i] += m[j] * d / np.linalg.norm(d)**3
    return np.concatenate([v.ravel(), a.ravel()])
def obs(s):
    q = s[:6].reshape(3, 2); v = s[6:].reshape(3, 2)
    u = q[1] - q[0]; w = q[2] - q[0]
    D = u[0] * w[1] - u[1] * w[0]
    I, U, Q = shape_quantities(m, q)
    K = 0.5 * (m[:, None] * v**2).sum()
    Id = 2 * (m[:, None] * q * v).sum()
    Ksh = K - Id**2 / (8 * I)
    return D, I, U, Q, K, Ksh
T = 6.32591398
ev = lambda t, s: obs(s)[0]
sol = solve_ivp(rhs, [0, 1.2 * T], np.concatenate([q0.ravel(), v0.ravel()]), rtol=1e-12, atol=1e-13,
                dense_output=True, events=ev, method="DOP853")
D, I, U, Q, K, Ksh = obs(sol.y[:, 0]); E = K - U
tz = np.array(sorted(sol.t_events[0])); tz = tz[tz > 1e-9]
print(f"   E = {E:.8f}, T* = {T * abs(E)**1.5:.6f}, first syzygy times: {np.round(tz[:7], 6)}")
for k in range(2):
    a, b = tz[k], tz[k + 1]; g = b - a
    t = np.linspace(a, b, 20001)
    vals = np.array([obs(sol.sol(tt)) for tt in t])
    Uv = vals[:, 2]; Om2 = vals[:, 3] - vals[:, 2] / vals[:, 1] + 6 * vals[:, 5] / vals[:, 1]
    w = 2 * np.sin(np.pi * (t - a) / g)**2
    mean = lambda f: np.trapezoid(f, t) / g
    print(f"   gap {k}: g = {g:.6f}, g|E|^1.5 = {g * abs(E)**1.5:.4f}")
    print(f"      exact Picone   g^2 <Omega^2>_w / pi^2      = {g**2 * mean(Om2 * w) / np.pi**2:.4f}   (must be <= 1)")
    print(f"      equilateral    g^2 <U^3/9>_w / pi^2        = {g**2 * mean(Uv**3 / 9 * w) / np.pi**2:.4f}")
    print(f"      Jensen         g (<U>_w)^1.5 / (3 pi)      = {g * mean(Uv * w)**1.5 / (3 * np.pi):.4f}")
    print(f"      Sturm, min U   g (min U)^1.5 / (3 pi)      = {g * Uv.min()**1.5 / (3 * np.pi):.4f}")
    print(f"      energy only    g |E|^1.5 / (3 pi)          = {g * abs(E)**1.5 / (3 * np.pi):.4f}")
    print(f"      WKB            (1/pi) int_gap Omega dt     = {np.trapezoid(np.sqrt(Om2), t) / np.pi:.4f}   (1 = one syzygy per gap)")
    print(f"      <U>/|E| on gap = {mean(Uv) / abs(E):.4f}, min U/|E| = {Uv.min() / abs(E):.4f}, min Omega^2/(U^3/9) = {(Om2 / (Uv**3 / 9)).min():.3f}")
