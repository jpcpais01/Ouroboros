"""CRAFTSMAN T012: the true clock constant c(m) = min over shapes of (Q - U/I)/U^3 against SKEPTIC's closed lower bound (S3)
and SCHOLAR's (1-1/F0)/B^2, and against the Lagrange homothetic lifetime (pi/sqrt2) sigma2^{3/2} M^{-1/2} (conjectured sharp)."""
import numpy as np
from scipy.optimize import minimize
def funcs(m, p):
    m0, m1, m2 = m; q = np.array([[-0.5, 0], [0.5, 0], [p[0], p[1]]])
    r01 = 1.0; r02 = np.hypot(*(q[2]-q[0])); r12 = np.hypot(*(q[2]-q[1])); M = sum(m)
    I = (m0*m1*r01**2+m0*m2*r02**2+m1*m2*r12**2)/M
    Q = (m0+m1)/r01**3+(m0+m2)/r02**3+(m1+m2)/r12**3; U = m0*m1/r01+m0*m2/r02+m1*m2/r12
    return Q, U, I
def cmin(m):
    best = (1e99, None)
    f = lambda p: (lambda Q, U, I: (Q-U/I)/U**3)(*funcs(m, p))
    g = lambda p: (lambda Q, U, I: Q*I/U)(*funcs(m, p))
    for x in np.linspace(-3, 3, 25):
        for y in np.linspace(0.0, 3, 13):
            if abs(abs(x)-0.5) < 1e-9 and y == 0: continue
            r = minimize(f, [x, y+1e-3], method='Nelder-Mead', options=dict(xatol=1e-11, fatol=1e-15))
            if r.fun < best[0]: best = (r.fun, r.x)
    bestF = min(minimize(g, [x, y+1e-3], method='Nelder-Mead', options=dict(xatol=1e-11, fatol=1e-15)).fun for x in np.linspace(-3, 3, 13) for y in np.linspace(0, 3, 7) if not (abs(abs(x)-0.5) < 1e-9 and y == 0))
    return best, bestF
print("masses | true c(m) (shape of the minimiser: side ratios r02/r01, r12/r01) | clock pi/sqrt(c) | SKEPTIC bound on c, its clock | SCHOLAR (1-1/F0)/B^2, its clock | Lagrange lifetime | ratio clock/Lagrange")
for m in [(1, 1, 1), (1, 1, 0.5), (1, 1, 0.75), (1, 1, 2), (1, 1, 4), (1, 1, 5), (1, 1, 8), (1, 1, 10), (1, 0.37, 2.9), (1, 1, 1e-3), (1, 2, 3)]:
    m = tuple(float(v) for v in m); M = sum(m); (c, p), F0 = cmin(m)
    Q, U, I = funcs(m, p); r02 = np.hypot(p[0]+0.5, p[1]); r12 = np.hypot(p[0]-0.5, p[1])
    ms = sorted(m); csk = ms[0]*(ms[0]+ms[1])/(9*(M+ms[0])*(ms[1]*ms[2])**3)
    B = sum((m[i]*m[j])**1.5/np.sqrt(m[i]+m[j]) for i in range(3) for j in range(i+1, 3)); csch = (1-1/F0)/B**2
    s2 = m[0]*m[1]+m[0]*m[2]+m[1]*m[2]; lag = np.pi/np.sqrt(2)*s2**1.5/np.sqrt(M)
    print(f"{m} | c={c:.6g} (r02={r02:.4f}, r12={r12:.4f}) | {np.pi/np.sqrt(c):.4f} | {csk:.4g}, {np.pi/np.sqrt(csk):.3f} | F0={F0:.5f}: {csch:.6g}, {np.pi/np.sqrt(csch):.4f} | {lag:.4f} | {np.pi/np.sqrt(c)/lag:.4f}")
