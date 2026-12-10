# Exact-recursion (windowed) evaluation of Phi_j(2^s) = E e(2^s X / 3^j),
# X = sum_k 3^{k-1} 2^{-A_k}, A_k partial sums of iid Geom(1/2) (support >=1).
# Recursion (Tao): Phi_k(xi) = sum_{a>=1} 2^{-a} e(xi 2^{-a}/3^k) Phi_{k-1}(xi 2^{-a}), Phi_0 = 1.
# With F_k(s) := Phi_k(2^s):  F_k(s) = sum_{a>=1} 2^{-a} e(<2^{s-a}>_{3^k}/3^k) F_{k-1}(s-a).
# Level k needs F_{k-1} on [lo-a, hi]; we keep a margin M per level (truncation error <= 2^-M per level).
# usage: python3 craftsman_T027_window.py J [base]   (base = 3 for 3x+1; base=5 for the 5x+1 analogue)
import sys, math, numpy as np
from scipy.signal import lfilter
def run(J, lo, hi, base=3, M=64, levels_out=None, callback=None):
    # window at level k: [lo - (J-k)*M, hi]
    q = 1
    F = None  # F_{k-1} on its window
    start_prev = None
    res = {}
    for k in range(1, J+1):
        q *= base
        s0 = lo - (J-k)*M; n = hi - s0 + 1
        # phases e(<2^{s-1}>/q) for s in [s0, hi] (h(t) at t = s-1 runs over [s0-1, hi-1])
        t0 = s0 - 1
        order = (base-1)*q//base  # 2 generates units mod 3^k; for 5^k its order divides phi(5^k)
        x = pow(2, t0 % order, q) if t0 >= 0 else pow(pow(2, -1, q), -t0, q)
        fr = np.empty(n)
        for i in range(n):
            fr[i] = x / q
            x = (2*x) % q
        ph = np.exp(2j*np.pi*fr)
        if k == 1:
            Fprev = np.ones(n, dtype=complex)
        else:
            # F_{k-1} known on [s0_prev, hi]; s0_prev = s0 - M ; need F_{k-1}(t) for t in [s0-1, hi-1]
            Fprev = F[(t0 - start_prev):(t0 - start_prev) + n]
        h = ph * Fprev  # h(t), t = s-1
        # G(s) = sum_{a>=1} 2^-a h(s-a) = 0.5 h(s-1) + 0.5 G(s-1); but we only have h from t0;
        # need full history: compute over [prev window start] for accuracy -> use previous-level window
        if k == 1:
            # F_0 = 1 everywhere; extend history analytically: we just start M steps earlier
            pass
        G = lfilter([0.5], [1, -0.5], h)  # G[i] = sum_{a=1..i+1} 2^-a h[i+1-a] -> F_k(s0+i) up to tail 2^-(i+1)
        F = G; start_prev = s0
        if callback is not None: callback(k, s0, G)
        if levels_out is not None and k in levels_out:
            res[k] = (s0, G.copy())
    return F, start_prev, res
if __name__ == "__main__":
    J = int(sys.argv[1]); base = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    print(run(J, 0, 0, base)[0][-1])
