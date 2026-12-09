"""CRAFTSMAN T016: how sharp is the mechanism of Theorem S (SCHOLAR T014)?  Finite form tested here (proven, T016 §3):
if a/b follows the parity word u on [0,N) (accelerated T) and u has a MAXIMAL repeat u[i,i+n)=u[i',i'+n), P=i'-i,
i'+n<N, u[i+n]!=u[i'+n], then a_i D_W - b c_W != 0 and is divisible by 2^{n+P}  =>  log2 H >= n+P-log2(g_i|D_W|+... ).
Crude (Theorem S constants):  log2 H  >~  n - (log2 3 - 1)(i+P)   [the 1/(log2 3-1)=1.7095 mechanism].
Refined (actual heights):     log2 H  >=  n + P - log2( (3^{m_i}|D_W| + e_i|D_W| + 2^i |c_W|)/2^i ) - 1.
Reality: H_min(N) = least max(|a|,b), b odd, among rationals following u[0,N) (2-D lattice a = b r_N mod 2^N).
Columns: N, log2 H_min, crude bound, refined bound, generic N/2."""
import math, sys, random
import numpy as np
L2 = math.log2(3)

def mech(alpha, N):  return [int(math.floor((k+1)*alpha) - math.floor(k*alpha)) for k in range(N)]
def morph(rules, start, N):
    w = start
    while len(w) < N: w = "".join(rules[c] for c in w)
    return w[:N]
def cf_value(a):  # [0; a1, a2, ...]
    x = 0.0
    for t in reversed(a): x = 1.0/(t + x)
    return x

def residue(u):
    m, e, out = 0, 0, []
    for k, b in enumerate(u):
        if b: e = 3*e + 2**k; m += 1
        out.append((m, e))
    return out          # after k+1 letters: x_{k+1} = (3^m x + e)/2^{k+1}

def hmin(r, N):
    M = 2**N; v1, v2 = (M, 0), (r % M, 1)
    def n2(v): return v[0]*v[0] + v[1]*v[1]
    if n2(v1) < n2(v2): v1, v2 = v2, v1
    while True:   # Gauss reduction, v2 shorter
        num, den = v1[0]*v2[0] + v1[1]*v2[1], n2(v2); mu = (2*num + den)//(2*den)
        w = (v1[0] - mu*v2[0], v1[1] - mu*v2[1])
        if n2(w) >= n2(v2): v1 = w; break
        v1, v2 = v2, w
    best = None
    for p in range(-6, 7):
        for q in range(-6, 7):
            a, b = p*v2[0] + q*v1[0], p*v2[1] + q*v1[1]
            if b % 2 == 1:
                h = max(abs(a), abs(b))
                if best is None or h < best: best = h
    return math.log2(best)

def analyze(name, u, Ns):
    N0 = max(Ns); arr = np.array(u[:N0], dtype=np.int8)
    res = residue(u[:N0])
    # LCE table via diagonals: for delay P, run lengths of equality of arr[k] and arr[k+P]
    cands = []   # (crude, i, P, n)
    for P in range(1, N0):
        eq = (arr[:N0-P] == arr[P:]).astype(np.int32)
        # maximal runs of ones in eq: start i, length n, break at i+n (needs i+n+P < N0)
        k = 0; L = len(eq)
        d = np.diff(np.concatenate(([0], eq, [0])))
        starts, ends = np.where(d == 1)[0], np.where(d == -1)[0]
        for i, j in zip(starts, ends):
            n = j - i
            if j < L and n >= 8:          # break inside
                cands.append((n - (L2-1)*(i+P), int(i), P, int(n)))
    out = []
    for N in Ns:
        r = (-res[N-1][1]*pow(3**res[N-1][0], -1, 2**N)) % 2**N
        h = hmin(r, N)
        valid = [c for c in cands if c[1]+c[2]+c[3] < N]
        crude = max([c[0] for c in valid], default=0.0)
        top = sorted(valid, reverse=True)[:40]
        ref = 0.0; arg = None
        for _, i, P, n in top + sorted(valid, key=lambda c: -c[3])[:40]:
            mW = sum(u[i:i+P]); eW = 0
            for kk, bb in enumerate(u[i:i+P]):
                if bb: eW = 3*eW + 2**kk
            D = abs(2**P - 3**mW); mi, ei = (res[i-1] if i > 0 else (0, 0))
            lsize = math.log2(3**mi*D + ei*D + 2**i*eW) - i
            val = n + P - lsize - 1
            if val > ref: ref, arg = val, (i, P, n)
        out.append((N, h, crude, ref, arg))
        print(f"{name:14s} N={N:5d}  log2Hmin={h:8.1f}  crude={crude:7.1f}  refined={ref:7.1f} {arg}  N/2={N/2:.0f}", flush=True)
    return out

if __name__ == "__main__":
    Ns = [100, 200, 400, 800, 1200]
    N0 = max(Ns) + 5
    th = math.log(2)/math.log(3); phi = (1+5**.5)/2
    fam = {
        "sturm_theta": mech(th, N0),
        "sturm_1/phi": mech(1/phi, N0),
        "sturm_1/phi^2": mech(1/phi**2, N0),
        "sturm_bigPQ": mech(cf_value([1, 1, 40, 1, 40, 1, 40, 1, 40]), N0),
        "thue_morse": [int(c) for c in morph({"0": "01", "1": "10"}, "0", N0)],
        "chacon": [int(c) for c in morph({"0": "0010", "1": "1"}, "0", N0)],
        "tribo->bin": [1 if c in "ac" else 0 for c in morph({"a": "ab", "b": "ac", "c": "a"}, "a", N0)],
        "random": (lambda g: [g.randrange(2) for _ in range(N0)])(random.Random(1)),
    }
    for nm, u in fam.items(): analyze(nm, u, Ns)
