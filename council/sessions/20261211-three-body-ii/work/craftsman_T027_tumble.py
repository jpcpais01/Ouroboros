"""CRAFTSMAN T027: kill test of the tumbling law (HERETIC T025) on ONE planar L=0 periodic orbit.
test(key, z0, T, m) ->
  frak B = diag(B, chi) from the 18x18 monodromy (bordered system), (H1) det(1-P_red), (H2) gaps,
  then DIRECT 3D continuation of the family about each of the three principal axes at theta and theta/2:
    (d)  (T*-T0*)/L*^2  against b_i*/4,   theta/L* against b_i*,
    (e)  tumbling pair of the 6x6 reduced map: s = 2-(lam+1/lam);  s/theta^2 against K_i = (1-b_j/b_i)(1-b_k/b_i);
         type (real pair = H, unit circle = E) against middle/extreme."""
import numpy as np, sys, os, json, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import craftsman_T027_lib3 as L

def base(z0, T, m, h=0.01, hmin=0.0003):
    E0 = L.energy(z0, m)
    while True:
        z, tau, res, M = L.newton(z0, T, [0, 0, 1], 0.0, m, E0, h=h, tol=1e-11, itmax=8)
        ze, M, info = L.flow(z, m, tau, h); sd = L.sympl_defect(M, m)
        if (sd < 1e-9 and res < 1e-7) or h <= hmin*1.01: return z, tau, res, M, h, sd, info[0], E0
        h *= 0.5

def pair_near_one(P6):
    ev = np.linalg.eigvals(P6); k = np.argsort(np.abs(ev-1))
    l1, l2 = ev[k[0]], ev[k[1]]
    s = 2-(l1+l2); other = ev[k[2:]]
    typ = 'E' if (abs(l1.imag) > 1e-9 and abs(abs(l1)-1) < 1e-6) else ('H' if abs(l1.imag) < 1e-9 else 'C')
    return s.real, typ, l1, np.abs(other-1).min(), abs(l1*l2-1)

def test(key, z0, T, m, thscale=0.02, verbose=False):
    t0 = time.time(); m = np.asarray(m, float)
    z, tau, res, M0, h, sd, rmin, E0 = base(z0, T, m)
    out = dict(key=key, m=list(m), T=tau, E=E0, Ts=tau*abs(E0)**1.5, res=res, h=h, sympl=sd, rmin=rmin, Mnorm=float(np.abs(M0).max()),
               L0=float(np.linalg.norm(L.angmom(z, m))), z0=list(z))
    Bt, taus, Y, bres = L.tensor(z, m, M0); sE = np.sqrt(abs(E0))
    out.update(Bfull=(Bt/sE).tolist(), asym=float(np.abs(Bt-Bt.T).max()/np.abs(Bt).max()), taus=taus.tolist(), bres=bres)
    P = L.pred_planar(z, m, M0); evP = np.linalg.eigvals(P)
    out.update(H1=float(np.linalg.det(np.eye(4)-P).real), evP=[[e.real, e.imag] for e in evP], dist1=float(np.abs(evP-1).min()),
               planar_stable=bool(np.all(np.abs(np.abs(evP)-1) < 1e-5)))
    Bs = 0.5*(Bt+Bt.T); w, V = np.linalg.eigh(Bs)                 # eigenvalues b_i (not starred), eigenvectors (columns)
    bst = w/sE
    out.update(bstar=bst.tolist(), axes=V.T.tolist(), normal=[float(abs(V[2, i])) for i in range(3)],
               H2=float(min(bst[1]-bst[0], bst[2]-bst[1])/max(abs(bst[0]), abs(bst[2]))))
    fam = []
    for i in range(3):
        j, k = [a for a in range(3) if a != i]
        Ki = (1-w[j]/w[i])*(1-w[k]/w[i]); role = 'middle' if (w[i]-w[j])*(w[i]-w[k]) < 0 else 'extreme'
        n = V[:, i]; rec = dict(axis=i, bstar=float(bst[i]), normal=float(abs(n[2])), role=role, K=float(Ki), pts=[])
        th0 = thscale/max(1.0, np.sqrt(abs(Ki)))
        for attempt in range(4):                                   # unstable orbits: the first-order predictor needs a smaller theta
            rec['pts'] = []; rec['attempt'] = attempt
            for th in (th0, th0/2, th0/4):
                eps = th/w[i]; zp = z+eps*(Y@n)
                try:
                    zf, tf, rf, Mf = L.newton(zp, tau, n, th, m, E0, h=h, tol=1e-11, itmax=12)
                except RuntimeError as e:
                    rec['pts'].append(dict(theta=th, fail=str(e))); continue
                if not (rf < 1e-7): rec['pts'].append(dict(theta=th, fail='newton res %.1e' % rf)); continue
                ze, Mf, info = L.flow(zf, m, tf, h)
                J = L.angmom(zf, m); Jn = float(J@n); Ls = abs(Jn)*sE; Ts = tf*abs(E0)**1.5
                P6, leak = L.reduced(Mf, zf, n, th, m); s, typ, l1, dother, rec_err = pair_near_one(P6)
                rec['pts'].append(dict(theta=th, res=rf, Jn=Jn, Jperp=float(np.linalg.norm(J-Jn*n)), eps=eps, Ts=Ts, Ls=Ls, cT=(Ts-out['Ts'])/Ls**2,
                                       th_over_L=th/(Jn*sE), s=s, s_over_th2=s/th**2, typ=typ, lam=[l1.real, l1.imag], dother=float(dother), leak=float(leak),
                                       recip=float(rec_err), zdist=float(np.linalg.norm(zf-z)), ev=[[e.real, e.imag] for e in np.linalg.eigvals(P6)]))
            if all('fail' not in p for p in rec['pts']): break
            th0 /= 4
        ok = [p for p in rec['pts'] if 'fail' not in p]
        if len(ok) == 3:                                             # Richardson (linear in theta) on the two smallest angles
            rec['cT_ext'] = 2*ok[2]['cT']-ok[1]['cT']; rec['K_ext'] = 2*ok[2]['s_over_th2']-ok[1]['s_over_th2']
            rec['b_ext'] = 2*ok[2]['th_over_L']-ok[1]['th_over_L']
            rec['typ'] = ok[2]['typ']
        fam.append(rec)
        if verbose:
            print(' axis %d b*=%+.6f normal=%.2f %s  K_pred=%+.6f | ' % (i, bst[i], abs(n[2]), role, Ki), end='')
            for p in rec['pts']:
                if 'fail' in p: print('FAIL', p['fail'], end=' ; ')
                else: print('th=%.4g: b*=%+.6f 4cT=%+.6f K=%+.6f %s' % (p['theta'], p['th_over_L'], 4*p['cT'], p['s_over_th2'], p['typ']), end=' ; ')
            if 'K_ext' in rec: print('ext: b*=%+.6f 4cT=%+.6f K=%+.6f' % (rec['b_ext'], 4*rec['cT_ext'], rec['K_ext']), end='')
            print(flush=True)
    out['fam'] = fam; out['time'] = time.time()-t0
    return out

if __name__ == '__main__':
    m = np.ones(3); z = L.euler_ic(0.3471168881189269, 0.5327249453880302)
    o = test('eight', z, 6.3259139829262117, m, verbose=True)
    print({k: o[k] for k in ('Ts', 'res', 'sympl', 'H1', 'H2', 'bstar', 'asym', 'bres', 'time')})
