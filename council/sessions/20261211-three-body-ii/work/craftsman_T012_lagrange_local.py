"""CRAFTSMAN T012 (b1): local test of Conjecture S* at the Lagrange homothetic orbit.
Free fall from rest (brake orbits) from an equilateral triangle with body 3 displaced by eps*(cos psi, sin psi).
gap = 2 * (time to first syzygy) * |E|^{3/2}; compare with 3 pi / sqrt 2.  By the D3 symmetry psi and psi+120 and
180-psi are equivalent; psi=90 (mod 120) is the tall isosceles triangle (binary collision of the base), psi=270 the flat one."""
import numpy as np
from craftsman_T012_lib import *
m = np.ones(3); LAG = 3*np.pi/np.sqrt(2)
def brake_state(eps, psi):
    q = np.array([[-0.5, 0], [0.5, 0], [0, np.sqrt(3)/2]]); q[2] += eps*np.array([np.cos(psi), np.sin(psi)])
    q -= q.mean(0); return np.concatenate([q.ravel(), np.zeros(6)])
p = 6/(1+np.sqrt(13))
print("Lagrange lifetime 3pi/sqrt2 =", LAG, "; predicted deficit exponent 6/(1+sqrt13) =", p)
print("psi(deg) | gap-LAG for eps=1e-2,1e-3,1e-4,1e-5 | local exponents | g=(gap-LAG)/eps^p at 1e-5 | max step-halving error | rmin")
psis = sorted(set(list(np.arange(0, 121, 5.0))+[86, 87, 88, 89, 89.9, 89.999, 90.001, 90.1, 91, 92, 93, 94, 270, 269.999]))
best = -1e9; G = []
for psi in psis:
    row = []
    for eps in [1e-2, 1e-3, 1e-4, 1e-5]:
        x = brake_state(eps, np.radians(psi)); E = energy(x, m)[0]
        t1, rm, _ = first_zero(x, m, 0.01, tmax=50.)
        t2, rm2, _ = first_zero(x, m, 0.005, tmax=50.)
        g = 2*t2*abs(E)**1.5; row.append((g-LAG, abs(t1-t2)*2*abs(E)**1.5, rm2))
    d = [r[0] for r in row]; best = max(best, max(d)); G.append(d[-1]/1e-5**p)
    ex = [np.log10(d[i]/d[i+1]) if d[i]*d[i+1] > 0 else np.nan for i in range(3)]
    print(f"{psi:8.3f} | " + " ".join(f"{v:+.4e}" for v in d) + " | " + " ".join(f"{e:.3f}" for e in ex) + f" | {G[-1]:+.4f} | {max(r[1] for r in row):.1e} | {row[-1][2]:.1e}")
print("max over all psi, eps of (gap - LAG):", best)
print("range of g(psi):", min(G), max(G))
