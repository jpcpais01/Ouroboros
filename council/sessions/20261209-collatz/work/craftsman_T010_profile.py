"""CRAFTSMAN T010: j-profile of the renewal sum  mu^_n(2^s) = sum_j A(j) phi(n+1-j)  (float64 is enough here)."""
import sys, math, json
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction
phi = json.load(open(__file__.replace('craftsman_T010_profile.py', 'craftsman_T010_renewal_phi.json')))
phi = {int(k): complex(*v) for k, v in phi.items()}

def A_float(n, s):
    """A(j) and P(tau=j) by float DP; phases via exact ints. states t=S_k<=s."""
    N = 3**n
    P = np.zeros(s+1, dtype=complex); P[0] = 1; Pr = np.zeros(s+1); Pr[0] = 1
    A = np.zeros(n+2, dtype=complex); PT = np.zeros(n+2)
    for k in range(1, n+1):
        t = np.arange(s+1)
        A[k] = (P * 0.5**(s-t)).sum(); PT[k] = (Pr * 0.5**(s-t)).sum()
        # new[u] = sum_{t<u} 2^{-(u-t)} P[t]
        newP = np.zeros(s+1, dtype=complex); newPr = np.zeros(s+1); G = 0j; g = 0.0
        for u in range(1, s+1):
            G = (G + P[u-1])*0.5; g = (g + Pr[u-1])*0.5
            newP[u] = G; newPr[u] = g
        ph = np.array([((3**(k-1) * 2**(s-u)) % N)/N for u in range(s+1)])
        P = newP*np.exp(2j*math.pi*ph); Pr = newPr
    A[n+1] = P.sum(); PT[n+1] = Pr.sum()
    return A, PT

if __name__ == "__main__":
    for n, s in [(40, 57), (60, 88), (80, 120), (100, 152)]:
        A, PT = A_float(n, s)
        terms = [A[j]*(phi[n+1-j] if j <= n else 1) for j in range(1, n+2)]
        tot = sum(terms)
        print(f"\nn={n} s={s}: sum={abs(tot):.4e}  |A(n+1)|={abs(A[n+1]):.3e}  P(tau>n)=P(S_n<=s)={PT[n+1]:.3e}"
              f"  |A(n+1)|/P={abs(A[n+1])/PT[n+1]:.3f}")
        mags = sorted(((abs(x), j) for j, x in zip(range(1, n+2), terms)), reverse=True)[:8]
        print("   largest |A(j) phi(n+1-j)|:", ", ".join(f"j={j}:{m:.2e}" for m, j in mags))
        print("   |A(j)|/P(tau=j) for j=n+1,n,n-1,n-2,n-5:", [f"{abs(A[j])/PT[j]:.3f}" for j in (n+1, n, n-1, n-2, n-5)])
