# gate fraction g_K = |U^K_X|/|W_X|, W_X=[X,1.5X], U^K_X = {u: T^k u >= X, 1<=k<=K}, for T_b(x)=x/2 | (b x+1)/2
import numpy as np, math
eta = 1 - (lambda p: -(p*math.log2(p)+(1-p)*math.log2(1-p)))(1/math.log2(3))
for b in (3, 5):
    print(f"# b={b}: L, K, g_K, g_K*2^(eta K)")
    for L in (12, 16, 20, 24):
        X = 1 << L; u = np.arange(X, 3*X//2 + 1, dtype=np.uint64); x = u.copy(); alive = np.ones(len(u), bool)
        for k in range(1, L//2 + 1):
            odd = (x & np.uint64(1)).astype(bool)
            x = np.where(odd, (np.uint64(b)*x + np.uint64(1)) >> np.uint64(1), x >> np.uint64(1))
            alive &= x >= np.uint64(X)
            if k in (4, 8, L//2): print(f"  {L:2d} {k:2d} {alive.mean():.5f} {alive.mean()*2**(eta*k):.4f}")
