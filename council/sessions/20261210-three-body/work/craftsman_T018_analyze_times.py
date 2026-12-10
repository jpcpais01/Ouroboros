# CRAFTSMAN T018: analysis of per-syzygy return times (input: data/craftsman_T018_syztimes.bin from
# craftsman_T018_syzygy_times.py). tau = (t_{i+1}-t_i)|E|^{3/2} between consecutive REDUCED syzygies.
# Edge (i,i+1) is labelled by the local types of its two endpoints: P (pass, s_{i-1}!=s_{i+1}) or
# R (turn, s_{i-1}==s_{i+1}). Up to S3 x reversal the edge classes are PP, PR(=RP), RR.
# Prediction of the vertex law T* = alpha P + beta R with isolated turns: e_PP = alpha, 2 e_PR - e_PP = beta.
import json, csv, sys, numpy as np
from collections import defaultdict
W = __file__.rsplit('/', 1)[0]
sys.path.insert(0, W)
from heretic_T0xx_syzygy import syz as word2syz
data = json.load(open(W + '/data/craftsman_T018_syztimes.bin'))
rows = {r['cls']+'_'+r['n']: r for r in csv.DictReader(open(W + '/data/liao2017_equal_mass.csv'))}
def reduce_with_times(times, mids, T):
    ev = list(zip(times, mids)); changed = True
    while changed and len(ev) > 2:
        changed = False
        for i in range(len(ev)):
            j = (i+1) % len(ev)
            if ev[i][1] == ev[j][1]:
                ev = [e for k, e in enumerate(ev) if k not in (i, j)]; changed = True; break
    return ev
def canon(seq):
    best = None
    for s in (list(seq), list(seq)[::-1]):
        for r in range(len(s)):
            t = s[r:]+s[:r]; m = {}; p = tuple(m.setdefault(c, len(m)) for c in t)
            best = p if best is None or p < best else best
    return best
good = []; nstut = 0; nbadq = 0; nmis = 0
for o in data:
    if o['fix_err'] > 1e-4: nbadq += 1; continue
    ev = reduce_with_times(o['times'], o['mids'], o['T'])
    if len(ev) != len(o['times']): nstut += 1
    s = [m for t, m in ev]
    w = word2syz(rows[o['key']]['word'], 'P')
    if canon(s) != canon(w): nmis += 1; continue
    good.append((o, ev))
print(f'orbits {len(data)}; rejected fix_err>1e-4: {nbadq}; with stutters: {nstut}; syzygy seq != word image: {nmis}; used: {len(good)}')
E = defaultdict(list); V = defaultdict(list); ctx = defaultdict(list); per_orbit = []
for o, ev in good:
    n = len(ev); T = o['T']; sc = abs(o['E'])**1.5
    s = [m for t, m in ev]; t = [x for x, m in ev]
    typ = ['R' if s[(i-1) % n] == s[(i+1) % n] else 'P' for i in range(n)]
    tau = [((t[(i+1) % n] - t[i]) % T) * sc for i in range(n)]
    assert abs(sum(tau) - T*sc) < 1e-9*T
    for i in range(n):
        j = (i+1) % n
        cls = ''.join(sorted(typ[i] + typ[j]))
        E[cls].append(tau[i])
        # wider context: types of i-1, i, i+1, i+2 (canonical under reversal)
        c4 = typ[(i-1) % n] + typ[i] + typ[j] + typ[(j+1) % n]; c4 = min(c4, c4[::-1])
        ctx[c4].append(tau[i])
        V[typ[i]].append(0.5*(tau[i] + tau[(i-1) % n]))
    per_orbit.append((typ.count('P'), typ.count('R'), T*sc, o['key']))
print('\n== edge (between consecutive syzygies) scaled times tau = dt |E|^{3/2} ==')
print(f"{'class':6s} {'count':>6s} {'mean':>8s} {'median':>8s} {'std':>7s} {'p05':>7s} {'p95':>7s}")
for k in sorted(E):
    a = np.array(E[k]); print(f"{k:6s} {len(a):6d} {a.mean():8.4f} {np.median(a):8.4f} {a.std():7.4f} {np.quantile(a,.05):7.4f} {np.quantile(a,.95):7.4f}")
print('\n== vertex times (half of the two adjacent edges) ==')
for k in sorted(V):
    a = np.array(V[k]); print(f"{k:6s} {len(a):6d} mean {a.mean():.4f} median {np.median(a):.4f} std {a.std():.4f}")
print('\n== edge times by 4-syzygy context (types of i-1,i,i+1,i+2; reversal-canonical) ==')
for k in sorted(ctx, key=lambda k: -len(ctx[k])):
    a = np.array(ctx[k]); print(f"{k}  n={len(a):6d} mean {a.mean():.4f} median {np.median(a):.4f} std {a.std():.4f}")
ePP = np.mean(E['PP']); ePR = np.mean(E['PR'])
print(f'\nimplied alpha = e_PP = {ePP:.4f}  (pi/2 = {np.pi/2:.4f});  implied beta = 2 e_PR - e_PP = {2*ePR-ePP:.4f}')
P = np.array([p for p, r, ts, k in per_orbit]); Rr = np.array([r for p, r, ts, k in per_orbit]); Ts = np.array([ts for p, r, ts, k in per_orbit])
c, *_ = np.linalg.lstsq(np.c_[P, Rr], Ts, rcond=None)
print(f'orbit-level fit on the same {len(Ts)} orbits: alpha={c[0]:.4f} beta={c[1]:.4f}  rel rms {np.sqrt(np.mean(((np.c_[P,Rr]@c-Ts)/Ts)**2))*100:.2f}%')
# stability across orbit length: mean PP edge time per orbit vs n_s
print('\n== per-orbit mean PP-edge time, binned by n_s ==')
po = defaultdict(list)
for o, ev in good:
    n = len(ev); s = [m for t, m in ev]; t = [x for x, m in ev]; sc = abs(o['E'])**1.5
    typ = ['R' if s[(i-1) % n] == s[(i+1) % n] else 'P' for i in range(n)]
    pp = [((t[(i+1) % n]-t[i]) % o['T'])*sc for i in range(n) if typ[i] == 'P' and typ[(i+1) % n] == 'P']
    if pp: po[min(n//20, 10)].append(np.mean(pp))
for b in sorted(po): a = np.array(po[b]); print(f"n_s in [{20*b},{20*b+19}]{'+' if b==10 else ''}: orbits {len(a):4d} mean {a.mean():.4f} std {a.std():.4f}")
np.save(W + '/data/craftsman_T018_edge_PP.npy', np.array(E['PP']))
