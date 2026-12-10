#!/usr/bin/env python3
"""SKEPTIC T033 audit of INTUITIONIST T031 Lemma P / W8.
For prime p: min over a in [1,p-1] of max gcd over pairs of the graph {(x, a x mod p)}; compare with
(i) the bound (p-1)/lambda_1(a) for every a, (ii) pigeonhole floor(sqrt(p-1)), (iii) the sharpened
existence bound: since +-(u,v) exclude the same a, t(2t+1) < p-1 suffices, giving max gcd <= (p-1)/(t+1) ~ sqrt(2p)."""
import math
def maxgcd(p,a):
    # pairs (x,x+u): diff (u, a u mod p lifted to (-p,p)); gcd depends on (u, v) with v = (a(x+u))%p-(ax)%p
    best=0
    for u in range(1,p):
        r=(a*u)%p
        for v in (r, r-p):           # both lifts occur (for some x) unless excluded by range; check existence
            if v==0: continue
            # exists x in [0,p-1-u] with (a x)%p + v in [0,p-1]: true iff some x has (a x)%p in range; brute
            ok=any(0<=(a*x)%p+v<=p-1 for x in range(0,p-u))
            if ok: best=max(best,math.gcd(u,abs(v)))
    return best
def lam1(p,a):
    return min(max(abs(u),abs(v)) for u in range(-p+1,p) for v in range(-p+1,p) if (u,v)!=(0,0) and (v-a*u)%p==0 and max(abs(u),abs(v))<=math.isqrt(p)+1)
for p in [31,61,101,127]:
    res=[(maxgcd(p,a),a) for a in range(1,p)]
    viol=[a for a in range(1,p) if maxgcd(p,a)>(p-1)//lam1(p,a)]
    t=0
    while (t+1)*(2*(t+1)+1)<p-1: t+=1
    print(f"p={p}: min_a maxgcd={min(res)[0]} (a={min(res)[1]}), pigeonhole floor(sqrt(p-1))={math.isqrt(p-1)}, "
          f"violations of gcd<=(p-1)/lambda1: {len(viol)}, sharpened bound (p-1)//(t+1)={(p-1)//(t+1)} with t={t}")
