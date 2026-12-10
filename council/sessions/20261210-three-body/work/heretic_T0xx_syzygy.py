# Word -> reduced syzygy sequence (two sign conventions), checked against direct numerical integration.
import csv, sys, numpy as np
from scipy.integrate import solve_ivp
rows = list(csv.DictReader(open('heretic_liao2017.csv')))
CONV = {'P': {'a': [1, 3], 'A': [3, 1], 'b': [2, 3], 'B': [3, 2]},
        'Q': {'a': [1, 3], 'A': [3, 1], 'b': [3, 2], 'B': [2, 3]}}
def reduce_cyclic(seq):
    st = []
    for s in seq:
        if st and st[-1] == s: st.pop()
        else: st.append(s)
    while len(st) >= 2 and st[0] == st[-1]:
        st = st[1:-1]
    return st
def syz(word, conv):
    seq = [x for ch in word for x in CONV[conv][ch]]
    return reduce_cyclic(seq)
def rhs(t, y):
    q = y[:6].reshape(3, 2); acc = np.zeros((3, 2))
    for i in range(3):
        for j in range(3):
            if i != j:
                d = q[j] - q[i]; acc[i] += d / np.linalg.norm(d) ** 3
    return np.concatenate([y[6:], acc.ravel()])
def numeric_syzygies(v1, v2, T):
    y0 = np.array([-1, 0, 1, 0, 0, 0, v1, v2, v1, v2, -2 * v1, -2 * v2], float)
    def area(t, y):
        q = y[:6].reshape(3, 2); u = q[1] - q[0]; w = q[2] - q[0]
        return u[0] * w[1] - u[1] * w[0]
    sol = solve_ivp(rhs, (1e-9, T + 1e-9), y0, method='DOP853', rtol=1e-12, atol=1e-12, events=area, dense_output=False)
    seq = []
    keep = sol.t_events[0] > 1e-6
    for y in sol.y_events[0][keep]:
        q = y[:6].reshape(3, 2); d = q[1] - q[0]
        s = [np.dot(q[k] - q[0], d) / np.dot(d, d) for k in range(3)]
        mid = int(np.argsort(s)[1]) + 1
        seq.append(mid)
    if not (len(sol.t_events[0]) and abs(sol.t_events[0][-1] - T) < 1e-6 * T):
        seq = [3] + seq   # t=0 is a syzygy with body 3 in the middle (unless the event at t=T already counts it)
    return reduce_cyclic(seq), np.linalg.norm(sol.y[:, -1] - y0)
if __name__ == '__main__':
    import random; random.seed(1)
    sel = rows[:8] + random.sample(rows, int(sys.argv[1]) if len(sys.argv) > 1 else 12)
    agree = 0
    for r in sel:
        w = r['word']; nP = len(syz(w, 'P')); nQ = len(syz(w, 'Q'))
        seq, err = numeric_syzygies(float(r['v1']), float(r['v2']), float(r['T']))
        agree += (nP == len(seq))
        print(r['cls'], r['n'], 'L=%d' % len(w), 'nP=%d nQ=%d numeric=%d' % (nP, nQ, len(seq)), 'return err %.1e' % err, ''.join(map(str, seq))[:40])
    print('convention P agrees with numerics on', agree, 'of', len(sel))
