# SKEPTIC T033: independent DP (spot-check of V-003/V-009 certified values) for |mu_n(2^s)|, own code (gmpy-free mpmath), full lower support S_k>=k
import sys, json, mpmath as mp
mp.mp.dps = 70
n, s = int(sys.argv[1]), int(sys.argv[2])
def hi(k): return 2*k + int(13*(2*k)**0.5) + 60
# dist over S_1: P(S_1=t)=2^-t
dist = {t: mp.mpf(2)**(-t) for t in range(1, hi(1)+1)}
for k in range(1, n+1):
    m = 3**(n+1-k)
    if k > 1:
        new = {}; G = mp.mpc(0)
        for t in range(k, hi(k)+1):
            G = (G + dist.get(t-1, 0))/2
            new[t] = G
        dist = new
    inv2 = pow(2, -1, m)
    for t in list(dist):
        e = s - t
        y = pow(2, e, m) if e >= 0 else pow(inv2, -e, m)
        dist[t] = dist[t]*mp.expjpi(mp.mpf(2*y)/m)
tot = mp.fsum(dist.values())
print(n, s, mp.nstr(abs(tot), 15))
