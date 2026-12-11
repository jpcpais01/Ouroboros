import numpy as np, time
from craftsman_T012_lib import *
from scipy.integrate import solve_ivp
m = np.ones(3)
x0 = suvakov_ic(0.34711688811892693824, 0.53272494538803022926); T = 6.3259139829262116776
E, K, U = energy(x0, m); print("E", E, "T*", T*abs(E)**1.5)
for h in [0.08, 0.04, 0.02, 0.01, 0.005]:
    t0 = time.time(); tz, xe, rm = scan(x0, m, T, h); dt = time.time()-t0
    print(f"h={h}: n_zero={len(tz)} closure={np.abs(xe-x0).max():.2e} dE={energy(xe,m)[0]-E:.1e} time={dt*1e3:.2f} ms  zeros={np.round(tz,6)}")
# an eccentric test: Li-Liao I.A 2 and a wild free-fall, compared with DOP853
def rhs(t, x):
    q = x[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j]-q[i]; a[i] += m[j]*d/np.linalg.norm(d)**3
    return np.concatenate([x[6:], a.ravel()])
rng = np.random.default_rng(1)
x1 = np.array([-0.5, 0, 0.5, 0, 0.1, 0.6, 0, 0, 0, 0, 0, 0.]); 
ev = lambda t, x: (x[2]-x[0])*(x[5]-x[1])-(x[3]-x[1])*(x[4]-x[0]); ev.terminal = True
sol = solve_ivp(rhs, [0, 20], x1, method='DOP853', rtol=1e-13, atol=1e-13, events=ev)
print("DOP853 first zero:", sol.t_events[0])
for h in [0.04, 0.02, 0.01, 0.005]:
    print(h, first_zero(x1, m, h)[:2])
