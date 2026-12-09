"""sigma (accelerated map) of a known large glide record, vs the survivor-density prediction from the DP."""
import math, sys
sys.path.insert(0, '.')
from architect_idea_survivors import dp_counts
def sigma(n):
    x, k, m = n, 0, 0
    while x >= n:
        if x & 1: x = (3*x+1)//2; m += 1
        else: x //= 2
        k += 1
    return k, m
n = 1980976057694848447   # glide record reported by Oliveira e Silva/Roosendaal (Scholar: please confirm)
k, m = sigma(n)
L = math.log2(n)
c = dp_counts(1500)
# j at which the survivor density 2^-j |S_j| equals 1/n  (expected #survivors in [n,2n) ~ 1)
jstar = next(j for j in range(1, 1501) if math.log2(c[j-1]) - j < -L)
print(f"log2 n = {L:.2f}; sigma(n) = {k} T-steps (m={m} odd, standard-map steps {k+m}); sigma/log2 n = {k/L:.2f}")
print(f"heuristic: survivor density hits 2^-log2(n) at j* = {jstar}  (j*/log2 n = {jstar/L:.2f}); asymptotic 1/(1-H) = 19.98")
