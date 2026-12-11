"""SKEPTIC T011: first law dT* = (1/2) L* dtheta on hierarchical families, unequal masses, real gravity.
Family parameter D (Chebyshev nodes); T*(D), theta(D), L*(D) are interpolated by Chebyshev series and
dT*/dD is compared with (1/2) L* dtheta/dD at the nodes, plus the integrated form."""
import numpy as np, sys
from numpy.polynomial import chebyshev as Ch
from skeptic_T011_hier_lib import *

def run(m, Da, Db, sign, n=25, pre=None):
    m = np.array(m, float)
    k = np.arange(n); xs = np.cos(np.pi*(k+0.5)/n)[::-1]
    Ds = 0.5*(Da+Db) + 0.5*(Db-Da)*xs
    rows = []; g = np.array(guess(Ds[0] if pre is None else pre, m, sign)); psi_ref = None
    if pre is not None:                          # walk gently from D=pre to the window, staying on one branch
        for D in np.arange(pre, Da+1e-9, 0.02):
            u, res = solve_D(D, m, g); d = data(D, u, m, psi_ref); psi_ref = d['theta']/2; g = u
    for D in Ds:
        u, res = solve_D(D, m, g)
        d = data(D, u, m, psi_ref); psi_ref = d['theta']/2; g = u
        rows.append((D, d['Ts'], d['theta'], d['Ls'], res, d['virial'], closure(d, m)))
    A = np.array(rows)
    print(f"masses {m}, {'prograde' if sign>0 else 'retrograde'}, D in [{Da},{Db}], {n} Chebyshev nodes")
    print(f"  max half-period residual {A[:,4].max():.1e};  max full-period closure |q(T)-R_theta q(0)| {A[:,6].max():.1e};"
          f"  max |<U>/2|E| - 1| {np.abs(A[:,5]-1).max():.1e}")
    cT = Ch.chebfit(xs, A[:,1], n-1); cth = Ch.chebfit(xs, A[:,2], n-1); cL = Ch.chebfit(xs, A[:,3], n-1)
    print(f"  Chebyshev tails (last 3 |coeff|): T* {np.abs(cT[-3:]).max():.1e}, theta {np.abs(cth[-3:]).max():.1e}, L* {np.abs(cL[-3:]).max():.1e}")
    dT = Ch.chebval(xs, Ch.chebder(cT)); dth = Ch.chebval(xs, Ch.chebder(cth))
    for i in range(0, n, max(1, n//8)):
        print(f"  D={A[i,0]:.4f}  T*={A[i,1]:.10f}  theta={A[i,2]:+.10f}  L*={A[i,3]:+.10f}   "
              f"dT*/dtheta={dT[i]/dth[i]:+.10f}   L*/2={A[i,3]/2:+.10f}   ratio={dT[i]/dth[i]/(A[i,3]/2):.9f}")
    ratio = dT/dth/(A[:,3]/2)
    print(f"  worst |ratio-1| over all nodes: {np.abs(ratio-1).max():.2e}")
    # integrated form: int_{-1}^{1} (1/2) L* theta'(x) dx  vs  T*(1)-T*(-1)
    prod = Ch.chebmul(cL, Ch.chebder(cth))/2
    I = Ch.chebval(1, Ch.chebint(prod)) - Ch.chebval(-1, Ch.chebint(prod))
    dTs = Ch.chebval(1, cT) - Ch.chebval(-1, cT)
    print(f"  integrated: Delta T* = {dTs:+.12f}   (1/2) int L* dtheta = {I:+.12f}   diff = {dTs-I:+.1e}")
    print(f"  ranges: theta {A[:,2].min():+.4f}..{A[:,2].max():+.4f},  L* {A[:,3].min():+.4f}..{A[:,3].max():+.4f},  T* {A[:,1].min():.4f}..{A[:,1].max():.4f}\n")

run([1.0, 0.8, 0.5], 3.0, 5.0, +1)
run([1.0, 0.8, 0.5], 3.0, 5.0, -1)
run([1.0, 1.0, 1.0], 2.6, 4.0, -1)
# Fourth family (heaviest body outside).  T*(D) has a steep bend near D = 3.8; a single degree-24 interpolant on
# [3.5,6] does NOT resolve it (tails 2.5e-3, 'ratio' off by 2%: a failure of the check, kept here on purpose),
# so the window is split.  See also skeptic_T011_hier_fold.py (pseudo-arclength, same masses, another branch).
print("---- fourth family, unresolved single window (the CHECK fails here, not the law) ----")
run([0.3, 1.0, 2.0], 3.5, 6.0, +1)
print("---- fourth family, resolved windows ----")
run([0.3, 1.0, 2.0], 3.5, 3.72, +1, n=21, pre=3.5)
run([0.3, 1.0, 2.0], 3.74, 4.3, +1, n=41, pre=3.5)
run([0.3, 1.0, 2.0], 4.6, 6.0, +1, n=21, pre=3.5)
