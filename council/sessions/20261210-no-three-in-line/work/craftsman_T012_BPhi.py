# CRAFTSMAN T012: rigorous marginal-forced lower bound for the gcd potential
#   Phi(S) = sum over non-axis pairs of (gcd(dx,dy)-1) = sum_{d>=2} phi(d) * #{non-axis pairs p = q mod d}.
# For every 2-regular S:  #{pairs p=q mod d} = sum_{r,s} C(N_rs,2) >= sum_s [balanced split of R_s into d parts]
# (R_s = 2*#{y = s mod d}), and axis pairs contribute at most sum_rows(gap-1)+sum_cols(gap-1) <= 2n(n-2)
# (sharper: subtract, for each d, at most #rows+#cols with d | gap, bounded by 2n).  We use
#   Phi >= sum_d phi(d) * max(0, LB_d - A_d),  A_d = max #axis pairs congruent mod d = 2n.
# Compare with E_unif[Phi] = q N_3 = E[I]/3 and with the solutions.
import numpy as np
from math import comb
from sympy import totient
from craftsman_T012_floorB1 import EI
def LBcong(n, d):
    tot = 0
    for s in range(d):
        R = 2*len(range(s, n, d))
        q, r = divmod(R, d)
        tot += r*comb(q+1, 2) + (d-r)*comb(q, 2)
    return tot
def axis_max(n, d):
    # each row holds one pair; the gap of a row pair is in 1..n-1; #rows with d|gap <= n, same for columns
    return 2*n
def BPhi(n):
    return sum(int(totient(d))*max(0, LBcong(n, d)-axis_max(n, d)) for d in range(2, n))
def BPhi_cong(n):  # bound for Phi_all = sum over ALL pairs incl. axis of (gcd-1); axis part <= 2n(n-2)
    return sum(int(totient(d))*LBcong(n, d) for d in range(2, n)) - 2*n*(n-2)
if __name__ == '__main__':
    for n in [8,9,10,11,12,16,20,32,64,128,256,512,1024]:
        E = EI(n)/3; b = BPhi(n); b2 = BPhi_cong(n)
        print(f"n={n:5d}  E[Phi]={E:12.1f}  B_Phi={b:11d} ({b/E:.3f} E)  B'={b2:11d} ({b2/E:.3f} E)   E/(n^2 ln n)={E/(n*n*np.log(n)):.3f}")
