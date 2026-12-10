# CRAFTSMAN T018: are the non-local fluctuations of single syzygy intervals a coboundary (timing jitter that
# cancels between neighbouring intervals)?  For blocks of m consecutive edges, residual = sum(tau) - sum(class mean)
# with classes = reversal-canonical type window of half-width r around each edge (fitted on even orbits,
# evaluated on odd orbits). Coboundary jitter => residual std flat in m; independent noise => grows like sqrt(m).
import sys, numpy as np
from collections import defaultdict
W = __file__.rsplit('/', 1)[0]; sys.path.insert(0, W)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from craftsman_T018_analyze_times import good
for r in (2, 4, 6):
    per = []
    for oi, (o, ev) in enumerate(good):
        n = len(ev); s = [m for t, m in ev]; t = [x for x, m in ev]; sc = abs(o['E'])**1.5
        typ = ''.join('R' if s[(i-1) % n] == s[(i+1) % n] else 'P' for i in range(n)); tt = typ*3
        ks = []
        for i in range(n):
            k = tt[n+i-r+1:n+i+r+1]; ks.append(min(k, k[::-1]))
        taus = [((t[(i+1) % n]-t[i]) % o['T'])*sc for i in range(n)]
        per.append((oi, ks, np.array(taus)))
    g = defaultdict(list)
    for oi, ks, ta in per:
        if oi % 2 == 0:
            for k, x in zip(ks, ta): g[k].append(x)
    mu = {k: np.mean(v) for k, v in g.items()}
    out = []
    for m in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 64):
        res = []
        for oi, ks, ta in per:
            if oi % 2 == 1 and all(k in mu for k in ks):
                n = len(ta); e = ta - np.array([mu[k] for k in ks])
                if m >= n: continue
                c = np.concatenate([e, e]); cs = np.cumsum(np.r_[0, c])
                res.extend((cs[m:n+m] - cs[:n]).tolist())
        out.append(f'm={m}:{np.std(res):.3f}')
    # whole orbits
    rel = []
    for oi, ks, ta in per:
        if oi % 2 == 1 and all(k in mu for k in ks):
            rel.append((ta.sum() - sum(mu[k] for k in ks))/ta.sum())
    print(f'r={r} (window {2*r}): residual std of block sums  ' + '  '.join(out) + f'   | whole-orbit OOS rel rms {np.sqrt(np.mean(np.square(rel)))*100:.2f}%')
# lag autocorrelation of single-edge residuals (r=6 classes, OOS orbits). Pure coboundary h_{i+1}-h_i with
# i.i.d. h gives rho(1) = -0.5, rho(k>=2) = 0; independent noise gives 0.
r = 6; per = []
for oi, (o, ev) in enumerate(good):
    n = len(ev); s = [m for t, m in ev]; t = [x for x, m in ev]; sc = abs(o['E'])**1.5
    typ = ''.join('R' if s[(i-1) % n] == s[(i+1) % n] else 'P' for i in range(n)); M = 25//n + 2; tt = typ*(2*M+1)
    ks = [min(tt[M*n+i-r+1:M*n+i+r+1], tt[M*n+i-r+1:M*n+i+r+1][::-1]) for i in range(n)]
    per.append((oi, ks, np.array([((t[(i+1) % n]-t[i]) % o['T'])*sc for i in range(n)])))
g = defaultdict(list)
for oi, ks, ta in per:
    if oi % 2 == 0:
        for k, x in zip(ks, ta): g[k].append(x)
mu = {k: np.mean(v) for k, v in g.items()}
num = np.zeros(6); cnt = 0; var = 0
for oi, ks, ta in per:
    if oi % 2 == 1 and all(k in mu for k in ks) and len(ta) > 12:
        e = ta - np.array([mu[k] for k in ks]); e = e - e.mean()
        for L in range(6): num[L] += np.sum(e*np.roll(e, -L))
print('lag autocorrelation of edge residuals (r=6), lags 0..5:', np.round(num/num[0], 3))
