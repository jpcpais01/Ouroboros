# Fourier decay of the Syracuse variable X = sum_{k>=1} 3^{k-1} 2^{-(a_1+..+a_k)}, a_i iid Geom(1/2), mod 3^j.
# Phi_j(xi) = E e(xi X / 3^j).  Exact recursion (X = 2^{-a}(1+3X')):
#   Phi_j(xi) = sum_{a>=1} 2^{-a} e(xi*2^{-a} mod 3^j / 3^j) * Phi_{j-1}(xi*2^{-a} mod 3^{j-1})
# Tao (1909.03562, Prop 1.17) proves |Phi_j(xi)| <<_A j^{-A} for 3 not| xi.  Question: is the true decay exponential?
import numpy as np, sys
J = int(sys.argv[1]) if len(sys.argv) > 1 else 13
AMAX = 60
Phi = np.ones(1, dtype=np.complex128)  # depth 0
print("j  max|Phi_j| (units)   ratio   rms(units)   q99.9   argmax xi  (xi/3^j)")
prev = None
for j in range(1, J + 1):
    q = 3 ** j
    xi = np.arange(q, dtype=np.int64)
    inv2 = pow(2, -1, q)
    cur = xi.copy()
    out = np.zeros(q, dtype=np.complex128)
    w = 1.0
    for a in range(1, AMAX + 1):
        cur = (cur * inv2) % q
        w *= 0.5
        out += w * np.exp(2j * np.pi * cur / q) * Phi[cur % (q // 3)]
    Phi = out
    units = (xi % 3 != 0)
    ab = np.abs(Phi[units])
    m = ab.max(); am = xi[units][ab.argmax()]
    r = m / prev if prev else float('nan')
    print(f"{j:2d}  {m:.6f}  {r:.4f}  {np.sqrt((ab**2).mean()):.3e}  {np.quantile(ab,0.999):.4f}  {am}  ({am/q:.5f})", flush=True)
    prev = m
    if j <= 8:
        # validate against stored f_j arrays from session 2 if present
        try:
            f = np.load(f"../../20261209-collatz-ii/work/visionary_idea_fn_{j}.npy")
            if len(f) == q:
                ph = np.fft.fft(f) / q  # sum_x f(x) e(-xi x/q)/q
                ph = np.conj(ph)        # e(+xi x/q)  (f real)
                print("    check vs fft(f_j):", np.abs(ph - Phi).max())
        except Exception as e:
            pass
np.save(f"visionary_T00x_phi{J}.npy", Phi.astype(np.complex64)) if J <= 12 else None
