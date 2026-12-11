"""CRAFTSMAN T013: kappa = dL*/dtheta at theta = 0 (the slope of the rotating family through an L = 0 orbit; by the first law
d^2T*/dtheta^2 = kappa/2) against the reduced stability indices.  Claim under test:
     kappa -> 0  exactly where a reduced multiplier reaches +1, and sign(kappa) = - epsilon,  epsilon = sign (2-a)(2-b).
Method: Newton at fixed theta = +-d, +-2d (fixed energy), odd fit L*(theta) = kappa theta + c theta^3."""
import numpy as np, json, os, sys, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T013_lib as L3, craftsman_T013_cont as C

def kappa(x, T, m, d=1e-3, h=0.01):
    E0 = L3.energy(x, m); fixed = dict(m=m)
    Y0 = np.concatenate([x, [T, 0.0]])
    Y0, nrm, aux, J, ok = C.correct(Y0, 'theta', fixed, E0, h)
    r0 = C.record(Y0, 'theta', fixed, aux, nrm)
    # tangent of the rotating family at theta = 0 (null vector of the 19x14 Jacobian), normalised to dtheta = 1
    out = []
    Yp = Y0.copy()
    for th in (d, 2*d):
        Y = Yp.copy(); Y[13] = th
        Y, nrm, aux, J, ok = C.correct(Y, 'theta', fixed, E0, h)
        if not ok: return r0, None, None
        r = C.record(Y, 'theta', fixed, aux, nrm); out.append((th, r['Ls'], r['Ts'])); Yp = Y
    (t1, l1, s1), (t2, l2, s2) = out
    # L = k t + c t^3  (odd by time reversal: L(0) = 0)
    k = (8*l1/t1*1 - l2/t2*1)/7 if False else (l1/t1*t2**2 - l2/t2*t1**2)/(t2**2-t1**2)
    kT = 2*(s1-r0['Ts'])/t1**2*2 if False else None
    # independent: from T*:  T*(theta) = T*0 + kappa theta^2/4 + ...
    k2 = 4*((s1-r0['Ts'])/t1**2*t2**2 - (s2-r0['Ts'])/t2**2*t1**2)/(t2**2-t1**2)
    return r0, k, k2

if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'mass':
        up = json.load(open(os.path.join(here, 'craftsman_T013_massfam_up.json'))); dn = json.load(open(os.path.join(here, 'craftsman_T013_massfam_down.json')))
        br = json.load(open(os.path.join(here, 'craftsman_T013_massfold_branch.json')))['1']
        mm = np.array([r['m3'] for r in up]); j = int(np.argmax(mm))
        sel = [('Moore side', up[i]) for i in (0, 10, 20, 30, 36, j-1)] + [('other side', up[i]) for i in (j+2, j+6, j+12, j+25, j+45, j+80, j+160)]
        sel += [('Moore branch, m3<1', dn[i]) for i in (4, 8, 11, 13, 15, 17, 20, 30, 60, 120)]
        sel += [('pitchfork branch', br[i]) for i in (5, 30, 80, 140)]
        print("branch                 m3-1          T*              2-a          b          eps   kappa (from L*)   kappa (from T*)   kappa/(2-a)")
        for nm, r in sel:
            m = np.array([1, 1, r['m3']]); r0, k, k2 = kappa(np.array(r['x']), r['T'], m)
            a = r0['a'][0]; b = r0['b'][0]
            print(f"{nm:20s} {r['m3']-1:+.5e} {r0['Ts']:.10f} {2-a:+.4e} {b:+.6f} {int(np.sign((2-a)*(2-b))):+d}  {k if k is not None else float('nan'):+.6e}  {k2 if k2 is not None else float('nan'):+.6e}  {k/(2-a) if k is not None else float('nan'):+.4f}", flush=True)
    if which == 'liao':
        D = os.path.join(here, '../../20261210-three-body/work/data/')
        rl = {f"{r['cls']}_{r['n']}": r for r in csv.DictReader(open(D+'liao2017_equal_mass.csv'))}
        keys = sys.argv[2:]
        m = np.ones(3)
        print("orbit       T*          a            b           eps   kappa (from L*)   kappa (from T*)   kappa/((2-a)(2-b))")
        for key in keys:
            r = rl[key]; v1 = float(r['v1']); v2 = float(r['v2'])
            x = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2]); T = float(r['T'])
            try:
                x, T, c, aux = L3.newton(x, T, 0.0, m, h=0.005, E0=L3.energy(x, m), tol=1e-12, itmax=8)
                r0, k, k2 = kappa(x, T, m, h=0.005)
            except Exception as e:
                print(key, 'failed', e); continue
            a = complex(*r0['a']); b = complex(*r0['b'])
            ep = 1 if abs(a.imag) > 1e-8 else int(np.sign((2-a.real)*(2-b.real)))
            det = abs((2-a)*(2-b)) if abs(a.imag) > 1e-8 else (2-a.real)*(2-b.real)
            print(f"{key:10s} {r0['Ts']:10.5f} {a.real:+.6e} {b.real:+.6e} {ep:+d}  {k if k is not None else float('nan'):+.6e}  {k2 if k2 is not None else float('nan'):+.6e}  {(k/det) if k is not None else float('nan'):+.4e}", flush=True)
