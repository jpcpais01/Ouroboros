"""CRAFTSMAN T018: symmetry type of the two negative directions of the action Hessian at the figure-eight (planar, T-periodic loops).
Choreography operator sigma: (zeta_1, zeta_2, zeta_3)(t) -> (zeta_3, zeta_1, zeta_2)(t - T/3) (or its inverse); a variation is choreographic
iff sigma zeta = zeta.  Uniform grid, N divisible by 3."""
import numpy as np, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T018_morse as MO
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
m = np.ones(3); N = 600
vx, vy = 0.3471168881189269, 0.5327249453880302; T = 6.3259139829262117
x0 = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy])
ts = np.linspace(0, T, N, endpoint=False)
sol = solve_ivp(lambda t, y: L3.field(y, m), (0, T), x0, t_eval=ts, rtol=1e-12, atol=1e-13, method='DOP853'); Q = sol.y[:6].T; h = T/N
# which cyclic order is the choreography?  q_{p(i)}(t + T/3) = q_i(t)
best = None
for perm in ((1, 2, 0), (2, 0, 1)):
    for sh in (N//3, 2*N//3):
        d = np.abs(np.roll(Q.reshape(N, 3, 2), -sh, axis=0)[:, list(perm)]-Q.reshape(N, 3, 2)).max()
        if best is None or d < best[0]: best = (d, perm, sh)
print('choreography check: max |q_perm(i)(t+shift) - q_i(t)| = %.1e with perm %s, shift %d/%d of a period' % (best[0], best[1], best[2], N))
_, perm, sh = best
H = np.zeros((6*N, 6*N)); mm = np.repeat(m, 2)
for k in range(N):
    k1 = (k+1) % N
    for i in range(6): H[6*k+i, 6*k+i] += 2*mm[i]/h; H[6*k+i, 6*k1+i] -= mm[i]/h; H[6*k1+i, 6*k+i] -= mm[i]/h
    qk = Q[k].reshape(3, 2)
    for i in range(3):
        for j in range(i+1, 3):
            d = qk[j]-qk[i]; r = np.linalg.norm(d); G = (3*np.outer(d, d)/r**5-np.eye(2)/r**3)
            for (a, sa) in ((i, -1), (j, 1)):
                for (b, sb) in ((i, -1), (j, 1)): H[6*k+2*a:6*k+2*a+2, 6*k+2*b:6*k+2*b+2] += h*sa*sb*G
P = MO.relbasis(m); PP = np.kron(np.eye(N), P)
w, V = eigh(PP.T@H@PP, subset_by_index=[0, 7]); V = PP@V
def sigma(v):
    z = v.reshape(N, 3, 2); return np.roll(z, -sh, axis=0)[:, list(perm)].reshape(-1)
print('lowest eigenvalues / h:', np.round(w/h, 5))
for a in range(6):
    v = V[:, a]; s1 = sigma(v); s2 = sigma(s1)
    inv = (v+s1+s2)/3
    print('  mode %d  eig/h = %+.5f   |choreographic part|^2 = %.2e   <v, sigma v> = %+.4f  (cos 120 deg = -0.5: the 2-dim rotation sector)' % (a, w[a]/h, inv@inv, v@s1))
