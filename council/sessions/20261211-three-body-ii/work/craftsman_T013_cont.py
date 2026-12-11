"""CRAFTSMAN T013: pseudo-arclength continuation of relative periodic orbits Phi_T(x) = R_theta x at fixed energy,
in one parameter: 'theta' (rotating family at fixed masses) or 'm3' (mass family at fixed theta).
Unknown Y = (x[12], T, p).  Equations: closure (12), centre of mass and momentum (4), energy (1), two phase conditions,
and the arclength condition.  Gauss-Newton with least squares; tangent = null vector of the 19x14 Jacobian.
Each accepted orbit is stored with its reduced stability indices a, b (planar), c (vertical), T*, L*, shares, rmin."""
import numpy as np, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import craftsman_T013_lib as L3

def system(Y, par, fixed, E0, xref, h):
    x = Y[:12]; T = Y[12]; p = Y[13]
    if par == 'theta': theta = p; m = fixed['m']
    else: theta = fixed['theta']; m = np.array([fixed['m'][0], fixed['m'][1], p])
    F, Jx, JT, Jth, aux = L3.residual(x, T, theta, m, h, E0, xref)
    if par == 'theta': Jp = Jth
    else:
        d = 1e-7; mp = m.copy(); mp[2] += d; mm_ = m.copy(); mm_[2] -= d
        Fp = L3.residual(x, T, theta, mp, h, E0, xref)[0]; Fm = L3.residual(x, T, theta, mm_, h, E0, xref)[0]
        Jp = (Fp-Fm)/(2*d)
    return F, np.hstack([Jx, JT[:, None], Jp[:, None]]), aux, theta, m

def correct(Y, par, fixed, E0, h, tang=None, Ypred=None, tol=3e-12, itmax=12, wp=1.0):
    xref = Y[:12].copy()
    for it in range(itmax):
        F, J, aux, theta, m = system(Y, par, fixed, E0, xref, h)
        if tang is not None:
            F = np.append(F, tang @ (Y - Ypred)); J = np.vstack([J, tang[None]])
        else:   # fixed parameter
            F = np.append(F, 0.0); e = np.zeros(14); e[13] = 1; J = np.vstack([J, e[None]])
        nrm = np.linalg.norm(F)
        if nrm < tol: return Y, nrm, aux, J[:-1], True
        d = np.linalg.lstsq(J, -F, rcond=1e-13)[0]
        if np.linalg.norm(d) > 0.5: return Y, nrm, aux, J[:-1], False
        Y = Y + d
    F, J, aux, theta, m = system(Y, par, fixed, E0, xref, h)
    return Y, np.linalg.norm(F), aux, J, np.linalg.norm(F) < 100*tol

def nullvec(J, prev=None):
    u, s, vt = np.linalg.svd(J)
    t = vt[-1]
    if prev is not None and t @ prev < 0: t = -t
    return t, s

def record(Y, par, fixed, aux, nrm):
    x = Y[:12]; T = Y[12]; p = Y[13]
    if par == 'theta': theta = p; m = fixed['m']
    else: theta = fixed['theta']; m = np.array([fixed['m'][0], fixed['m'][1], p])
    S = L3.summary(x, T, theta, m, aux)
    xe, M, V, quad, info = aux
    Sg = np.diag(np.concatenate([np.ones(6), np.repeat(m, 2)])); Mp = Sg@M@np.linalg.inv(Sg)
    Om = np.block([[np.zeros((6, 6)), np.eye(6)], [-np.eye(6), np.zeros((6, 6))]])
    sd = np.abs(Mp.T@Om@Mp-Om).max()/max(1, np.abs(M).max())
    return dict(p=float(p), theta=float(theta), m3=float(m[2]), T=float(T), Ts=float(S['Ts']), Ls=float(S['Ls']), E=float(S['E']),
                a=[S['a'].real, S['a'].imag], b=[S['b'].real, S['b'].imag], c=float(S['c']), s3=float(S['shares'][2]),
                rmin=float(S['rmin']), res=float(nrm), sympl=float(sd), x=[float(u) for u in x])

def run(x0, T0, par, p0, fixed, ds, nsteps, h=0.01, direction=+1, out=None, dsmax=None, dsmin=1e-7, stop=None, verbose=True):
    m0 = fixed['m'] if par == 'theta' else np.array([fixed['m'][0], fixed['m'][1], p0])
    th0 = p0 if par == 'theta' else fixed['theta']
    E0 = L3.energy(x0, m0)
    Y = np.concatenate([x0, [T0, p0]])
    Y, nrm, aux, J, ok = correct(Y, par, fixed, E0, h)
    assert ok, nrm
    recs = [record(Y, par, fixed, aux, nrm)]
    t, s = nullvec(J)
    if t[13]*direction < 0: t = -t
    if verbose: print("start: residual %.1e, smallest singular values %s" % (nrm, s[-3:]), flush=True)
    dsmax = dsmax or 8*ds
    for k in range(nsteps):
        while True:
            Yp = Y + ds*t
            Yn, nrm, aux, J, ok = correct(Yp, par, fixed, E0, h, tang=t, Ypred=Yp)
            if ok: break
            ds *= 0.5
            if ds < dsmin: 
                print("step size underflow", flush=True); break
        if not ok: break
        tn, s = nullvec(J, t)
        # angle control
        if tn @ t < 0.9 and ds > dsmin*4:
            ds *= 0.5; continue
        Y = Yn; t = tn
        r = record(Y, par, fixed, aux, nrm); r['smin'] = float(s[-2]); recs.append(r)
        if verbose and k % 10 == 0:
            print(f"{k:4d} p={r['p']:+.9f} th={r['theta']:+.6f} T*={r['Ts']:.9f} L*={r['Ls']:+.7f} a={r['a'][0]:+.6f}{'i' if abs(r['a'][1])>1e-9 else ' '} b={r['b'][0]:+.6f} c={r['c']:+.6f} rmin={r['rmin']:.4f} res={r['res']:.0e} sy={r['sympl']:.0e} ds={ds:.1e}", flush=True)
        if r['res'] < 1e-12 and ds < dsmax: ds *= 1.3
        if stop is not None and stop(r): break
        if out and k % 50 == 49: json.dump(recs, open(out, 'w'))
    if out: json.dump(recs, open(out, 'w'))
    return recs

if __name__ == '__main__':
    import craftsman_T012_lib as L2
    which = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    x8 = L2.suvakov_ic(0.34711688811892693824, 0.53272494538803022926); T8 = 6.3259139829262116776
    if which == 'theta':
        n = int(sys.argv[2]); 
        run(x8, T8, 'theta', 0.0, dict(m=np.ones(3)), 0.01, n, h=0.01, direction=+1, out=os.path.join(here, 'craftsman_T013_roteight.json'), dsmax=0.05,
            stop=lambda r: r['rmin'] < 2e-3)
    if which == 'mass':
        n = int(sys.argv[2]); sgn = int(sys.argv[3])
        run(x8, T8, 'm3', 1.0, dict(m=np.ones(3), theta=0.0), 2e-4, n, h=0.01, direction=sgn, out=os.path.join(here, f"craftsman_T013_massfam_{'up' if sgn>0 else 'down'}.json"), dsmax=float(sys.argv[4]) if len(sys.argv)>4 else 2e-3)
