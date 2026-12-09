"""Baker regime of the reduction  sigma <= tau.
Fact (proven, elementary): along the accelerated orbit x_0=n, x_1, ...,  T^k(n) = n * (3^m/2^k) * prod_{odd steps i<k} (1 + 1/(3 x_i)).
If T^i(n) >= n for all i < k (i.e. sigma(n) >= k), every factor is <= 1+1/(3n), so
   T^k(n) <= n * exp(-Lambda_k + m/(3n)),   Lambda_k = k ln2 - m ln3.
Hence if k = tau(n) (so Lambda_k > 0) and n > m/(3 Lambda_k), then T^k(n) < n, i.e. sigma(n) <= tau(n).
At k = tau(n) we have 2^{k-1} < 3^m < 2^k, i.e. m = floor(k*log3(2)) ... (last step even, m = m_{k-1}).
This script computes B(Kmax) = max over k <= Kmax of m_k/(3 Lambda_k), m_k = floor(k log 2/log 3)
(the unique m with 2^{k-1} < 3^m < 2^k when it exists), with 60-digit arithmetic."""
from mpmath import mp, mpf, log, floor
mp.dps = 60
l2, l3 = log(2), log(3)
def B(Kmax):
    best, arg = mpf(0), None
    for k in range(1, Kmax+1):
        m = int(floor(k*l2/l3))
        lam = k*l2 - m*l3
        if not (lam > 0 and (k-1)*l2 < m*l3):   # need 2^{k-1} < 3^m < 2^k
            continue
        v = m/(3*lam)
        if v > best: best, arg = v, (k, m, lam)
    return best, arg
for K in (100, 1000, 5000, 20000, 100000):
    b, (k, m, lam) = B(K)
    print(f"k <= {K:6d}: max m/(3 Lambda) = {mp.nstr(b,6)} (log2 = {mp.nstr(log(b,2),4)}) at k={k}, m={m}, Lambda={mp.nstr(lam,5)}")
