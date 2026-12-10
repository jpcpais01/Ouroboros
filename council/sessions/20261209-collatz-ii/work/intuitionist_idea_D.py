#!/usr/bin/env python3
"""The shadow coordinate D(x) = sum_k delta_k(x) 2^k on Z_2 (delta_k = e_k xor parity(R_k), R_k least residue of
c_{w[0,k)} 2^-k mod 3^{m_k}, R=0 when m=0). Claims: D is an isometry of Z_2 (bit k of D depends on bits<=k of x,
bijectively), preserves Z_{>=0} and Z_{<0}; check whether it permutes [0,2^K); look at Ttilde = D T D^-1."""
def T(n): return n//2 if n%2==0 else (3*n+1)//2
def D(x, K):
    """first K shadow bits of x (x an integer, possibly negative; uses x mod 2^(K+5) via Python ints)"""
    c = 0; m = 0; out = 0; y = x
    for k in range(K):
        e = y & 1
        R = (c * pow(2, -k, 3**m)) % 3**m if m else 0
        out |= (e ^ (R & 1)) << k
        if e: c = 3*c + 2**k; m += 1
        y = T(y)
    return out
for K in range(1, 15):
    img = [D(n, K + 3) for n in range(2**K)]
    perm = sorted(img) == list(range(2**K))
    mx = max(img)
    print(f"K={K}: D maps [0,2^K) into [0,{mx}] ; permutation of [0,2^K): {perm}")
print("D(n) for n<32:", [D(n, 40) for n in range(32)])
neg = [D(-n, 40) - 2**40 for n in range(1, 17)]
print("D(-n) for n=1..16 (as negative ints):", neg)
# fixed points / ttilde
K = 12; N = 2**K
Dm = {n: D(n, K + 6) for n in range(4 * N)}
inv = {v: n for n, v in Dm.items()}
tt = []
for y in range(64):
    x = inv[y]; tt.append(Dm.get(T(x), None))
print("Ttilde(y)=D(T(D^-1 y)) for y<64:", tt)
print("fixed points of D below 2^12:", [n for n in range(N) if Dm[n] == n][:40])
