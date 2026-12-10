# HERETIC T019 (D, analysis): intervals inside binary episodes; pericentre pairing; parity of the episode length.
import json, numpy as np
from collections import defaultdict
from heretic_T019_common import *
from heretic_T019_parity import binary
out = json.load(open(W + '/data/heretic_T019_parity.bin'))
good = [o for o in out if o['err'] < 1e-2 and reduce_cyclic(o['mids']) == o['mids']]
print('orbits used', len(good), 'of', len(out))
blocks = []
for o in good:
    s = o['mids']; t = o['t']; n = len(s); Ts = o['Ts']
    alt = [s[(i+1) % n] == s[(i-1) % n] for i in range(n)]       # turn at i
    if all(alt): continue
    i0 = next(i for i in range(n) if not alt[i])
    i = 0
    while i < n:
        j = (i0+i) % n
        if alt[(j+1) % n]:                                         # a block starts at pass j followed by turns
            k = 1
            while alt[(j+k) % n]: k += 1
            idx = [(j+q) % n for q in range(k+1)]                  # pass, k-1 turns..., closing pass: m = k+1 syzygies
            tt = [t[q] if q >= j else t[q] + Ts for q in idx]
            tt = np.unwrap(np.array(tt), period=Ts) if False else tt
            tt = [x if x >= tt[0] else x + Ts for x in tt]
            pair = {s[idx[0]], s[idx[1]]}
            rs = [binary(np.array(o['ys'][q]), pair) for q in idx]
            blocks.append(dict(m=k+1, a=k, dt=np.diff(tt), r=[x[0] for x in rs], Eb=[x[1] for x in rs], e=[x[2] for x in rs]))
            i += k
        else: i += 1
print('binary episodes (digit a>=2):', len(blocks))
by = defaultdict(list)
for b in blocks: by[b['a']].append(b)
print(' a   N   mean intervals inside the episode (scale-invariant)                              |  binary sep r at syzygies (mean)')
for a in sorted(by):
    if a < 2 or len(by[a]) < 5: continue
    D = np.array([b['dt'] for b in by[a]]); Rr = np.array([b['r'] for b in by[a]])
    print(f'{a:2d} {len(by[a]):4d}  ' + ' '.join(f'{x:5.2f}' for x in D.mean(0)[:14]) + '  | ' + ' '.join(f'{x:4.2f}' for x in Rr.mean(0)[:10]))
# pericentre test: are odd/even intervals systematically short/long?  binary separation at syzygies alternating?
print('\nalternation of the separation at successive syzygies inside long episodes (a>=6), first 8 turns:')
for a in [6, 7, 8, 9, 10, 11]:
    if a in by and len(by[a]) >= 5:
        Rr = np.array([b['r'] for b in by[a]]); print(f'  a={a}: median r ' + ' '.join(f'{x:5.3f}' for x in np.median(Rr, 0)))
print('\nbinary energy |E_b| (units |E|=1) and eccentricity at the episode midpoint, by digit:')
for a in sorted(by):
    if len(by[a]) < 5: continue
    Eb = np.array([b['Eb'][len(b['Eb'])//2] for b in by[a]]); ec = np.array([b['e'][len(b['e'])//2] for b in by[a]])
    Kep = (np.pi/2)*np.abs(Eb)**-1.5 * 0.5  # half binary period (per syzygy) at E_b, for comparison
    tot = np.array([b['dt'].sum() for b in by[a]])
    pred = ((np.pi*a/4)**(2/3)+(2*np.pi/np.sqrt(3))**(2/3))**1.5
    xs = ((np.pi*a/4)/pred)**(2/3)
    print(f'  a={a:2d} N={len(by[a]):4d}  |E_b| median {np.median(-Eb):.3f} (Kepler-hierarchy prediction {xs:.3f})  e median {np.median(ec):.3f}  episode duration median {np.median(tot):.3f}')

# full excursion: from the syzygy before the opening pass to the syzygy after the closing pass (third body in the middle)
print('\nfull excursion D(a) = time between the two flanking syzygies (third body in the middle), vs hierarchy F(a):')
by2 = defaultdict(list)
for o in good:
    s = o['mids']; t = o['t']; n = len(s); Ts = o['Ts']
    alt = [s[(i+1) % n] == s[(i-1) % n] for i in range(n)]
    if all(alt): continue
    for j in range(n):
        if not alt[j] and alt[(j+1) % n]:
            k = 1
            while alt[(j+k) % n]: k += 1
            t0 = t[(j-1) % n]; t1 = t[(j+k+1) % n]
            D = (t1 - t0) % Ts
            by2[k].append(D)
Fh = lambda h: ((np.pi*h/4)**(2/3)+(2*np.pi/np.sqrt(3))**(2/3))**1.5
for a in sorted(by2):
    if len(by2[a]) >= 5: print(f'  a={a:2d} N={len(by2[a]):4d}  D median {np.median(by2[a]):7.3f}  mean {np.mean(by2[a]):7.3f}   F(a)={Fh(a):7.3f}  F(a+2)={Fh(a+2):7.3f}')

# apse orientation: angle between the binary's eccentricity vector and the direction to the third body, at the
# middle syzygy of the episode (the binary's relative vector is then parallel to that direction).
print('\napse orientation at the episode midpoint: |cos| of angle(eccentricity vector, binary-to-third-body axis):')
orient = defaultdict(list)
for o in good:
    s = o['mids']; n = len(s)
    alt = [s[(i+1) % n] == s[(i-1) % n] for i in range(n)]
    if all(alt): continue
    for j in range(n):
        if not alt[j] and alt[(j+1) % n]:
            k = 1
            while alt[(j+k) % n]: k += 1
            mid = (j + (k+1)//2) % n
            pair = sorted({s[j], s[(j+1) % n]}); z = ({1, 2, 3} - set(pair)).pop()
            y = np.array(o['ys'][mid]); q = y[:6].reshape(3, 2); v = y[6:].reshape(3, 2)
            i1, i2 = pair[0]-1, pair[1]-1
            r = q[i2]-q[i1]; w = v[i2]-v[i1]; mu = 2.0
            h = r[0]*w[1]-r[1]*w[0]
            evec = np.array([w[1]*h, -w[0]*h])/mu - r/np.linalg.norm(r)
            cm = 0.5*(q[i1]+q[i2]); u = q[z-1]-cm
            c = abs(evec@u)/(np.linalg.norm(evec)*np.linalg.norm(u)+1e-300)
            orient[k].append((c, np.linalg.norm(evec)))
for a in sorted(orient):
    if len(orient[a]) >= 5:
        C = np.array(orient[a]); print(f'  a={a:2d} ({"odd " if a%2 else "even"}) N={len(C):4d}  median |cos| {np.median(C[:,0]):.3f}   frac aligned(|cos|>0.7) {np.mean(C[:,0]>0.7):.2f}  median e {np.median(C[:,1]):.3f}')
