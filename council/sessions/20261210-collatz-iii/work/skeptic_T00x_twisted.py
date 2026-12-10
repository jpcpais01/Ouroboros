# Joint (twisted) characteristic function of Tao's Syracuse offset and the total valuation |a|:
#   Phi_n(xi,theta) = E[ e(xi*Syrac_n/3^n) * e(theta*|a|) ],  a_i iid Geom(1/2) on {1,2,...}
# Syrac_n = sum_{j=1}^n 3^{j-1} 2^{-(a_1+..+a_j)} mod 3^n  (Tao's F_n, Horner form X = 2^{-a1}(1+3X'))
# Remark 1.16 of Tao asks for fine-scale mixing of the ENTIRE affine map, i.e. of (|a|, Syrac) jointly.
# We compare M0(n)=max_{3∤xi}|Phi_n(xi,0)| (Tao Prop 1.17) with Mth(n)=max_{xi,theta}|Phi_n(xi,theta)|.
import numpy as np, sys
def law(n, theta):
    # complex measure P on Z/3^n
    P = np.array([1.0+0j])  # n=0: Syrac=0 on Z/1
    for k in range(1, n+1):
        q = 3**k; L = 2*3**(k-1)               # ord of 2 mod 3^k
        z = np.exp(2j*np.pi*theta)/2
        geo = 1/(1 - z**L)
        Pk = np.zeros(q, complex)
        # X = 2^{-a}(1+3X'), X' ~ P on Z/3^{k-1}; lift X' to Z/3^k: 3X' well defined mod 3^k
        base = (1 + 3*np.arange(3**(k-1))) % q          # values of 1+3X'
        inv2 = pow(2, -1, q)
        for a in range(1, L+1):
            w = z**a * geo
            y = (base * pow(inv2, a, q)) % q
            np.add.at(Pk, y, w*P)
        P = Pk
    return P
nmax = int(sys.argv[1]) if len(sys.argv)>1 else 7
thetas = np.linspace(0, 0.5, 201)
for n in range(1, nmax+1):
    q = 3**n
    best0 = None; bestT=(0,0,0); bestN=(0,0,0)
    for th in thetas:
        P = law(n, th)
        F = np.fft.fft(P)   # F[xi] = sum_y P(y) e(-xi y/q)
        mask = np.array([x % 3 != 0 for x in range(q)])
        absF = np.abs(F[mask]); m = absF.max()
        mass = abs(P.sum())
        if th == 0: best0 = m
        if m > bestT[0]: bestT = (m, th, mass)
        if m/mass > bestN[0]: bestN = (m/mass, th, mass)
    print(f"n={n:2d}  M0={best0:.4e}  sup_theta|Phi|={bestT[0]:.4e} at th={bestT[1]:.3f}  "
          f"sup_theta|Phi|/|E e(th|a|)|={bestN[0]:.4e} at th={bestN[1]:.3f}", flush=True)
