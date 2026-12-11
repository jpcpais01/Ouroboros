"""CRAFTSMAN T002 (idea round): numerical test of the 'first law' for families of
relative periodic orbits of the planar Newtonian three-body problem (G=1):

    d ln T* = (L*/(2 T*)) dphi + sum_k s_k d ln m_k ,
    T* = T|E|^{3/2},  L* = L|E|^{1/2},  x(T) = Rot(phi) x(0),
    s_k = <K_k + U_k> / (2|E|),  K_k = m_k|v_k|^2/2,  U_k = sum_{j!=k} m_j m_k / r_jk.

Test (a): the figure-eight continued in m3 (m1=m2=1), phi=0, L=0:  dlnT*/dln m3 = s_3 (=5/6 at m3=1).
Test (b): the figure-eight continued in phi (rotating eights, equal masses):  dT*/dphi = L*/2.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

RT, AT = 1e-13, 1e-13

def rhs(t, y, m):
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2)
    a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = x[j] - x[i]
                a[i] += m[j] * d / np.dot(d, d) ** 1.5
    # extra quadratures: int K_k dt, int U_k dt  (k=0,1,2)
    K = 0.5 * m * np.sum(v * v, axis=1)
    r = lambda i, j: np.linalg.norm(x[i] - x[j])
    U01, U02, U12 = m[0]*m[1]/r(0,1), m[0]*m[2]/r(0,2), m[1]*m[2]/r(1,2)
    Uk = np.array([U01 + U02, U01 + U12, U02 + U12])
    return np.concatenate([v.ravel(), a.ravel(), K, Uk])

def flow(y0, T, m):
    s = solve_ivp(rhs, (0, T), np.concatenate([y0, np.zeros(6)]), args=(m,), method='DOP853', rtol=RT, atol=AT)
    return s.y[:, -1]

def energy_L(y, m):
    x = y[:6].reshape(3, 2); v = y[6:12].reshape(3, 2)
    K = 0.5 * np.sum(m * np.sum(v * v, axis=1))
    U = sum(m[i]*m[j]/np.linalg.norm(x[i]-x[j]) for i in range(3) for j in range(i+1, 3))
    L = np.sum(m * (x[:, 0]*v[:, 1] - x[:, 1]*v[:, 0]))
    return K - U, L

def rot(phi):
    c, s = np.cos(phi), np.sin(phi); return np.array([[c, -s], [s, c]])

# ---------------- (a) mass family of the eight ----------------
def y0_mass(p, q, mu):
    v3 = np.array([p, q]); v1 = -mu * v3 / 2
    return np.concatenate([[1, 0, -1, 0, 0, 0], v1, v1, v3])

def solve_mass(mu, guess):
    m = np.array([1.0, 1.0, mu])
    def res(u):
        p, q, T = u
        y0 = y0_mass(p, q, mu); yT = flow(y0, T, m)
        return (yT[:12] - y0)
    sol = least_squares(res, guess, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    p, q, T = sol.x
    y0 = y0_mass(p, q, mu); yT = flow(y0, T, m)
    E, L = energy_L(y0, m)
    Kk, Uk = yT[12:15] / T, yT[15:18] / T
    shares = (Kk + Uk) / (2 * abs(E))
    return sol.x, T * abs(E) ** 1.5, shares, np.linalg.norm(yT[:12] - y0), L, (2*Kk.sum() - Uk.sum()/2*1.0)

# Simo's eight, rotated so that x1=(1,0) (|x1|=1 to 8 digits)
x1 = np.array([0.97000436, -0.24308753]); v3 = np.array([-0.93240737, -0.86473146])
th = np.arctan2(x1[1], x1[0]); R = rot(-th); v3r = R @ v3 / 1.0
g0 = np.array([v3r[0], v3r[1], 6.32591398])
print("== (a) eight continued in m3 (m1=m2=1): d ln T*/d ln m3 vs share s_3 ==")
tab = {}
g = g0.copy()
for mu in [1.0, 1.0005, 0.9995, 1.0, 1.02, 1.0205, 1.0195, 1.05, 1.0505, 1.0495]:
    g, Ts, sh, clo, L, vir = solve_mass(mu, g)
    tab[mu] = (Ts, sh, clo)
    print(f"m3={mu:.4f}  T*={Ts:.12f}  shares={sh[0]:.9f},{sh[1]:.9f},{sh[2]:.9f}  sum={sh.sum():.9f}  closure={clo:.1e}  L={L:.1e}  T={g[2]:.9f}")
for mu, h in [(1.0, 0.0005), (1.02, 0.0005), (1.05, 0.0005)]:
    fd = (np.log(tab[mu+h][0]) - np.log(tab[mu-h][0])) / (np.log(mu+h) - np.log(mu-h))
    print(f"m3={mu}: finite-diff dlnT*/dlnm3 = {fd:.9f}   share s_3 = {tab[mu][1][2]:.9f}   diff = {fd - tab[mu][1][2]:+.2e}")
print("prediction at m3=1 (choreography): 5/6 =", 5/6)

# ---------------- (b) rotating eights ----------------
m1 = np.ones(3)
def full(z):
    xa, xb, va, vb = z[0:2], z[2:4], z[4:6], z[6:8]
    return np.concatenate([xa, xb, -xa - xb, va, vb, -va - vb])

def solve_rot(phi, guess):
    Rm = rot(-phi)
    def res(u):
        z, T = u[:8], u[8]
        y0 = full(z); yT = flow(y0, T, m1)
        xT = (Rm @ yT[:6].reshape(3, 2).T).T.ravel(); vT = (Rm @ yT[6:12].reshape(3, 2).T).T.ravel()
        clo = np.concatenate([xT[:4] - y0[:4], vT[:4] - y0[6:10]])
        x = y0[:6].reshape(3, 2)
        d1, d2 = x[0] - x[2], x[1] - x[2]
        gauge = [d1[0]*d2[1] - d1[1]*d2[0], (x[0] - x[1])[1], np.linalg.norm(x[0] - x[1]) - 2.0]
        return np.concatenate([clo, gauge])
    sol = least_squares(res, guess, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    z, T = sol.x[:8], sol.x[8]
    E, L = energy_L(full(z), m1)
    return sol.x, T * abs(E) ** 1.5, L * abs(E) ** 0.5, np.linalg.norm(sol.fun)

y8 = y0_mass(g0[0], g0[1], 1.0)
gr = np.concatenate([y8[0:4], y8[6:10], [g0[2]]])
print("\n== (b) rotating eights (equal masses): dT*/dphi vs L*/2 ==")
rows = []
phis = [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10]
for phi in phis:
    gr, Ts, Ls, rn = solve_rot(phi, gr)
    rows.append((phi, Ts, Ls))
    print(f"phi={phi:.3f}  T*={Ts:.12f}  L*={Ls:+.10f}  |res|={rn:.1e}")
for i in range(1, len(rows) - 1):
    fd = (rows[i+1][1] - rows[i-1][1]) / (rows[i+1][0] - rows[i-1][0])
    print(f"phi={rows[i][0]:.3f}: finite-diff dT*/dphi = {fd:+.9f}   L*/2 = {rows[i][2]/2:+.9f}   ratio = {fd/(rows[i][2]/2):.6f}")
# trapezoid check of the integrated law T*(phi)-T*(0) = (1/2) int L* dphi
ph = np.array([r[0] for r in rows]); Tt = np.array([r[1] for r in rows]); Lt = np.array([r[2] for r in rows])
from scipy.integrate import simpson
print("integrated: T*(0.1)-T*(0) =", Tt[-1] - Tt[0], "   (1/2) Simpson int L* dphi =", 0.5 * simpson(Lt, x=ph))
c2 = np.polyfit(ph, Lt, 3)
print("L*(phi) cubic fit coefficients (high->low):", c2)
