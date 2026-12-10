# independent high-precision (mpmath, 40 digits) re-run of the windowed recursion; G(s)=(G(s-1)+h(s-1))/2
import sys, math, mpmath as mp
mp.mp.dps = 40
J = int(sys.argv[1]); M = int(sys.argv[2]); lo = -10; hi = int(1.7*J) + 10
F = None; sp = None; out = {}
for k in range(1, J+1):
    q = 3**k; s0 = lo - (J-k)*M; t0 = s0 - 1; n = hi - s0 + 1
    x = pow(2, t0 % (2*q//3), q) if t0 >= 0 else pow(pow(2, -1, q), -t0, q)
    G = [mp.mpc(0)]*n; g = mp.mpc(0); hprev = None
    for i in range(n):
        f = mp.mpc(1) if k == 1 else F[t0 + i - sp]
        h = mp.expjpi(2*mp.mpf(x)/q) * f
        g = (g + h)/2; G[i] = g
        x = (2*x) % q
    F = G; sp = s0
    out[k] = (abs(G[0 - s0]), max(abs(G[s - s0]) for s in range(lo, hi+1)))
for k in sorted(out):
    print(k, mp.nstr(out[k][0], 12), mp.nstr(out[k][1], 12))
