"""SKEPTIC T013: check of the V-003 truncation bound.  (i) P(S_k > U) = P(Bin(U,1/2) <= k-1) for S_k a sum of k
iid Geom(1/2) on {1,2,..}: compared with the exact law of S_k (convolution in Fractions) for k<=12, U<=60.
(ii) recompute sum_{k<=n} P(S_k > U_k) with U_k = 2k + int(16 sqrt(2k)) + 60 for n=500 independently."""
from fractions import Fraction as Fr
from math import comb, isqrt
import math
bad = 0
dist = {0: Fr(1)}
for k in range(1, 13):
    new = {}
    for t, p in dist.items():
        for a in range(1, 80 - t + 1 if t < 80 else 1):
            new[t+a] = new.get(t+a, 0) + p*Fr(1, 2**a)
    dist = new
    for U in range(k, 61):
        lhs = 1 - sum(p for t, p in dist.items() if t <= U)
        rhs = Fr(sum(comb(U, j) for j in range(k)), 2**U)
        bad += (lhs != rhs)
print("P(S_k>U) == P(Bin(U,1/2)<=k-1), k<=12, U<=60: mismatches =", bad)
U = lambda k: 2*k + int(16*math.sqrt(2*k)) + 60
tot = sum(Fr(sum(comb(U(k), j) for j in range(k)), 2**U(k)) for k in range(1, 501))
print("sum_{k<=500} P(S_k>U_k) =", float(tot), "(claimed <= 5.4e-26)")
