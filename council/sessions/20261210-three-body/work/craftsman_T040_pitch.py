# CRAFTSMAN T040 (Intuitionist T033 mechanism M): continue in the force exponent alpha (U = sum r^-alpha) the shortest
# Euler-set class pair with Stab = {id, idm, (12)R, (12)mR}:
#   S: met once in the slice (Sym = Stab, has the mirror half-period shift idm), T* = 15.0484, n_s = 10
#   A: met twice (Sym = {id,(12)R}, idm missing -> A and its mirror mA are distinct orbits), T* = 15.0494, n_s = 10
# Shooting: Euler-ansatz half-period reversor (Intuitionist's half_res), unknowns (vx, vy, T).
# Asymmetry delta: state at T/2 is q1=-q2=a, q3=0, v1=v2=w; idm-symmetry means |a|=1 and R^{-1}w = (vx,-vy).
# usage: python3 craftsman_T040_pitch.py <S|A> <+1|-1> [alpha_stop]
import numpy as np, sys
from scipy.integrate import solve_ivp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import intuitionist_T033_eights as E
P0 = {'S': (0.6150407228700052, 0.5226158544474553, 37.32052359618038),
      'A': (0.5056954097696246, 0.6023564120145500, 29.09853230071688)}
def half_state(p, al):
    vx, vy, T = p
    return solve_ivp(E.make_rhs(al), (0, T/2), E.y0f(vx, vy), method='DOP853', rtol=1e-12, atol=1e-12).y[:, -1]
def delta(p, al):
    y = half_state(p, al); a = y[0:2]; w = y[6:8]
    th = np.arctan2(a[1], a[0]) - np.pi; c, s = np.cos(-th), np.sin(-th)
    wr = np.array([c*w[0] - s*w[1], s*w[0] + c*w[1]])
    wr = wr*np.sqrt(np.linalg.norm(a))         # rescale the T/2 slice point to |a|=1 (same T*, scale-invariant)
    return np.linalg.norm(a) - 1, wr - np.array([p[0], -p[1]]), wr
def refine(p, al, it=40, cap=2e-2):
    p = np.array(p, float)
    for k in range(it):
        r = E.half_res(p, al); Jc = np.empty((6, 3))
        for c in range(3):
            h = 1e-7*max(1, abs(p[c])); pp = p.copy(); pp[c] += h
            Jc[:, c] = (E.half_res(pp, al) - r)/h
        d = np.linalg.lstsq(Jc, -r, rcond=None)[0]
        p += min(1, cap/max(np.abs(d[:2]).max(), 1e-300))*d
        if np.linalg.norm(d) < 1e-12: break
    return p, np.linalg.norm(E.half_res(p, al)), np.linalg.svd(Jc, compute_uv=False)
if __name__ == '__main__':
    which, sgn = sys.argv[1], int(sys.argv[2]); stop = float(sys.argv[3]) if len(sys.argv) > 3 else (1.5 if sgn > 0 else 0.6)
    al, h = 1.0, 2e-3
    p, r, sv = refine(P0[which], al)
    H = [(al, p)]
    da, dw, wr = delta(p, al)
    print(f"# {which} alpha={al:.6f} p={p} res={r:.1e} T*={E.tstar(*p, al):.10f} |a|-1={da:+.2e} dw={dw} sv_min={sv[-1]:.2e}", flush=True)
    print(" alpha      vx              vy              T               T*              ||a|-1|    |dw|       sv_min", flush=True)
    while h > 1e-6 and (al - stop)*sgn < 0:
        al2 = al + sgn*h
        pred = H[-1][1] if len(H) < 2 else H[-1][1] + (H[-1][1] - H[-2][1])*(al2 - H[-1][0])/(H[-1][0] - H[-2][0])
        p2, r2, sv2 = refine(pred, al2)
        if r2 > 1e-9 or np.abs(p2[:2] - H[-1][1][:2]).max() > 0.02:
            h /= 2; continue
        al, p, sv = al2, p2, sv2; H.append((al, p))
        da, dw, wr = delta(p, al)
        print(f"{al:.6f} {p[0]:.12f} {p[1]:.12f} {p[2]:.10f} {E.tstar(*p, al):.10f} {abs(da):.3e} {np.linalg.norm(dw):.3e} {sv[-1]:.3e}", flush=True)
        h = min(h*1.4, 5e-3)
    print("# stopped at alpha", al, "step", h, flush=True)
