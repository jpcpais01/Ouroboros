# INTUITIONIST T033: continue Moore's eight and Simo's eight in the force exponent alpha (U = sum r^-alpha),
# Euler ansatz + half-period reversor shooting (functions from intuitionist_T033_eights.py).
# usage: python3 intuitionist_T033_alpha.py <direction +1|-1> <step> <nsteps>
import numpy as np, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from intuitionist_T033_eights import refine, tstar, energy
from multiprocessing import Pool
cat = {'Moore': (0.347116888118830, 0.532724945387993, 6.3259139828934),
       'Simo': (0.339407411991265, 0.536184978150787, 6.2908187650387)}
def branch(args):
    name, sgn, h, n = args
    al = 1.0; hist = [np.array(cat[name])]; out = [(al, hist[0], 0.0)]
    for k in range(n):
        al2 = round(al + sgn*h, 10)
        pred = hist[-1] if len(hist) < 2 else 2*hist[-1] - hist[-2]
        p, res, sv = refine(pred, al2)
        if res > 1e-9: out.append((al2, p, res)); break
        hist.append(p); al = al2; out.append((al, p, res))
    return name, out
if __name__ == '__main__':
    sgn, h, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    with Pool(2) as P: R = dict(P.map(branch, [('Moore', sgn, h, n), ('Simo', sgn, h, n)]))
    M = {round(a, 8): p for a, p, r in R['Moore']}
    print(" alpha   | Simo (vx,vy,T)                          | |dp| to Moore     | T*_S/T*_M - 1   | res")
    for a, p, r in R['Simo']:
        q = M.get(round(a, 8))
        d = np.linalg.norm(p[:2] - q[:2]) if q is not None else np.nan
        rel = tstar(*p, a)/tstar(*q, a) - 1 if q is not None and abs(energy(q[0], q[1], a)) > 1e-12 else np.nan
        print(f"{a:7.4f} | {p[0]:.10f} {p[1]:.10f} {p[2]:.8f} | {d:.6e} | {rel:+.6e} | {r:.1e}", flush=True)
    for a, p, r in R['Moore']:
        print(f"Moore {a:7.4f} {p[0]:.10f} {p[1]:.10f} {p[2]:.8f} E={energy(p[0], p[1], a):+.6f} res {r:.1e}")
