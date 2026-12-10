# SKEPTIC T023: independent pure-Python re-run of the forward cycle search for chosen (b,sign,N):
# every cycle of n -> n/2, (3n+s*b)/2 whose minimum is an odd n0<=N (no 3-filter, no Brent: a start is
# abandoned when it drops below n0 or exceeds a step cap; we count cap hits separately).
import sys
def run(b, s, N, cap=20000):
    found = []; caps = 0
    c = s * b
    for n0 in range(1, N + 1, 2):
        n = n0; seen_max = n0
        for k in range(1, cap + 1):
            n = (3 * n + c) >> 1 if n & 1 else n >> 1
            if n <= n0: break
        else:
            caps += 1; continue
        if n == n0:
            # record cycle
            K = 0; m = 0; x = n0
            while True:
                if x & 1: x = (3 * x + c) >> 1; m += 1
                else: x >>= 1
                K += 1
                if x == n0: break
            found.append((n0, K, m))
    return found, caps
for arg in sys.argv[1:]:
    b, s, N = map(int, arg.split(','))
    f, caps = run(b, s, N)
    print(b, s, N, "cycles:", f, "cap-hits:", caps)
