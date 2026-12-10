#!/usr/bin/env python3
"""Sign-blindness at large height: statistics of the self-generated regime (k > L) for n and -n, restricted to
times when |n_k| > 2^64 (far from any cycle). Register F for n, 1 xor F for -n."""
import random, math
def T(n): return n//2 if n%2==0 else (3*n+1)//2
random.seed(11)
for sgn in (+1, -1):
    ones = tot = 0; steps_hi = []; runs = 0
    for t in range(300):
        L = 2000; n = sgn * (random.getrandbits(L) | (1 << (L-1)))
        k = 0; s = 0
        while abs(n) > 2**64:
            if k > L: ones += n & 1; tot += 1
            n = T(n); k += 1
        steps_hi.append(k / L)
    print(f"sign {sgn:+d}: self-generated steps above 2^64: {tot}, density of ones {ones/tot:.4f}, mean (time to fall below 2^64)/L = {sum(steps_hi)/len(steps_hi):.3f}")
print(f"prediction for both signs: density 1/2, time/L ~ (1-64/2000)/(1-log2(3)/2) = {(1-64/2000)/(1-math.log2(3)/2):.3f}")
