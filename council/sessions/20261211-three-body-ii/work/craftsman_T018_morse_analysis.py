"""CRAFTSMAN T018: analysis of craftsman_T018_morse_<cat>.jsonl.  Test of Law K (ii) (T015):
      eps := sign (2-a)(2-b)   =?   - (-1)^ind * sign chi*
Gate for an orbit to count: the three base points agree on ind (nconj and neg Q separately do depend on the base point); cond B < 1e9 at all three; |q1|,|q2| > 1e-4;
chi* agrees between base points to 1e-2 relative (and (M-1)Y = X_J solved to 1e-6); eps agrees at the three base points and neither index is
within 1e-4 of +2 (a complex quadruplet has eps = +1).  Marginal orbits (a = 2 within 1e-4) therefore do not count: their index is undefined
at this precision (one eigenvalue of Q is ~0 there, as it must be: Q degenerates exactly when a multiplier is +1)."""
import numpy as np, json, os, sys, collections
here = os.path.dirname(os.path.abspath(__file__))
def load(cat):
    f = os.path.join(here, f'craftsman_T018_morse_{cat}.jsonl')
    return [json.loads(l) for l in open(f)] if os.path.exists(f) else []
def digest(o):
    if 'error' in o: return None
    B = o['base']
    inds = [b['ind'] for b in B]; chis = np.array([b['chi'] for b in B]); condB = max(b['condB'] for b in B)
    a = [complex(*b['a']) for b in B]; bb = [complex(*b['b']) for b in B]
    qs = np.array([b['q'] for b in B])
    ok_ind = len(set(inds)) == 1 and condB < 1e9 and np.abs(qs).min() > 1e-4
    ok_chi = np.ptp(chis) < 1e-2*np.abs(chis).max() and max(b['chires'] for b in B) < 1e-6
    cplx = abs(a[0].imag) > 1e-6*max(1, abs(a[0]))
    dets = [((2-x)*(2-y)).real for x, y in zip(a, bb)]
    det = dets[0]
    eps = 1 if cplx else int(np.sign(det))
    # eps reliable: same at the three base points, and neither index within 1e-4 of +2 (marginal orbits are left out)
    ok_det = all((abs(x.imag) > 1e-6*max(1, abs(x))) == cplx for x in a) and (cplx or (len(set(np.sign(dets))) == 1 and min(abs(2-a[0]), abs(2-bb[0])) > 1e-4))
    ok_ab = ok_det
    return dict(key=o['key'], ind=inds[0], inds=inds, nconj=[b['nconj'] for b in B], negQ=[b['negQ'] for b in B], chi=float(chis[0]), a=a[0], b=bb[0], eps=eps,
                ok=ok_ind and ok_chi and ok_ab and ok_det, ok_ind=ok_ind, ok_chi=ok_chi, ok_ab=ok_ab, cat3=o['cat3'], type=o['type'], T=o['T'], Ts=o['Ts'],
                q=[b['q'] for b in B], condB=condB, cls=o.get('cls', ''), rmin=o['rmin'], N=o.get('N'), k=o.get('k'))
if __name__ == '__main__':
    for cat in sys.argv[1:] or ('liao', 'sat', 'chor'):
        R = load(cat); D = [digest(o) for o in R]; err = sum(d is None for d in D); D = [d for d in D if d]
        # dedupe by T* (14 digits)
        seen = {}; 
        for d in D: seen.setdefault(round(d['Ts'], 9), d)
        U = list(seen.values())
        G = [d for d in U if d['ok']]
        print(f"===== {cat}: {len(R)} done, {err} errors, {len(U)} distinct, {len(G)} pass all gates "
              f"(index agrees at 3 base points: {sum(d['ok_ind'] for d in U)}; chi* reliable: {sum(d['ok_chi'] for d in U)})")
        law = [d['eps'] == -(-1)**d['ind']*int(np.sign(d['chi'])) for d in G]
        print(f"   Law K (ii):  eps = -(-1)^ind sign(chi*)  holds on {sum(law)} of {len(G)}")
        for name, sel in (('stable (S)', [d for d in G if d['cat3'] == 'S']), ('marginal (M)', [d for d in G if d['cat3'] == 'M']), ('unstable (U)', [d for d in G if d['cat3'] == 'U'])):
            c = collections.Counter((d['ind'] % 2, int(np.sign(d['chi'])), d['eps']) for d in sel)
            print(f"   {name:13s} n={len(sel):4d}   (ind parity, sign chi*, eps) -> count:", dict(sorted(c.items())))
        print("   index distribution (gated):", dict(sorted(collections.Counter(d['ind'] for d in G).items())))
        print("   (nconj, negQ) at base point 0:", dict(sorted(collections.Counter((d['nconj'][0], d['negQ'][0]) for d in G).items())[:40]))
        bad = [d for d in G if d['eps'] != -(-1)**d['ind']*int(np.sign(d['chi']))]
        for d in bad[:20]: print('   VIOLATION', d['key'], 'ind', d['inds'], 'chi*', d['chi'], 'a,b', d['a'], d['b'], 'q', d['q'], 'condB %.1e' % d['condB'])
        S = [d for d in G if d['cat3'] == 'S']
        print("   stable orbits:  key, T*, ind (nconj+negQ), chi*, a, b")
        for d in sorted(S, key=lambda d: d['Ts'])[:int(os.environ.get('NSHOW', '40'))]:
            print(f"      {d['key']:12s} T*={d['Ts']:10.4f} ind={d['ind']:3d} ({d['nconj'][0]}+{d['negQ'][0]})  chi*={d['chi']:+12.4f}  a={d['a'].real:+.6f} b={d['b'].real:+.6f}")
        # disagreement diagnostics
        nd = [d for d in U if not d['ok_ind']]
        print(f"   base-point disagreement or ill-conditioned Dirichlet problem: {len(nd)}; of which index values differ: {sum(len(set(d['inds']))>1 for d in nd)}")
        for d in [d for d in nd if len(set(d['inds'])) > 1][:8]: print('      ', d['key'], d['inds'], d['nconj'], d['negQ'], 'condB %.1e' % d['condB'], d['cat3'], 'rmin %.1e' % d['rmin'])
