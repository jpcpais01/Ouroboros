r"""HERETIC T016: the 3x3 tumbling tensor  BB = diag(B, chi)  of every Li-Liao 2017 equal-mass orbit (L=0), and its type.

Uses the CRAFTSMAN's regularised flow with tangent map (craftsman_T013_lib.flowvar; read-only import) for the planar
12x12 monodromy M and the vertical 6x6 monodromy V at a non-syzygy base point.
   chi : solve (M-1) Y = X_R (rotation generator); chi = 1/dL(Y)        (planar response d theta / d L)
   B   : V12 = d zeta(T)/d zeta'(0);  B = G0^{-1} X0^T (V12 X0) G0^{-1}, G0 = X0^T X0   (in-plane tumbling tensor)
Scale-invariant values: divide by |E|^{1/2}.
Predictions per orbit (rigid-body law): the family of relative periodic orbits rotating about the MIDDLE principal axis
is unstable at birth; the planar family is vertically stable at birth iff chi is not between b1 and b2, with
   2 - c = (1 - b1/chi)(1 - b2/chi) theta^2 + O(theta^4).
"""
import csv, sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import craftsman_T013_lib as cl
m = np.ones(3)
def tensor(a, b, T, frac=0.0137):
    x = np.array([-1, 0, 1, 0, 0, 0, a, b, a, b, -2*a, -2*b], float)
    x0 = cl.flowvar(x, m, frac*T)[0]
    xe, M, V, quad, info = cl.flowvar(x0, m, T)
    N = M - np.eye(12); XR = cl.JB @ x0
    Y = np.linalg.lstsq(N, XR, rcond=1e-5)[0]
    res = np.linalg.norm(N @ Y - XR)/np.linalg.norm(XR)
    q = x0[:6].reshape(3, 2); v = x0[6:].reshape(3, 2); dq = Y[:6].reshape(3, 2); dv = Y[6:].reshape(3, 2)
    dL = np.sum(dq[:, 0]*v[:, 1] - dq[:, 1]*v[:, 0] + q[:, 0]*dv[:, 1] - q[:, 1]*dv[:, 0])
    chi = 1/dL
    G0 = q.T @ q; Gi = np.linalg.inv(G0); B = Gi @ q.T @ (V[:3, 3:] @ q) @ Gi
    asym = np.linalg.norm(B-B.T)/np.linalg.norm(B); ev = np.linalg.eigvalsh(0.5*(B+B.T))
    E = cl.energy(x0, m); sv = np.linalg.svd(N, compute_uv=False)
    return dict(chi=chi, b=ev, E=E, asym=asym, res=res, close=np.linalg.norm(xe-x0), nraw=int(info[1]), sv=sv[-6:], ab=cl.indices(M))
if __name__ == '__main__':
    rows = list(csv.DictReader(open('council/sessions/20261210-three-body/work/data/liao2017_equal_mass.csv')))
    Tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 1e9
    out = []
    print("orbit T n_raw | b1* b2* chi* | middle axis | neg(B) | (2-c)/theta^2 predicted | closure asym res | 5th smallest sing. value of M-1")
    for r in rows:
        T = float(r['T'])
        if T > Tmax: continue
        try: o = tensor(float(r['v1']), float(r['v2']), T)
        except Exception as e:
            print(r['cls'], r['n'], 'FAILED', e); continue
        s = abs(o['E'])**-0.5; b1, b2, chi = o['b'][0]*s, o['b'][1]*s, o['chi']*s
        mid = 'normal' if b1 < chi < b2 else 'in-plane'
        k = (1-b1/chi)*(1-b2/chi)
        ok = o['close'] < 1e-6 and o['asym'] < 1e-4 and o['res'] < 1e-6 and o['sv'][-5] > 1e-4
        print("%s_%s %.3f %d | %.4f %.4f %.4f | %s | %d | %.5f | %.1e %.1e %.1e | %.1e %s" % (r['cls'], r['n'], T, o['nraw'], b1, b2, chi, mid,
              int(np.sum(o['b'] < 0)), k, o['close'], o['asym'], o['res'], o['sv'][-5], '' if ok else 'UNRELIABLE'), flush=True)
        out.append(dict(cls=r['cls'], n=r['n'], T=T, nraw=o['nraw'], b1=b1, b2=b2, chi=chi, mid=mid, ok=bool(ok), close=o['close'],
                        a=[complex(o['ab'][0]).real, complex(o['ab'][0]).imag], b=[complex(o['ab'][1]).real, complex(o['ab'][1]).imag]))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'heretic_T016_census.json'), 'w'))
    good = [o for o in out if o['ok']]
    print("\norbits %d, reliable %d" % (len(out), len(good)))
    for key in ('normal', 'in-plane'):
        print("middle axis %-8s : %d" % (key, sum(o['mid'] == key for o in good)))
    for ng in (0, 1, 2):
        print("neg(B) = %d : %d" % (ng, sum(int(o['b1'] < 0)+int(o['b2'] < 0) == ng for o in good)))
    print("chi* < 0 : %d ; chi* > 0 : %d" % (sum(o['chi'] < 0 for o in good), sum(o['chi'] > 0 for o in good)))
