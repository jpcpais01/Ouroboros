#!/usr/bin/env python3
"""Exact law of the 'shadow' (disagreement) bits under Haar measure on Z_2.
delta_k(w) = e_k xor (R_k mod 2), R_k = least residue of c_{w[0,k)} 2^-k mod 3^{m_k} (defined when m_k>=1).
Enumerate all words of length K (= all x mod 2^K, Terras bijection) and tabulate."""
import itertools, collections, sys
def deltas(w):
    c = 0; m = 0; out = []
    for k, e in enumerate(w):
        if m:
            R = (c * pow(2, -k, 3**m)) % 3**m
            out.append(e ^ (R & 1))
        else:
            out.append(None)
        if e: c = 3*c + 2**k; m += 1
    return out
for K in (10, 14, 18):
    single = collections.Counter(); pair = collections.Counter(); joint = collections.Counter()
    blocks = collections.Counter()
    for w in itertools.product((0,1), repeat=K):
        d = deltas(w)
        k = K-1
        if d[k] is not None:
            single[d[k]] += 1; joint[(w[k], d[k])] += 1
        if d[K-1] is not None and d[K-2] is not None and d[K-5] is not None:
            blocks[tuple(d[K-5:K])] += 1
    tot = sum(single.values())
    print(f"K={K}: P(delta_{K-1}=1)={single[1]/tot:.6f}  joint(e,delta)={ {k: round(v/tot,6) for k,v in sorted(joint.items())} }")
    bt = sum(blocks.values())
    vals = sorted(v/bt*32 for v in blocks.values())
    print(f"   last-5 delta block law x32: min {vals[0]:.4f} max {vals[-1]:.4f} ({len(blocks)} patterns)")
