# Generic-frequency decay of Phi_m (INTUITIONIST T027): RMS over units, median, |Phi_m(1)|, sup; and the
# lift identity Phi_m(xi0 + t 3^{m-1}) = O(xi0) w^{-t} + E(xi0) check (w = e(1/3)).
import numpy as np
NA = 64
def pos(m):
    N = 2*3**(m-1); M = 3**m; p = np.empty(N, dtype=np.int64); v = 1
    for k in range(N): p[k] = v; v = (2*v) % M
    return p
prev = np.ones(1, complex)
print(" m   3^m*avg|Phi|^2   sqrt(3^m)*median|Phi|   |Phi_m(1)|   3^{m/2}|Phi_m(1)|   sup|Phi|   liftcheck")
for m in range(1, 15):
    N = 2*3**(m-1); M = 3**m; p = pos(m); E = np.exp(2j*np.pi*p/M); k = np.arange(N)
    out = np.zeros(N, complex); Oo = np.zeros(N, complex); Ee = np.zeros(N, complex)
    for a in range(1, NA+1):
        term = 2.0**-a * E[(k-a) % N] * prev[(k-a) % len(prev)]
        out += term
    a = np.abs(out)
    # lift check: residues xi and xi+3^{m-1}, xi+2*3^{m-1}: |Phi|^2 summed over the 3 lifts = 3(|O|^2+|E|^2)
    lc = ''
    if m >= 2:
        val = {int(v): out[i] for i, v in enumerate(p[: min(N, 20000)])}
        inv = {}
        for i, v in enumerate(p): inv[int(v)] = i
        errs = []
        for xi0 in list(val)[:200]:
            x0 = xi0 % 3**(m-1)
            lifts = [out[inv[(x0 + t*3**(m-1)) % M]] for t in range(3)]
            w = np.exp(2j*np.pi/3)
            # recover O,E from two lifts and predict the third: Phi(t)=O w^{-t sgn}+E ; fit via DFT
            c = [sum(lifts[t]*w**(s*t) for t in range(3))/3 for s in range(3)]
            errs.append(min(abs(c[0]), abs(c[1]), abs(c[2])))   # one Fourier mode must vanish
        lc = f"{max(errs):.1e}"
    print(f"{m:2d}   {M*np.mean(a**2):12.4f}   {np.sqrt(M)*np.median(a):14.4f}   {a[0]:.3e}   {np.sqrt(M)*a[0]:10.4f}   {a.max():.3e}   {lc}", flush=True)
    prev = out
