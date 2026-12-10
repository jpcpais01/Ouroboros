"""Integrate Li-Liao 2017 orbits (period T <= Tmax) over one period and record the syzygy
sequence (sign changes of the signed area; letter = index of the middle body).
Outputs data/craftsman_T002_syz.json: cls,num,Lf,Tstar,Ns (#syzygies), reduced syzygy word, return error."""
import json, os, sys, numpy as np
from scipy.integrate import solve_ivp
here = os.path.dirname(os.path.abspath(__file__))
D = [p for p in json.load(open(os.path.join(here, 'data/liliao2017.json'))) if p['word'] and len(p['word']) == p['Lf']]
Tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 60
def rhs(t, y):
    q = y[:6].reshape(3, 2); a = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]; a[i] += d / np.linalg.norm(d)**3
    return np.concatenate([y[6:], a.ravel()])
def area(y):
    q = y[:6].reshape(3, 2); u = q[1]-q[0]; v = q[2]-q[0]; return u[0]*v[1]-u[1]*v[0]
def middle(y):
    q = y[:6].reshape(3, 2); c = q.mean(0); d = q[1]-q[0] if np.linalg.norm(q[1]-q[0]) > 1e-12 else q[2]-q[0]
    s = (q - c) @ (d/np.linalg.norm(d)); return int(np.argsort(s)[1]) + 1
ev = lambda t, y: area(y); ev.terminal = False
out = []
for p in D:
    if p['T'] > Tmax: continue
    v1, v2 = p['v1'], p['v2']
    y0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2*v1, -2*v2], float)
    sol = solve_ivp(rhs, (0, p['T']), y0, method='DOP853', rtol=1e-12, atol=1e-12, events=ev, dense_output=False)
    te = sol.t_events[0]; ye = sol.y_events[0]
    # drop event at t=0 (initial config is collinear) and at t=T (returns collinear)
    keep = [(t, y) for t, y in zip(te, ye) if 1e-9 < t < p['T'] - 1e-9]
    seq = [middle(y) for t, y in keep] + [middle(y0)]  # initial collinear config counts once
    # stutter reduction (cyclic)
    s = list(seq); changed = True
    while changed and len(s) > 1:
        changed = False
        for i in range(len(s)):
            if s[i] == s[(i+1) % len(s)]:
                j = (i+1) % len(s); s = [x for k, x in enumerate(s) if k not in (i, j)]; changed = True; break
    err = float(np.linalg.norm(sol.y[:, -1] - y0))
    out.append(dict(cls=p['cls'], num=p['num'], Lf=p['Lf'], Tstar=p['Tstar'], T=p['T'], Ns=len(seq), syz=''.join(map(str, seq)), red=''.join(map(str, s)), err=err, word=p['word']))
    print(p['cls'], p['num'], 'Lf', p['Lf'], 'Ns', len(seq), 'red', len(s), 'T*/Ns %.4f' % (p['Tstar']/len(seq)), 'err %.1e' % err, flush=True)
json.dump(out, open(os.path.join(here, 'data/craftsman_T002_syz.json'), 'w'))
