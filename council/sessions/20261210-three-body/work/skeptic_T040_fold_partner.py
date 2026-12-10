# SKEPTIC T040: pseudo-arclength continuation of the Simo branch THROUGH its folds (Intuitionist T033 stopped there).
# Unknowns p=(vx,vy,T,alpha); residual = Intuitionist's half-period reversor residual (6 eqs, rank 3).
# Question: does the fold partner come back to alpha=1 (another orbit in the eight class), and with what T*?
# usage: python3 skeptic_T040_fold_partner.py up|down
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import intuitionist_T033_eights as E
import intuitionist_T033_alpha2 as A
def R(x): return E.half_res(x[:3], x[3])
def J(x):
    r = R(x); Jm = np.empty((6, 4))
    for c in range(4):
        h = 1e-7*max(1, abs(x[c])); xx = x.copy(); xx[c] += h
        Jm[:, c] = (R(xx) - r)/h
    return r, Jm
def corrector(xp, t, it=25):
    x = xp.copy()
    for k in range(it):
        r, Jm = J(x)
        Aug = np.vstack([Jm, t]); rhs = -np.concatenate([r, [t @ (x - xp)]])
        d = np.linalg.lstsq(Aug, rhs, rcond=None)[0]
        x += d
        if np.linalg.norm(d) < 1e-12: break
    r, Jm = J(x)
    return x, np.linalg.norm(r), Jm
def tangent(Jm, told):
    # null vector of the rank-3 Jacobian
    _, s, Vt = np.linalg.svd(Jm); t = Vt[-1]
    return t if t @ told > 0 else -t
Mcache = {}
def moore(al):
    key = round(al, 7)
    if key not in Mcache:
        base = min(Mcache.items(), key=lambda kv: abs(kv[0]-al))[1] if Mcache else A.M0
        Mcache[key] = A.refine(base, al, cap=0.02)[0]
    return Mcache[key]
side = sys.argv[1]
if side == 'up':
    x1 = np.array([0.201154563642, 0.584357279987, 5.6071065545, 1.02719920])
    x2 = np.array([0.200930547720, 0.584393919091, 5.6062348246, 1.027199304372])
else:
    x1 = np.array([0.505750370216, 0.204895555580, 6.0239606845, 0.81554749])
    x2 = np.array([0.505732968067, 0.204773419460, 6.0227025833, 0.8155473226])
# polish x2 at fixed alpha first
p, res, _ = A.refine(x2[:3], x2[3]); x = np.concatenate([p, [x2[3]]])
t = x2 - x1; t /= np.linalg.norm(t)
ds = 2e-3
print(" step | alpha | vx vy T | res | T*/T*_Moore-1 | min pair dist")
crossed = False
for n in range(4000):
    r, Jm = J(x); t = tangent(Jm, t)
    xn, res, Jm = corrector(x + ds*t, t)
    if res > 1e-9 or np.linalg.norm(xn - x) > 3*ds:
        ds /= 2
        if ds < 1e-7: print("stuck"); break
        continue
    xold, x = x, xn
    al = x[3]
    if n % 10 == 0 or (xold[3]-1)*(x[3]-1) < 0:
        sol = E.orbit(x[:3], al); q = sol.y[:6]
        dmin = min(np.min(np.hypot(q[2*j]-q[2*i], q[2*j+1]-q[2*i+1])) for i, j in [(0,1),(0,2),(1,2)])
        pm = moore(al)
        rel = E.tstar(*x[:3], al)/E.tstar(*pm, al) - 1
        print(f"{n:5d} | {al:.8f} | {x[0]:.9f} {x[1]:.9f} {x[2]:.8f} | {res:.1e} | {rel:+.5e} | {dmin:.4f}", flush=True)
    if (xold[3]-1)*(x[3]-1) < 0:
        # land exactly on alpha=1 and report
        p, res1, sv = A.refine(xold[:3] + (x[:3]-xold[:3])*(1-xold[3])/(x[3]-xold[3]), 1.0)
        pm = moore(1.0)
        print(f"CROSS alpha=1: p=({p[0]:.12f},{p[1]:.12f},{p[2]:.10f}) res={res1:.1e} T*={E.tstar(*p,1.0):.12f} "
              f"rel to Moore {E.tstar(*p,1.0)/E.tstar(*pm,1.0)-1:+.6e} |dv to Moore|={np.linalg.norm(p[:2]-pm[:2]):.4e} "
              f"|dv to Simo|={np.linalg.norm(p[:2]-A.S0[:2]):.4e}", flush=True)
        crossed = True
        break
    ds = min(ds*1.3, 2e-2)
    if not (0.5 < al < 1.6): print("left window"); break
