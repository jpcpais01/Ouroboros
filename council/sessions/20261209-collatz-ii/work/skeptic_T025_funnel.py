# Check Heretic's funnel claim: fraction of m in (X/2, X] whose T-orbit passes through 4616.
import sys
X = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
target = 4616
L = X + 1
memo = bytearray(L)  # 0 unknown, 1 hits target, 2 does not
memo[1] = 2; memo[2] = 2
memo[target] = 1
def T(n): return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1
cnt = 0
for m in range(1, L):
    if memo[m]: continue
    path = []; n = m
    while True:
        if n < L and memo[n]: res = memo[n]; break
        if n == target: res = 1; break
        path.append(n); n = T(n)
    for p in path:
        if p < L: memo[p] = res
lo = X // 2
cnt = sum(1 for m in range(lo + 1, X + 1) if memo[m] == 1)
print(f"X={X}: fraction of (X/2,X] through {target} = {cnt/(X-lo):.4f}")
