"""CRAFTSMAN T036 (stand-behind round): is D-023 (Sofia satellite 2, Simo's H) linearly stable or hyperbolic?
Settles the wording clash between V-148 ("a = 2.00838774", hyperbolic) and the title of V-176 ("the second stable L=0 orbit").
Three computations of the reduced planar stability indices a, b (traces of the two reciprocal pairs of P_red):
 (1) craftsman_T013_lib.flowvar (LogH leapfrog, Yoshida 8, exact tangent map), steps h = 0.01, 0.005, 0.0025;
 (2) an integrator that shares no line with (1): scipy DOP853 on Newton's equations + the 12x12 variational equations, rtol = atol = 1e-13;
 (3) the stored record of the T017 Floquet census (craftsman_T013_census_sat.jsonl, key sat2) with the Sofia catalogue's own flag.
a + b = tr M - 8,  a^2 + b^2 = tr M^2 - 4  at theta = 0.   Elliptic pair <=> |index| < 2; index > 2 <=> real multiplier > 1."""
import numpy as np, os, sys, json
from scipy.integrate import solve_ivp
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3
m = np.ones(3)
orbits = {'eight (Moore, sat 1)': (0.34711688811892693824, 0.53272494538803022926, 6.3259139829262116776),
          'D-023 (sat 2)       ': (0.33940741199085883468, 0.53618497815142346877, 6.2908187650759827243)}
def ab(M):
    s1 = np.trace(M)-8; s2 = np.trace(M@M)-4; p = (s1*s1-s2)/2; d = np.sqrt(complex(s1*s1-4*p))
    return (s1+d)/2, (s1-d)/2
def rhs(t, y):
    q = y[:6].reshape(3, 2); v = y[6:12]; Phi = y[12:].reshape(12, 12)
    acc = np.zeros((3, 2)); G = np.zeros((6, 6))
    for i in range(3):
        for j in range(3):
            if i == j: continue
            d = q[j]-q[i]; r2 = d@d; r = np.sqrt(r2)
            acc[i] += m[j]*d/r**3
            Hm = m[j]*(np.eye(2)/r**3-3*np.outer(d, d)/r**5)      # d acc_i / d q_j ; d acc_i / d q_i = -sum
            G[2*i:2*i+2, 2*j:2*j+2] += Hm; G[2*i:2*i+2, 2*i:2*i+2] -= Hm
    A = np.zeros((12, 12)); A[:6, 6:] = np.eye(6); A[6:, :6] = G
    return np.concatenate([v, acc.ravel(), (A@Phi).ravel()])
for name, (vx, vy, T) in orbits.items():
    x = np.array([-1, 0, 1, 0, 0, 0, vx, vy, vx, vy, -2*vx, -2*vy]); E = L3.energy(x, m)
    print(f"{name}: T* = {T*abs(E)**1.5:.12f}, L = {L3.angmom(x, m):.1e}")
    for h in (0.01, 0.005, 0.0025):
        xe, M, V, quad, info = L3.flowvar(x, m, T, h); a, b = ab(M)
        lam = max(abs(np.roots([1, -a.real, 1])))
        print(f"   (1) LogH/Yoshida-8, h = {h:<6}: closure {np.abs(xe-x).max():.1e}  a = {a.real:.10f} ({a.imag:+.0e} i)  b = {b.real:.10f}  largest |multiplier| of the a-pair = {lam:.9f}")
    y0 = np.concatenate([x, np.eye(12).ravel()])
    sol = solve_ivp(rhs, (0, T), y0, method='DOP853', rtol=1e-13, atol=1e-13)
    M = sol.y[12:, -1].reshape(12, 12); a, b = ab(M); ev = np.linalg.eigvals(M); lam = max(abs(np.roots([1, -a.real, 1])))
    print(f"   (2) DOP853 + variational eqs  : closure {np.abs(sol.y[:12, -1]-x).max():.1e}  a = {a.real:.10f} ({a.imag:+.0e} i)  b = {b.real:.10f}  largest |multiplier| of the a-pair = {lam:.9f};  max |eig M| = {abs(ev).max():.9f}")
    print(f"       2 - a = {2-a.real:+.8f},  Delta = (2-a)(2-b) = {((2-a)*(2-b)).real:+.8f}")
for l in open(os.path.join(here, 'craftsman_T013_census_sat.jsonl')):
    r = json.loads(l)
    if r['key'] in ('sat1', 'sat2'):
        print(f"   (3) census record {r['key']}: a = {r['a'][0]:.10f}, b = {r['b'][0]:.10f}, type {r['type']}, lam_max = {r['lam_max']:.9f}, Sofia 'stable' flag = {r['stable_cat']}, choreography flag = {r['choreo']}")
