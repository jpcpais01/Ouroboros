# c_inf = lim phi^k tau_k, tau_0 = 1, tau_{k+1} = ln(1 + tau_k/phi); rho(1) of the two-type Poisson process (r = 1).
# Also: float64 iteration reproduces the Skeptic's 0.56432 at k = 59 (cancellation in 1 + x).
from mpmath import mp, mpf, log, sqrt, findroot, exp, matrix, eig
from math import log as flog, sqrt as fsqrt
mp.dps = 40
phi = (1 + sqrt(5)) / 2
t = mpf(1)
for k in range(1, 101):
    t = log(1 + t / phi)
    if k in (1, 2, 3, 4, 5, 6, 10, 20, 30, 59, 100):
        print("mp", k, mp.nstr(phi**k * t, 12))
r = mpf(1)
f = lambda x, y: (exp(-(1 - x) - r * (1 - y)), exp(-(1 - x) / r))
qF, qM = findroot(lambda x, y: (f(x, y)[0] - x, f(x, y)[1] - y), (0.3, 0.3))
J = matrix([[qF, r * qF], [qM / r, 0]])
print("q", mp.nstr(qF, 10), mp.nstr(qM, 10), "rho(1)", mp.nstr(max(abs(e) for e in eig(J)[0]), 10))
ph = (1 + fsqrt(5)) / 2
u = 1.0
for k in range(1, 60):
    u = flog(1 + u / ph)
    if k in (34, 45, 59):
        print("float64", k, ph**k * u)
