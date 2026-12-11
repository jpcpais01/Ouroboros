"""SCHOLAR T018: arithmetic behind the literature comparisons (no ODE solving).
(1) Simo 2001 (preprint 0104simo, sec. 5): stability triangle in the mass simplex -> council's zeta = ln(m3/sqrt(m1 m2)).
(2) Kapela-Simo arXiv:1105.3235 sec 5.2: orientation of the two modes, twist matrix from printed c_jk, lambda_j.
(3) Kapela-Simo M_pd against CRAFTSMAN T017 L*_pd (units).
(4) Signature of the form b = omega((P-1)v, v) on the eight (energy block + HERETIC T016 tumbling tensor).
"""
import math, cmath
s3 = math.sqrt(3)
print("(1) Simo's triangle: total mass 1, m3 = 2 nu/sqrt3, m1 = m2 on the line mu = 1/2")
for dnu, name, ours in ((-2.32e-5, 'lower vertex (pitchfork)', -1.208976e-4), (0.77e-5, 'mid upper side (fold)', 4.029977e-5)):
    m3 = 1/3 + 2*dnu/s3; m1 = (1 - m3)/2
    z = math.log(m3/m1)
    print(f"   {name}: m3={m3:.8f} m1=m2={m1:.8f}  zeta={z:.5e}  council={ours:.6e}  ratio={z/ours:.4f}")
# Simo also prints the extreme masses 0.33330654 and 0.33334673 (8 digits) at the vertex
z = math.log(0.33330654/0.33334673); print(f"   vertex from his 8-digit masses: zeta={z:.6e}  ratio to council={z/-1.208976e-4:.5f}")
print(f"   cusp : inradius from Simo's two numbers = {2.32/0.77:.3f}  (range {2.315/0.775:.3f} .. {2.325/0.765:.3f}); Law U: 3")
print("(2) Kapela-Simo eigenvalues as printed (upper signs): lambda1 = 0.99860 - 0.05290 i, lambda2 = -0.29760 + 0.95469 i")
l1 = complex(0.99859998209203843, -0.05289684079206076); l2 = complex(-0.297596667518713, 0.9546916902758484)
print(f"   alpha1 = {cmath.phase(l1)/2/math.pi:+.9f}   alpha2 = {cmath.phase(l2)/2/math.pi:+.9f}")
c = {'11': complex(-235.9754, 12.5), '12': complex(22.0243, -1.1676), '21': complex(-6.5643, 21.0565), '22': complex(-0.1521, 0.4876)}
for k, lam in (('11', l1), ('12', l1), ('21', l2), ('22', l2)):
    d = c[k]/lam/(2*math.pi)
    print(f"   d{k} = c{k}/(2 pi lambda) = {d.real:+.4f} {d.imag:+.1e} i")
print("   (with the opposite sign of Im lambda1 the quotient c11/lambda1 is not real: the printed pairing is forced)")
print("(3) M_pd: CRAFTSMAN L*_pd = 0.507859 ; Kapela-Simo fix h = -1.2929708570")
print(f"   L*_pd/sqrt|h| = {0.507859/math.sqrt(1.2929708570):.5f}   (Kapela-Simo: M_pd ~ 0.4467)")
print("   CFM units: omega = theta/2pi ; theta_pd/2pi =", round(4.70199372/2/math.pi, 5), "(CFM: planar family stable 'until omega at least 0.6')")
print("   HERETIC T016 short-axis pair angle 6.328 theta = pi at omega =", round(math.pi/6.328/2/math.pi, 4), "; CFM: Gamma_2 loses stability at omega ~ 0.092 by a quadruple")
print("(4) form b on the eight at L=0, E fixed scale: diag(-3T/(2|E|), b_long, b_short, chi) with HERETIC's b* = (-3.934852, +1.460013, -14.364051)")
print("   signature (pos, neg) = (1, 3)")

# (5) Integer form of Bolotin-Treschev Thm 6.3: with K = Gbar^{-1} > 0, A = S K S - S, Aperp = S - Gbar,
#     ind(Aperp) - ind(A) = ind(S) for every symmetric nondegenerate S.  Random test, k = 1..4.
import numpy as np
rng = np.random.default_rng(20261211)
neg = lambda M: int((np.linalg.eigvalsh((M + M.T)/2) < 0).sum())
bad = 0; n = 0
for k in (1, 2, 3, 4):
    for _ in range(5000):
        R = rng.normal(size=(k, k)); G = R @ R.T + 0.05*np.eye(k)
        S = rng.normal(size=(k, k)); S = (S + S.T)/2 * rng.choice([0.2, 1, 5])
        A = S @ np.linalg.inv(G) @ S - S; Ap = S - G
        ev = np.concatenate([np.linalg.eigvalsh(A), np.linalg.eigvalsh(Ap), np.linalg.eigvalsh(S)])
        if np.abs(ev).min() < 1e-6: continue
        n += 1; bad += (neg(Ap) - neg(A) != neg(S))
print(f"(5) ind(S-G) - ind(S G^-1 S - S) = ind(S): {n - bad} of {n} random cases (k=1..4)")
