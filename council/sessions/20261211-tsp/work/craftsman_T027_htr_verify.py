"""CRAFTSMAN T027: independent verifier for the HT-R certificate files written by craftsman_T027_htr.py.
Pure Python + Fractions, no numpy, no code shared with the generator.  For every line (instance, u, mu, d, law) it checks:
 x is a subtour point (degrees 2, all cuts >= 2);  d is on delta(u), 0 <= d <= x, d(delta(u)) = mu;
 the law is a probability law;  every F in it is a tour (even degrees, connected, spanning) and, if hier, F[S] is connected
 for EVERY x-tight S with u not in S (tight sets recomputed here by brute force);
 sum_F lam_F F_e <= (2/(2-mu)) (x-d)_e on every edge.
Usage: python3 craftsman_T027_htr_verify.py FILE [FILE ...]      (.jsonl or .jsonl.gz)"""
import sys, json, gzip
from fractions import Fraction as Fr


def conn(verts, pairs):
    verts = set(verts)
    if not verts:
        return True
    adj = {v: set() for v in verts}
    for a, b in pairs:
        if a in verts and b in verts:
            adj[a].add(b); adj[b].add(a)
    st = [next(iter(verts))]; seen = set(st)
    while st:
        a = st.pop()
        for b in adj[a]:
            if b not in seen:
                seen.add(b); st.append(b)
    return seen == verts


cache = {}
for path in sys.argv[1:]:
    op = gzip.open if path.endswith('.gz') else open
    nl = 0; ntours = 0
    with op(path, 'rt') as fh:
        for line in fh:
            c = json.loads(line); n = c['n']; edges = [tuple(e) for e in c['edges']]; x = [Fr(v) for v in c['x']]; u = c['u']
            key = (n, tuple(edges), tuple(x))
            if key not in cache:
                if len(cache) > 50:
                    cache.clear()
                cutval = {}
                for S in range(1, 1 << n):
                    cutval[S] = sum(xe for (a, b), xe in zip(edges, x) if ((S >> a) ^ (S >> b)) & 1)
                assert all(cutval[1 << v] == 2 for v in range(n)) and all(val >= 2 for S, val in cutval.items() if S != (1 << n) - 1)
                cache[key] = [S for S, val in cutval.items() if val == 2 and S != (1 << n) - 1]
            tight = [S for S in cache[key] if not (S >> u) & 1]
            mu = Fr(c['mu']); rho0 = Fr(2) / (2 - mu)
            idx = [k for k, e in enumerate(edges) if u in e]; d = [Fr(v) for v in c['d']]
            assert len(d) == len(idx) and sum(d) == mu and all(0 <= dk <= x[k] for dk, k in zip(d, idx))
            z = list(x)
            for k, dk in zip(idx, d):
                z[k] -= dk
            law = [(Fr(l), [int(ch) for ch in F]) for l, F in c['law']]
            assert sum(l for l, F in law) == 1 and all(l > 0 for l, F in law)
            for l, F in law:
                deg = [0] * n
                for (a, b), mlt in zip(edges, F):
                    deg[a] += mlt; deg[b] += mlt
                pres = [e for e, mlt in zip(edges, F) if mlt]
                assert all(dg % 2 == 0 and dg > 0 for dg in deg) and conn(range(n), pres) and max(F) <= 2
                if c['hier']:
                    for S in tight:
                        assert conn([v for v in range(n) if (S >> v) & 1], pres), "not hierarchical"
                ntours += 1
            for k in range(len(edges)):
                assert sum(l * F[k] for l, F in law) <= rho0 * z[k]
            nl += 1
    print(f"{path}: {nl} certificates verified ({ntours} tours checked), all OK", flush=True)
