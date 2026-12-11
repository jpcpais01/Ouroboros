# ARCHITECT T013: numerical sanity check of the DEFINITIONS used in lean/Ouroboros/ThreeBody/{Newton,Clock}.lean
# (same formulas, typed again here): area equation, Tsygvintsev's inequality (with its L-term), U^3 <= Sigma^2 Q,
# and the window sqrt2*pi*Sigma*|E|^(-3/2) on random L=0, P=0, E<0 solutions with unequal masses.
# First version sampled Delta on a uniform grid and reported syzygy-free stretches up to 3 T1: a detection bug
# (double crossings at near-radial pericentres missed, as CRAFTSMAN T012 warned), fixed below.
import numpy as np
from scipy.integrate import solve_ivp
rng = np.random.default_rng(13)
wedge = lambda u, v: u.real*v.imag - u.imag*v.real
def accel(m, q):
    a = np.zeros(3, complex)
    for i in range(3):
        for j in range(3):
            if j != i: a[i] += m[j]*(q[j]-q[i])/abs(q[j]-q[i])**3
    return a
area  = lambda q: wedge(q[1]-q[0], q[2]-q[0])
adot  = lambda q, v: wedge(v[1]-v[0], q[2]-q[0]) + wedge(q[1]-q[0], v[2]-v[0])
stiff = lambda m, q: (m[0]+m[1])/abs(q[0]-q[1])**3 + (m[0]+m[2])/abs(q[0]-q[2])**3 + (m[1]+m[2])/abs(q[1]-q[2])**3
pot   = lambda m, q: m[0]*m[1]/abs(q[0]-q[1]) + m[0]*m[2]/abs(q[0]-q[2]) + m[1]*m[2]/abs(q[1]-q[2])
kin   = lambda m, v: sum(m[i]*abs(v[i])**2/2 for i in range(3))
relL  = lambda m, q, v: (m[0]*m[1]*wedge(q[1]-q[0], v[1]-v[0]) + m[0]*m[2]*wedge(q[2]-q[0], v[2]-v[0])
                         + m[1]*m[2]*wedge(q[2]-q[1], v[2]-v[1]))
Sig   = lambda m: sum(np.sqrt((m[i]*m[j])**3/(m[i]+m[j])) for i, j in ((0,1),(0,2),(1,2)))
# (1) algebra at random states, any L
worst_disc, worst_hold = np.inf, np.inf
for _ in range(20000):
    m = rng.uniform(0.05, 3, 3); q = rng.normal(size=3)+1j*rng.normal(size=3); v = rng.normal(size=3)+1j*rng.normal(size=3)
    P0 = m.prod()*m.sum()
    worst_disc = min(worst_disc, relL(m,q,v)**2 - P0*(4*area(q)*area(v) - adot(q,v)**2))
    worst_hold = min(worst_hold, Sig(m)**2*stiff(m,q)/pot(m,q)**3 - 1)
print('min of (M L_c)^2 - m0m1m2M(4 D D2 - Ddot^2) over 20000 random states:', worst_disc)
print('min of Sigma^2 Q / U^3 - 1 over 20000 random states             :', worst_hold)
# (2) dynamics
def rhs(t, y, m):
    q = y[:3]+1j*y[3:6]; v = y[6:9]+1j*y[9:12]; a = accel(m, q)
    return np.concatenate([v.real, v.imag, a.real, a.imag])
def random_state(m):
    while True:
        q = rng.normal(size=3)+1j*rng.normal(size=3); v = rng.normal(size=3)+1j*rng.normal(size=3)
        q -= (m*q).sum()/m.sum(); v -= (m*v).sum()/m.sum()
        L = sum(m[i]*wedge(q[i], v[i]) for i in range(3)); I = sum(m[i]*abs(q[i])**2 for i in range(3))
        v -= 1j*(L/I)*q                       # remove the rigid rotation: L = 0
        v *= rng.uniform(0.1, 0.9)*np.sqrt(pot(m,q)/kin(m,v))   # K < U: E < 0
        if min(abs(q[0]-q[1]), abs(q[0]-q[2]), abs(q[1]-q[2])) > 0.3: return q, v
for m in (np.array([1.,1.,1.]), np.array([1.,2.,3.]), np.array([1.,1.,0.1]), np.array([1.,0.37,2.9])):
    S = Sig(m); worst_gap = 0; worst_eq = 0; worst_ineq = np.inf; n = 0; nsy = 0
    for trial in range(40):
        q, v = random_state(m); E = kin(m, v) - pot(m, q); T1 = np.sqrt(2)*np.pi*S*abs(E)**-1.5
        sol = solve_ivp(rhs, (0, 3*T1), np.concatenate([q.real, q.imag, v.real, v.imag]), args=(m,),
                        method='DOP853', rtol=1e-11, atol=1e-12, dense_output=True, max_step=T1/200)
        if not sol.success: continue
        n += 1
        # sample on the integrator's own adaptive grid, 24 points per step: a near-radial binary crosses the
        # line twice within one pericentre passage, and a uniform grid misses both crossings
        ts = np.unique(np.concatenate([np.linspace(sol.t[k], sol.t[k+1], 25) for k in range(len(sol.t)-1)])); Y = sol.sol(ts)
        Q_ = Y[:3]+1j*Y[3:6]; V_ = Y[6:9]+1j*Y[9:12]
        D = np.array([area(Q_[:,k]) for k in range(len(ts))]); Dd = np.array([adot(Q_[:,k], V_[:,k]) for k in range(len(ts))])
        D2 = np.array([area(V_[:,k]) for k in range(len(ts))]); Qs = np.array([stiff(m, Q_[:,k]) for k in range(len(ts))])
        # area equation: d(Ddot)/dt by the chain rule with the Newtonian accelerations, against -Q D + 2 D2
        for k in range(0, len(ts), 97):
            qk, vk = Q_[:,k], V_[:,k]; ak = accel(m, qk)
            lhs = wedge(ak[1]-ak[0], qk[2]-qk[0]) + 2*wedge(vk[1]-vk[0], vk[2]-vk[0]) + wedge(qk[1]-qk[0], ak[2]-ak[0])
            worst_eq = max(worst_eq, abs(lhs - (-Qs[k]*D[k]+2*D2[k]))/(1+abs(Qs[k]*D[k])+abs(2*D2[k])))
        worst_ineq = min(worst_ineq, (Dd**2 - 4*D*D2).min()/ (1+np.abs(Dd**2).max()))
        z = np.where(np.sign(D[1:]) != np.sign(D[:-1]))[0]; nsy += len(z)
        tz = np.concatenate([[0.0], ts[z], [ts[-1]]])
        worst_gap = max(worst_gap, np.diff(tz).max()/T1)
    print(f'm={m}: Sigma={S:.4f} sqrt2*pi*Sigma={np.sqrt(2)*np.pi*S:.4f} | {n} orbits, {nsy} syzygies | '
          f'area-eq residual {worst_eq:.1e} | min(Ddot^2-4 D D2) rel {worst_ineq:.1e} | longest syzygy-free stretch / T1 = {worst_gap:.4f}')
