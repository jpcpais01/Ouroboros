"""C3b: tightness of Theorem L in the non-vacuous range t < t_v (bound exponent < 0), and the
corollary P(T_MRCA <= t) <= (N+M) exp(1 - c0 S phi^-t) vs the exact first moment (N+M)*P_a(full)."""
import numpy as np
from intuitionist_T010_thmL_check import run, phi, c0, weights
print(' r      N     M  sex  t_v  max_{t<t_v} [lnP - bound]   at t   lnP(t_v-1)  bound(t_v-1)   gens gained by exact: t(exact first-moment (N+M)P<=1)-t_v')
mx = -1e9
for r in [0.25, 1.0, 4.0]:
    for N in [4, 8, 16, 24, 40, 60, 100]:
        M = int(round(r * N)); Sfull = N * phi * min(1, r * phi)
        Tmax = int(np.log(N * (1 + r)) / np.log(phi)) + 12
        for sex in 'FM':
            P = run(N, M, sex, Tmax); t = np.arange(Tmax + 1)
            bound = 1 - c0 * Sfull * phi ** (-t.astype(float))
            nv = bound < 0
            tv = int(np.argmax(~nv))
            with np.errstate(divide='ignore'):
                lnP = np.log(P)
            d = np.where(nv & np.isfinite(lnP), lnP - bound, -1e18)
            i = int(np.argmax(d)); mx = max(mx, d[i])
            fm = int(np.argmax((N + M) * P > 1))   # first t where exact union bound becomes vacuous
            print('%5.2f %4d %5d  %s  %3d   %10.3f   t=%2d   %9.3f  %9.3f     %+d' % (r, N, M, sex, tv, d[i], i, lnP[tv - 1], bound[tv - 1], fm - tv))
print('overall max over all cases of (lnP - bound) on nonvacuous range: %.4f (must be <= 0)' % mx)
