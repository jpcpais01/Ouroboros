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
