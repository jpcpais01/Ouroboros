# Tail of the 3-adic Syracuse density f_n over Haar (residues mod 3^n), units only.
# Prediction (INTUITIONIST T017): P(f_n > t) ~ c t^{-2}  (kappa' = 2, the second root of
# (1/3) sum_a (3 2^-a)^s = 1, i.e. 3^{s-1} = 2^s - 1), cut off at t ~ e^{O(n)}.
import numpy as np, sys
S='council/sessions/20261209-collatz-ii/work/'
for n in [11,13,15]:
    f=np.load(S+'visionary_idea_fn_%d.npy'%n)
    x=np.arange(3**n); u=f[x%3!=0]
    N=len(u); print(f"n={n}: units={N}, mean={u.mean():.4f}, E f^2={np.mean(u**2):.3f}, max={u.max():.1f}")
    ts=[2,4,8,16,32,64,128]
    ps=[np.mean(u>t) for t in ts]
    for t,p in zip(ts,ps): print(f"   t={t:4d}  P(f>t)={p:.3e}  t^2 P={t*t*p:.4f}")
    # local slopes
    sl=[np.log(ps[i+1]/ps[i])/np.log(2) for i in range(len(ts)-1) if ps[i+1]>0]
    print("   local slopes:", " ".join(f"{s:.2f}" for s in sl))
    # tail mass excluding the 3-adic neighbourhood of -1 (x = -1 mod 3^4)
    v=f[(x%3!=0)&((x+1)%81!=0)]
    print("   excl. -1 mod 81: t^2 P:", " ".join(f"{t*t*np.mean(v>t):.4f}" for t in ts))
