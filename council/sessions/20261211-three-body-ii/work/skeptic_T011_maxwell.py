"""SKEPTIC T011: (i) the MASS part of the first law at L != 0, theta fixed != 0, unequal masses
(the council's mass checks were all at L=0, theta=0 on the eight's branch);
(ii) the Maxwell relations that follow if  d ln T* = (L*/2T*) dtheta + sum_k s_k dln m_k  is exact:
     d s_j/d ln m_k = d s_k/d ln m_j ,     d(L*/2T*)/d ln m_k |_theta = d s_k/d theta |_m .
Family: symmetric hierarchical orbits (skeptic_T011_hier_lib), solved at prescribed theta."""
import numpy as np
from scipy.optimize import root
from skeptic_T011_hier_lib import *

def solve_theta(theta, m, z0):
    def G(z):
        r, y = residual(z[0], z[1], z[2], z[3], m)
        r1, r2, v1, v2 = jac(y, m)
        psi = np.arctan2(r2[1], r2[0])
        return np.concatenate([r, [psi - theta/2]])
    s = root(G, z0, method='hybr', tol=1e-14)
    z = s.x; d = data(z[0], z[1:], m)
    return z, d, np.abs(G(z)).max()

def obs(theta, lm, z0):
    m = np.exp(lm)
    z, d, res = solve_theta(theta, m, z0)
    assert res < 1e-11 and abs(d['theta'] - theta) < 1e-10, (res, d['theta'])
    return np.log(d['Ts']), d['s'], d['Ls']/(2*d['Ts']), z, d

for (m0, theta0, sign) in [((1.0, 0.8, 0.5), 1.2, +1), ((1.0, 0.8, 0.5), -0.9, -1), ((0.7, 1.3, 1.0), -1.1, -1)]:
    m0 = np.array(m0); lm0 = np.log(m0)
    # starting point: scan D for the right theta
    g = None; best = None
    for D in np.linspace(2.8, 5.5, 28):
        u, res = solve_D(D, m0, np.array(guess(D, m0, sign)) if g is None else g); g = u
        d = data(D, u, m0)
        if best is None or abs(d['theta']-theta0) < best[0]: best = (abs(d['theta']-theta0), np.array([D, *u]))
    lnT, s, lam, z, d = obs(theta0, lm0, best[1])
    print(f"masses {m0}, theta = {theta0}: D={z[0]:.6f}, T*={d['Ts']:.10f}, L*={d['Ls']:+.10f}, shares s={np.round(s,9)}, sum={s.sum():.12f}, closure {closure(d, m0):.1e}")
    h = 2e-4
    H = np.zeros((3, 3)); g1 = np.zeros(3); dlam = np.zeros(3)
    for k in range(3):
        e = np.zeros(3); e[k] = h
        fp = obs(theta0, lm0+e, z); fm = obs(theta0, lm0-e, z)
        fp2 = obs(theta0, lm0+2*e, z); fm2 = obs(theta0, lm0-2*e, z)
        D1 = lambda a, b, c, d_: (8*(a-b) - (c-d_))/(12*h)
        g1[k] = D1(fp[0], fm[0], fp2[0], fm2[0])
        H[:, k] = D1(fp[1], fm[1], fp2[1], fm2[1])          # H[j,k] = d s_j / d ln m_k
        dlam[k] = D1(fp[2], fm[2], fp2[2], fm2[2])
    ht = 2e-4
    tp = obs(theta0+ht, lm0, z); tm = obs(theta0-ht, lm0, z); tp2 = obs(theta0+2*ht, lm0, z); tm2 = obs(theta0-2*ht, lm0, z)
    ds_dth = (8*(tp[1]-tm[1]) - (tp2[1]-tm2[1]))/(12*ht)
    dlnT_dth = (8*(tp[0]-tm[0]) - (tp2[0]-tm2[0]))/(12*ht)
    print("  (i) mass law at fixed theta:  d lnT*/d ln m_k =", np.round(g1, 9), "  s_k =", np.round(s, 9), "  max diff = %.1e" % np.abs(g1-s).max())
    print("      rotation law: d lnT*/d theta = %.10f   L*/2T* = %.10f   diff = %.1e" % (dlnT_dth, lam, dlnT_dth-lam))
    print("  (ii) H[j,k] = d s_j/d ln m_k =\n" + "\n".join("        " + "  ".join(f"{x:+.7f}" for x in row) for row in H))
    print("      row sums (scaling, must vanish):   ", np.round(H.sum(axis=1), 8))
    print("      column sums (sum rule, must vanish):", np.round(H.sum(axis=0), 8))
    print("      Maxwell antisymmetric part H01-H10, H02-H20, H12-H21: %+.2e %+.2e %+.2e   (size of entries ~ %.2f)"
          % (H[0,1]-H[1,0], H[0,2]-H[2,0], H[1,2]-H[2,1], np.abs(H).max()))
    print("  (iii) d(L*/2T*)/d ln m_k =", np.round(dlam, 8), "   d s_k/d theta =", np.round(ds_dth, 8), "   max diff = %.1e\n" % np.abs(dlam-ds_dth).max())
